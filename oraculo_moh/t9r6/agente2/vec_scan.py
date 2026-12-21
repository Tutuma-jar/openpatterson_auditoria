# Recorre los vectores por función del nativo LEVEL2P (todas las carpetas, sin repetir archivos idénticos) y cuenta
# las condiciones de las mutaciones vivas. Solo lectura. Uso: python vec_scan.py [Funcion...] -> vec_res_<...>.json
import json, os, re, sys, collections
from multiprocessing import Pool

B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
OBJ_DEAD = 0x20000000
ST_DIED = 0x4000


def num(v):
    if v is None:
        return None
    try:
        return int(v)
    except ValueError:
        if v.startswith('x86:') or v.startswith('ram:'):
            return v
        return v


def calls(path, keep):
    """llamadas con solo las claves que pasa keep(clave)."""
    cur = None
    with open(path, encoding='utf-8', errors='replace') as f:
        for l in f:
            if l.startswith('llamada '):
                if cur is not None:
                    yield cur
                m = re.match(r'llamada (\d+) paso=(-?\d+)', l)
                cur = dict(n=int(m.group(1)), paso=int(m.group(2)), desde=None, args={}, a={}, d={}, mem=[], ret=None)
                continue
            if cur is None or not l.startswith('  '):
                continue
            r = l[2:].rstrip('\n')
            c = r[0]
            if c == '*':
                k, _, v = r[1:].partition('=')
                if keep(k):
                    cur['a'][k] = num(v)
            elif r.startswith('despues *'):
                k, _, v = r[9:].partition('=')
                if keep(k):
                    cur['d'][k] = num(v)
            elif r.startswith('mem '):
                x = r[4:]
                nombre, _, cambio = x.rpartition(': ')
                nombre = nombre.split(' (')[0]
                a, _, b = cambio.partition(' -> ')
                cur['mem'].append((nombre, a, b))
            elif r.startswith('arg '):
                k, _, v = r[4:].partition('=')
                cur['args'][k.split(':')[0]] = num(v)
            elif r.startswith('vuelve='):
                cur['ret'] = num(r[7:])
            elif r.startswith('desde '):
                cur['desde'] = r[6:]
    if cur is not None:
        yield cur


def iv(x, d=0):
    return x if isinstance(x, int) else d


def ev():
    return collections.defaultdict(lambda: [0, []])


def add(e, k, where):
    e[k][0] += 1
    if len(e[k][1]) < 8:
        e[k][1].append(where)


CTLK = re.compile(r'^(obj|player|other|ctl)\.(ctl\.)?(flags|state|handle|hParent|invulnFrames|flags2|pos\.[xz]|vars\[1\]|weapon|slot|clip\[\d\]|ammo\[\d\]|'
                  r'throwTimer|throwCharge|powerFlags|fireDelay|fireShift|zoom|aimYaw|crossX|crossRangeX|bodyAnim|bodyAnimFlags|'
                  r'body\.sel\[0\]\.anim|hPlayer|vel\.[xyz]|speed|numPowerups|kills|drop\.ammo\[\d\]|drop\.slots\[\d\]|life|kind|index|ctlMode)$')


def keep(k):
    return k.startswith('v[') or bool(CTLK.match(k))


def run(item):
    fn, path, d = item
    e = ev()
    w = lambda c, extra='': '%s@%d%s' % (d, c['paso'], extra)
    p = B + path
    for c in calls(p, keep):
        a = c['a']; dd = c['d']; g = c['args']
        if fn == 'CtlLoadSchemeAltered':
            add(e, 'effect=%s' % g.get('effect'), w(c))
        elif fn == 'CtlAxisSetStick':
            if c['desde'] == 'CtlLoadSchemeAltered' and g.get('i') == 1:
                add(e, 'strafe_stick=%s' % g.get('stick'), w(c))
        elif fn == 'Powerup_OnTouchDrop' or fn == 'Powerup_OnTouchSwapAmmo':
            who = 'other' if fn == 'Powerup_OnTouchDrop' else 'player'
            add(e, 'llamadas', w(c))
            fl = iv(a.get(who + '.flags'))
            if fl & (0x80000 | OBJ_DEAD | 0x100000):
                add(e, 'toca_muerto', w(c))
                continue
            owner = a.get('obj.ctl.hPlayer'); toc = a.get(who + '.handle')
            add(e, 'toca_vivo', w(c, ' ret=%s owner=%s toca=%s' % (c['ret'], owner, toc)))
            if owner != toc:
                add(e, 'toca_vivo_dueno_distinto', w(c, ' ret=%s' % c['ret']))
            if c['ret'] == 0:
                add(e, 'rechazo_con_toca_vivo', w(c))
        elif fn == 'Player_HolsterWeapon':
            add(e, 'desde=%s' % c['desde'], w(c))
        elif fn == 'Powerup_Grant':
            nm = [m for m in c['mem'] if 'numPowerups' in m[0]]
            add(e, 'llamadas kind=%s' % g.get('kind'), w(c))
            if c['ret'] not in (0, None) and not nm:
                add(e, 'bgr3_sin_numPowerups++ (renovado)', w(c, ' kind=%s' % g.get('kind')))
            if c['ret'] == 0:
                add(e, 'brf1_grant_NULL', w(c))
        elif fn == 'Player_UseWeapon':
            if iv(a.get('obj.state')) & ST_DIED:
                continue
            wp = iv(a.get('obj.ctl.weapon')); sl = iv(a.get('obj.ctl.slot')); fire = iv(a.get('obj.vars[1]'))
            clip = iv(a.get('obj.ctl.clip[%d]' % sl))
            if wp in (3, 10):
                if fire & 0xFF:
                    add(e, 'ajd1_granada_fire&0xFF!=0', w(c, ' w=%d clip=%d tt=%s' % (wp, clip, a.get('obj.ctl.throwTimer'))))
                    if clip != 0 and iv(a.get('obj.ctl.throwTimer')) == 0:
                        add(e, 'ajd1_granada_lanza(clip!=0,throwTimer==0)', w(c, ' w=%d' % wp))
            elif wp == 7:
                add(e, 'ajd2_saludo', w(c, ' fire=%d' % fire))
            else:
                if fire & 0xFF:
                    add(e, 'usa_arma_con_fire', w(c))
                    if clip == 0:
                        add(e, 'ajn4_fire_con_clip0', w(c, ' w=%d sl=%d' % (wp, sl)))
                    elif clip > 0 and iv(a.get('obj.ctl.powerFlags')) & 8:
                        fd = iv(a.get('obj.ctl.fireDelay')); fs = iv(a.get('obj.ctl.fireShift'))
                        k = 'ajn1_cadencia_largo' if abs(fd) > (1 << fs) else ('ajn2_cadencia_corto_pos' if fd > 0 else 'cadencia_corto_neg')
                        add(e, k, w(c, ' fd=%d fs=%d' % (fd, fs)))
        elif fn == 'Player_Fire':
            fire = iv(g.get('fire')); sl = iv(a.get('obj.ctl.slot')); clip = iv(a.get('obj.ctl.clip[%d]' % sl))
            if fire & 0xFF:
                add(e, 'fire', w(c))
                if clip == 0:
                    add(e, 'ajn4_fire_con_clip0', w(c, ' sl=%d' % sl))
                elif clip > 0 and iv(a.get('obj.ctl.powerFlags')) & 8:
                    fd = iv(a.get('obj.ctl.fireDelay')); fs = iv(a.get('obj.ctl.fireShift'))
                    k = 'ajn1_cadencia_largo' if abs(fd) > (1 << fs) else ('ajn2_cadencia_corto_pos' if fd > 0 else 'cadencia_corto_neg')
                    add(e, k, w(c, ' fd=%d fs=%d' % (fd, fs)))
        elif fn == 'Player_OnTouch':
            o = g.get('obj'); ot = g.get('other')
            if not (isinstance(ot, str) and ot in ('obj[00040003]', 'obj[00050004]')):
                continue
            add(e, 'contra_jugador', w(c))
            fo = iv(a.get('obj.flags')); fx = iv(a.get('other.flags'))
            if o == 'obj[00050004]':
                continue
            if (fo | fx) & OBJ_DEAD:
                add(e, 'ajk4_uno_muerto', w(c, ' o=%d x=%d' % (bool(fo & OBJ_DEAD), bool(fx & OBJ_DEAD))))
                continue
            if 'other.pos.x' not in a:
                add(e, 'sin_pos_del_otro', w(c))
                continue
            def s32(v):
                v &= 0xFFFFFFFF
                return v - (1 << 32) if v & 0x80000000 else v
            dx = s32(iv(a.get('obj.pos.x')) - iv(a.get('other.pos.x'))); dz = s32(iv(a.get('obj.pos.z')) - iv(a.get('other.pos.z')))
            x = abs(dx); z = abs(dz); dist = x + z - (min(x, z) >> 1)
            if dist > 0x012C0000 or (dist >> 16) == 0:
                continue
            k = int(0x9600 / (dist >> 16))
            rx = abs(s32((dx >> 2) * k)); sx = (rx >> 6) + (rx >> 10)
            rz = abs(s32((dz >> 2) * k)); sz = (rz >> 6) + (rz >> 10)
            px = sx - (dx >> 1) if dx > 0 else sx + (dx >> 1)
            pz = sz - (dz >> 1) if dz > 0 else sz + (dz >> 1)
            add(e, 'se_empujan', w(c))
            if px > 0x320000 or pz > 0x320000:
                add(e, 'ajk1_ahm1_empuje>0x320000', w(c, ' px=%x pz=%x d=%d' % (px, pz, dist >> 16)))
        elif fn == 'Player_NextSlot':
            add(e, 'llamadas', w(c))
            if c['ret'] == -1:
                add(e, 'ajb3_vuelve-1', w(c, ' desde=%s' % c['desde']))
        elif fn == 'Powerup_InitAmmo':
            add(e, 'llamadas', w(c))
            if dd.get('pickup.life', a.get('pickup.life')) == 0:
                add(e, 'bia3_ahp3_life0', w(c))
        elif fn == 'Pickup_Create':
            add(e, 'llamadas', w(c))
            if c['ret'] in (0, '0'):
                add(e, 'vuelve_NULL', w(c, ' desde=%s' % c['desde']))
        elif fn == 'Obj_Hurt':
            add(e, 'llamadas', w(c))
            inv = iv(a.get('obj.invulnFrames'))
            if inv > 0:
                add(e, 'agh3_invuln>0', w(c, ' inv=%d' % inv))
            o = g.get('other'); f2 = iv(a.get('other.flags2'))
            sh = None
            if o in ('obj[00040003]', 'obj[00050004]'):
                sh = o
            elif f2 & 0x1000:
                sh = 'P1'
            elif f2 & 0x2000:
                sh = 'P2'
            add(e, 'causante=%s victima=%s' % (sh, g.get('obj') if g.get('obj') in ('obj[00040003]', 'obj[00050004]') else 'otro'), w(c))
        elif fn == 'Player_PickSpawnPoint':
            add(e, 'desde=%s' % c['desde'], w(c))
        elif fn == 'PlayerScale':
            fl = iv(a.get('ctl.flags'))
            vb = a.get('v[0..32]')
            v = 0
            if isinstance(vb, str):
                bs = bytes(int(x, 16) for x in vb.split()[:4])
                v = int.from_bytes(bs, 'little', signed=True)
            if fl & 0x100:
                add(e, 'scope_mask', w(c))
                if v != 0:
                    add(e, 'aks1_scope_mask_v!=0', w(c, ' v=%d' % v))
                    if (v >> 3) != (v >> 2):
                        add(e, 'aks1_scope_mask_v>>3!=v>>2', w(c, ' v=%d' % v))
        elif fn == 'Player_CenterCrosshair':
            add(e, 'llamadas', w(c))
            ay = iv(a.get('ctl.aimYaw')); rx = iv(a.get('ctl.crossRangeX')); cx = dd.get('ctl.crossX', a.get('ctl.crossX'))
            if iv(cx) == rx + 0x100 and (ay * 3) >> 2 > 0:
                add(e, 'akx3_borde_dcho', w(c, ' cx=%s rx=%d ay=%d' % (cx, rx, ay)))
            if iv(cx) == 0x100 - rx:
                add(e, 'borde_izdo', w(c))
        elif fn == 'Player_SetCrouching':
            add(e, 'llamadas', w(c))
            if iv(a.get('obj.hParent')) != 0:
                add(e, 'ahc1_hParent!=0', w(c, ' h=%s' % a.get('obj.hParent')))
        elif fn == 'Player_StartDeath':
            add(e, 'llamadas', w(c))
            cf = iv(a.get('obj.ctl.flags')); ba = dd.get('obj.ctl.bodyAnim', a.get('obj.ctl.bodyAnim'))
            pf = iv(a.get('obj.ctl.powerFlags'))
            if cf & 0x400:
                add(e, 'golpe_fuerte', w(c, ' ba=%s' % ba))
            if ba in (0x25, 0x26):
                vx = dd.get('obj.vel.x', a.get('obj.vel.x')); vy = dd.get('obj.vel.y', a.get('obj.vel.y')); sp = dd.get('obj.speed', a.get('obj.speed'))
                add(e, 'lanzado', w(c, ' v=%s,%s,%s' % (vx, vy, sp)))
                if vx == 0 and vy == 0 and sp == 0:
                    add(e, 'ahk2_lanzado_impulso0(dist>=1000?)', w(c))
                if pf & (1 << 8):
                    add(e, 'ahk3_lanzado_con_air', w(c))
            if pf & (1 << 8):
                add(e, 'muere_con_air', w(c, ' ba=%s cf=%x' % (ba, cf)))
        elif fn in ('Player_UpdateDead', 'PlayerBody_UpdateDead'):
            pre = 'obj.ctl.' if fn == 'Player_UpdateDead' else 'ctl.'
            sa = a.get(pre + 'body.sel[0].anim'); bf = iv(a.get(pre + 'bodyAnimFlags')); ba = a.get(pre + 'bodyAnim')
            if ba in (0x27, 0x28, 0x29, 0x2A):
                add(e, 'bodyAnim_pared=%x' % ba, w(c, ' sa=%s bf=%x' % (sa, bf)))
            if sa in (0x27, 0x28):
                add(e, 'sel_anim=%x bf&2=%d' % (sa, bf & 2), w(c, ' ba=%s' % ba))
        elif fn == 'SoundQueue_Push':
            add(e, 'llamadas', w(c))
            for m in c['mem']:
                if m[0] == 'g_SoundQueueTail':
                    add(e, 'tail %s->%s' % (m[1], m[2]), w(c))
        elif fn == 'Player_SelectWeapon':
            add(e, 'llamadas', w(c))
            fl = iv(a.get('obj.ctl.flags')); z = iv(a.get('obj.ctl.zoom'))
            if fl & (0x40 | 0x200000):
                add(e, 'ajo1_con_mira', w(c, ' zoom=%d' % z))
                if (z >> 2 if z >> 2 > 400 else 400) != (z >> 1 if z >> 1 > 400 else 400):
                    add(e, 'ajo1_zoom_distinto', w(c, ' zoom=%d' % z))
            sl = iv(a.get('obj.ctl.slot'))
            add(e, 'ajo2_clip[slot]==0' if iv(a.get('obj.ctl.clip[%d]' % sl)) == 0 else 'ajo2_clip[slot]!=0', w(c))
        elif fn == 'Player_GetCtlMode':
            fl = iv(a.get('ctl.flags')); wp = a.get('ctl.weapon')
            if fl & 0x20 and wp in (9, 7):
                add(e, 'aje_apunta_arma=%s' % wp, w(c))
        elif fn == 'Player_ThrowGrenade':
            rel = iv(g.get('released')); ch = iv(g.get('throwCharge')); wp = a.get('obj.ctl.weapon')
            sl = iv(a.get('obj.ctl.slot')); clip = iv(a.get('obj.ctl.clip[%d]' % sl)); tt = iv(a.get('obj.ctl.throwTimer'))
            if rel & 0xFF and clip != 0 and tt == 0:
                add(e, 'lanza_arma=%s %s' % (wp, 'larga' if ch >= 0xC else 'corta'), w(c, ' ch=%d' % ch))
            if wp == 10:
                add(e, 'alemana_en_mano', w(c))
    return fn, path, {k: v for k, v in e.items()}


if __name__ == '__main__':
    inv = json.load(open('vec_inv.json'))['inv']
    fns = sys.argv[1:]
    items = []
    for fn in fns:
        vistos = {}
        for d, s, k in inv.get(fn, []):
            vistos.setdefault(k, d)
        for k, d in vistos.items():
            items.append((fn, d + '/vectores/' + fn + '.txt', d))
    items.sort(key=lambda x: -os.path.getsize(B + x[1]))
    out = collections.defaultdict(dict)
    with Pool(10) as pool:
        for fn, path, e in pool.imap_unordered(run, items):
            out[fn][path] = e
    json.dump(out, open('vec_res_%s.json' % ('_'.join(f[:12] for f in fns) if len(fns) < 4 else 'varios%d' % len(fns)), 'w'), indent=0)
    for fn in fns:
        agg = collections.defaultdict(lambda: [0, []])
        for path, e in out[fn].items():
            for k, (n, ej) in e.items():
                agg[k][0] += n
                agg[k][1] += ej[:3]
        print('==', fn, len(out[fn]), 'archivos')
        for k in sorted(agg):
            print('  ', k, agg[k][0], agg[k][1][:5])
