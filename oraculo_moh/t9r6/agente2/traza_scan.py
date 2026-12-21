# Recorre las trazas del nativo LEVEL2P (solo lectura) llevando el estado de los dos jugadores y de los globales
# que interesan, y cuenta por paso las condiciones de las mutaciones vivas. Uso: python traza_scan.py  -> traza_res.json
import json, os, re, sys, collections
from multiprocessing import Pool

B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'

CTL = set('''flags powerFlags numPowerups knockFrames knock.x knock.z recoil recoilAdd zoom zoomGoal weapon slot
throwDelay throwTimer throwCharge crossX crossY crossRangeX crossRangeY fireShift fireDelay kills bodyAnim body.sel[0].anim
bodyAnimFlags ctlMode yaw autoFire fireWait damageUpShift damageDownShift slowShift airParam ctlScheme flagsPrev'''.split())
for i in range(4):
    CTL.add('powerups[%d].kind' % i); CTL.add('powerups[%d].time' % i)
for i in range(8):
    CTL.add('clip[%d]' % i); CTL.add('ammo[%d]' % i)
OBJ = set('flags state health pos.x pos.y pos.z vel.x vel.y vel.z speed onGround invulnFrames hParent'.split())
G = set('''g_SlotCount g_GameOpts.p1ZoomAim g_GameOpts.p2ZoomAim g_GameOpts.cheatsOn g_MatchOver g_pPlayerObj g_pPlayerObj2
g_LevelShots g_LevelHits g_LevelHitsTaken g_LevelMelee g_LevelKills g_LevelReloads g_LevelPropsBroken g_PadAnalog[0] g_PadAnalog[1]
g_MatchKillLimit g_MatchTimeLimit'''.split())
for i in range(13):
    for k in ('flags', 'ammo', 'ammoMax', 'kills', 'fireDelay'):
        G.add('g_Weapons[%d].%s' % (i, k))
for i in range(8):
    G.add('g_SlotWeapons[%d]' % i)

OBJ_DEAD = 0x20000000


def num(v):
    try:
        return int(v)
    except ValueError:
        return v


def ev_init():
    return collections.defaultdict(lambda: [0, []])


def add(ev, k, paso, extra=''):
    e = ev[k]
    e[0] += 1
    if len(e[1]) < 6:
        e[1].append('%d%s' % (paso, extra))


def approx_len2(x, z):
    x = abs(x); z = abs(z)
    m = min(x, z)
    return x + z - (m >> 1)


def s32(v):
    v &= 0xFFFFFFFF
    return v - (1 << 32) if v & 0x80000000 else v


def push_c(a, b):
    """empuje del Player_OnTouch entre jugadores (player.c:1963) con las posiciones a, b; None si no se tocan."""
    dx = s32(a[0] - b[0]); dz = s32(a[1] - b[1])
    d = approx_len2(dx, dz)
    if d > 0x012C0000 or (d >> 16) == 0:
        return None
    k = int(0x9600 / (d >> 16))
    rx = abs(s32((dx >> 2) * k)); sx = (rx >> 6) + (rx >> 0xA)
    rz = abs(s32((dz >> 2) * k)); sz = (rz >> 6) + (rz >> 0xA)
    px = sx - (dx >> 1) if dx > 0 else sx + (dx >> 1)
    pz = sz - (dz >> 1) if dz > 0 else sz + (dz >> 1)
    return px, pz, d


def scan(path):
    ev = ev_init()
    g = {}
    st = {'p0': {}, 'p1': {}}
    prev = {'p0': {}, 'p1': {}}
    pref1 = None
    paso = None
    header = ''
    maxima = collections.Counter()
    vistos = collections.defaultdict(set)

    def gi(k, d=0):
        v = g.get(k, d)
        return v if isinstance(v, int) else d

    def evaluar(paso):
        if paso is None:
            return
        P = {}
        for p in ('p0', 'p1'):
            S = st[p]; Pp = prev[p]
            if not S:
                continue
            o = 'p1' if p == 'p0' else 'p0'
            Q = st[o]
            def v(k, d=0, X=S):
                x = X.get(k, d)
                return x if isinstance(x, int) else d
            pf = v('ctl.powerFlags'); fl = v('obj.flags'); cf = v('ctl.flags')
            alive = not (fl & OBJ_DEAD)
            ppf = v('ctl.powerFlags', X=Pp); pfl = v('obj.flags', X=Pp); pcf = v('ctl.flags', X=Pp)
            palive = not (pfl & OBJ_DEAD)
            w = v('ctl.weapon'); slot = v('ctl.slot')
            # potenciadores
            if pf & (1 << 11) and alive:
                add(ev, 'akc1_slow_vivo', paso, p)
                if v('obj.speed') != 0 or v('obj.vel.x') != 0:
                    add(ev, 'akc1_slow_vivo_moviendose', paso, p)
            if pf & (1 << 10) and alive:
                add(ev, 'akc2_freeze_vivo', paso, p)
            if pf & (1 << 8) and alive:
                add(ev, 'air_vivo', paso, p)
                if v('obj.onGround', X=Pp) != 0 and v('obj.onGround') == 0 and v('obj.vel.y') < 0:
                    add(ev, 'ajc3_salto_con_air', paso, p)
            if pf & (1 << 15) and alive:
                add(ev, 'blink_vivo', paso, p)
                if Pp and palive:
                    dx = abs(v('obj.pos.x') - v('obj.pos.x', X=Pp)) >> 16
                    dz = abs(v('obj.pos.z') - v('obj.pos.z', X=Pp)) >> 16
                    if dx + dz > 600:
                        add(ev, 'ajc8_blink_salto_de_sitio', paso, p + ' d=%d' % (dx + dz))
            if v('ctl.numPowerups') > 0:
                add(ev, 'ajc14_numPowerups>0', paso, p)
            if pf & (3 << 6):
                add(ev, 'dano_updown_activo', paso, p + ' pf=%x' % pf)
            # muertes
            if not alive and palive and Pp:
                ba = v('ctl.bodyAnim')
                add(ev, 'muertes', paso, p)
                if ba in (0x25, 0x26):
                    add(ev, 'muerte_lanzado', paso, p)
                    if pf & (1 << 8) or ppf & (1 << 8):
                        add(ev, 'ahk3_lanzado_con_air', paso, p)
                if pf & (1 << 8) or ppf & (1 << 8):
                    add(ev, 'muerte_con_air', paso, p)
            if not alive:
                ba = v('ctl.bodyAnim'); sa = v('ctl.body.sel[0].anim', -1)
                if ba in (0x27, 0x28, 0x29, 0x2A) or sa in (0x27, 0x28):
                    add(ev, 'ahb5_pared', paso, p + ' ba=%x sa=%x' % (ba, sa))
            if v('obj.pos.y') > 0x13880000:
                add(ev, 'ajc1_pos.y>0x13880000', paso, p)
            maxima['pos.y_max'] = max(maxima['pos.y_max'], v('obj.pos.y'))
            # empujon
            if Pp and v('ctl.knockFrames', X=Pp) != 0 and palive:
                if pcf & 2:
                    add(ev, 'ajc7_knock_agachado', paso, p)
                else:
                    add(ev, 'knock_de_pie', paso, p)
                    if v('ctl.knock.x', X=Pp) != 0:
                        add(ev, 'ajc6_knock_de_pie_knockx!=0', paso, p)
            # zum / mira
            if cf & 0x40:
                add(ev, 'ajc9_PL_SCOPE', paso, p)
            if v('ctl.zoomGoal') == 0x98F:
                vistos['zoomGoal'].add(0x98F)
            if v('ctl.zoom') >= 0x191 and not (cf & 0x200000) and alive:
                add(ev, 'aku5_zoom>=0x191_sin_suave', paso, p)
            if cf & 0x100:
                add(ev, 'scope_mask', paso, p)
                if Pp and v('ctl.yaw') != v('ctl.yaw', X=Pp):
                    add(ev, 'aks1_scope_mask_con_giro', paso, p)
            if v('ctl.recoil') != 0 or v('ctl.recoilAdd') != 0:
                add(ev, 'ajc12_recoil_o_recoilAdd!=0', paso, p + ' r=%x a=%x' % (v('ctl.recoil'), v('ctl.recoilAdd')))
            crx = v('ctl.crossRangeX'); cx = v('ctl.crossX')
            vistos['crossRangeX'].add(crx); vistos['crossRangeY'].add(v('ctl.crossRangeY'))
            if crx and cx >= crx + 0x100:
                add(ev, 'akx3_crossX_borde_dcho', paso, p + ' cx=%x' % cx)
            if v('obj.hParent') != 0:
                add(ev, 'ahc1_hParent!=0', paso, p + ' ' + str(S.get('obj.hParent')))
            td = v('ctl.throwDelay')
            vistos['throwDelay'].add(td)
            if Pp and v('ctl.throwTimer', X=Pp) == 0 and v('ctl.throwTimer') != 0:
                add(ev, 'ajd1_empieza_lanzamiento', paso, p + ' w=%d td=%x' % (w, td))
            if w == 7 and alive:
                add(ev, 'ajd2_saludo_en_mano', paso, p)
            if cf & 0x20:
                if w == 9:
                    add(ev, 'aje1_apunta_silenciada', paso, p)
                if w == 7:
                    add(ev, 'aje2_apunta_saludo', paso, p)
            vistos['weapon'].add(w)
            # disparo con cadencia
            if Pp and v('ctl.weapon', X=Pp) == w and v('ctl.slot', X=Pp) == slot:
                c0 = v('ctl.clip[%d]' % slot, X=Pp); c1 = v('ctl.clip[%d]' % slot)
                if c1 < c0 and w not in (3, 10, 7):
                    add(ev, 'disparos', paso, '')
                    if ppf & (1 << 3) or pf & (1 << 3):
                        fd = v('ctl.fireDelay'); fs = v('ctl.fireShift')
                        if abs(fd) > (1 << fs):
                            add(ev, 'ajn1_disparo_cadencia_largo', paso, p + ' fd=%d fs=%d' % (fd, fs))
                        elif fd > 0:
                            add(ev, 'ajn2_disparo_cadencia_corto_pos', paso, p + ' fd=%d fs=%d' % (fd, fs))
                        else:
                            add(ev, 'disparo_cadencia_corto_neg', paso, p)
            # cambio de arma saliendo de la mira con mucho zum
            if Pp and v('ctl.weapon', X=Pp) != w and pcf & (0x40 | 0x200000):
                add(ev, 'ajo1_cambio_con_mira', paso, p + ' zoom=%d' % v('ctl.zoom', X=Pp))
                if v('ctl.zoom', X=Pp) >= 800:
                    add(ev, 'ajo1_cambio_con_mira_zoom>=800', paso, p)
            if Pp and v('ctl.weapon', X=Pp) != w:
                add(ev, 'cambios_de_arma', paso, p)
            # invulnerabilidad
            if v('obj.invulnFrames') > 0:
                add(ev, 'invulnFrames>0', paso, p + ' %d' % v('obj.invulnFrames'))
            # salud que baja con daño arriba/abajo del otro o propio
            if Pp and v('obj.health') < v('obj.health', X=Pp):
                add(ev, 'salud_baja', paso, p)
                qpf = Q.get('ctl.powerFlags', 0) if isinstance(Q.get('ctl.powerFlags', 0), int) else 0
                qppf = prev[o].get('ctl.powerFlags', 0) if isinstance(prev[o].get('ctl.powerFlags', 0), int) else 0
                if (qpf | qppf) & (1 << 6):
                    add(ev, 'agh1_herido_con_damageup_del_otro', paso, p)
                if (qpf | qppf) & (1 << 7):
                    add(ev, 'agh2_herido_con_damagedown_del_otro', paso, p)
                if (pf | ppf) & (3 << 6):
                    add(ev, 'herido_con_damage_updown_propio', paso, p)
                if v('obj.invulnFrames', X=Pp) > 0:
                    add(ev, 'agh3_herido_con_invuln', paso, p)
            # potenciadores: renovación (bgr3) y FORCE que acaba (bex3)
            if Pp:
                n0 = v('ctl.numPowerups', X=Pp); n1 = v('ctl.numPowerups')
                for i in range(min(n0, n1)):
                    k0 = v('ctl.powerups[%d].kind' % i, X=Pp); k1 = v('ctl.powerups[%d].kind' % i)
                    t0 = v('ctl.powerups[%d].time' % i, X=Pp); t1 = v('ctl.powerups[%d].time' % i)
                    if k0 == k1 and t1 > t0 + 1 and t1 not in (-t0, -t0 + 1, -t0 - 1):
                        add(ev, 'bgr3_renovado', paso, p + ' k=%d %d->%d' % (k1, t0, t1))
                if ppf & (1 << 14) and not pf & (1 << 14):
                    qf = Q.get('ctl.powerFlags', 0); qf = qf if isinstance(qf, int) else 0
                    qpf2 = prev[o].get('ctl.powerFlags', 0); qpf2 = qpf2 if isinstance(qpf2, int) else 0
                    add(ev, 'force_acaba', paso, p + ' otro=%x' % (qf | qpf2))
                    if ((qf | qpf2) >> 14) & 1 != ((qf | qpf2) >> 8) & 1:
                        add(ev, 'bex3_force_acaba_otro_force_xor_air', paso, p)
        # entre los dos
        a = st['p0']; b = st['p1']
        if a and b:
            def vv(X, k):
                x = X.get(k, 0)
                return x if isinstance(x, int) else 0
            da = vv(a, 'obj.flags') & OBJ_DEAD; db = vv(b, 'obj.flags') & OBJ_DEAD
            pa = (vv(a, 'obj.pos.x'), vv(a, 'obj.pos.z')); pb = (vv(b, 'obj.pos.x'), vv(b, 'obj.pos.z'))
            r = push_c(pa, pb)
            if r is not None:
                px, pz, d = r
                if not da and not db:
                    add(ev, 'cerca_vivos', paso, '')
                    if px > 0x320000 or pz > 0x320000:
                        add(ev, 'ajk1_ahm1_empuje>tope(fin de paso)', paso, ' px=%x pz=%x d=%x' % (px, pz, d))
                    maxima['empuje_max'] = max(maxima['empuje_max'], px, pz)
                elif da or db:
                    add(ev, 'ajk4_muerto_a_menos_de_300', paso, ' da=%d db=%d d=%d' % (bool(da), bool(db), d >> 16))
            # fin de partida: quién gana
            mo = gi('g_MatchOver')
            if mo and not P_mo[0]:
                k0 = vv(a, 'ctl.kills'); k1 = vv(b, 'ctl.kills')
                add(ev, 'fin_partida', paso, ' %d-%d' % (k0, k1))
                if k0 > k1:
                    add(ev, 'aho1_gana_jugador1(p0)', paso, ' %d-%d' % (k0, k1))
                elif k1 > k0:
                    add(ev, 'gana_jugador2', paso, '')
                else:
                    add(ev, 'empate', paso, '')
            P_mo[0] = mo
        # globales
        sc = gi('g_SlotCount')
        if sc:
            vistos['g_SlotCount'].add(sc)
            sw = tuple(gi('g_SlotWeapons[%d]' % i, -9) for i in range(sc))
            vistos['sets'].add(sw)
            cheat = gi('g_GameOpts.cheatsOn')
            first = -1; alt = -1; noclip = False
            for i, wpn in enumerate(sw):
                if wpn < 0 or wpn > 12:
                    continue
                f = gi('g_Weapons[%d].flags' % wpn); am = gi('g_Weapons[%d].ammo' % wpn, 0)
                amx = gi('g_Weapons[%d].ammoMax' % wpn, 0)
                if f & 1:
                    noclip = True
                pass
                if (amx if (cheat & 0x40) else am) != -1:
                    if first == -1:
                        first = i
                    if alt == -1 and f & 8:
                        alt = i
            vistos['first_alt'].add((first, alt, cheat))
            if noclip:
                add(ev, 'ahr5_m3c_arma_sin_cargador_en_ranuras', paso, str(sw))
            if sc < 4:
                add(ev, 'bdp7_slotcount<4', paso, str(sc))
        for k in ('g_GameOpts.p1ZoomAim', 'g_GameOpts.p2ZoomAim'):
            if gi(k):
                add(ev, 'm3e_' + k + '!=0', paso, '')
        for k in ('g_LevelShots', 'g_LevelHits', 'g_LevelHitsTaken', 'g_LevelMelee', 'g_LevelKills', 'g_LevelReloads', 'g_LevelPropsBroken'):
            if gi(k):
                add(ev, 'ahe1_' + k + '!=0', paso, str(gi(k)))
        for i in range(13):
            if gi('g_Weapons[%d].kills' % i):
                add(ev, 'ahe1_g_Weapons[%d].kills!=0' % i, paso, '')
        vistos['cheatsOn'].add(gi('g_GameOpts.cheatsOn'))
        vistos['limites'].add((gi('g_MatchKillLimit', -99), gi('g_MatchTimeLimit', -99)))
        vistos['g_Weapons_flags'].add(tuple(gi('g_Weapons[%d].flags' % i, -1) for i in range(13)))
        for p in ('p0', 'p1'):
            prev[p] = dict(st[p])

    P_mo = [0]
    with open(B + path, encoding='utf-8', errors='replace') as f:
        header = f.readline().strip()
        for line in f:
            c = line[0]
            if c == '@':
                evaluar(paso)
                paso = int(line[2:])
                continue
            if c == 'j':
                if line.startswith('jugador.'):
                    k, _, val = line[8:].rstrip('\n').partition('=')
                    if k.startswith('ctl.'):
                        if k[4:] in CTL:
                            st['p0'][k] = num(val)
                    elif k.startswith('obj.'):
                        if k[4:] in OBJ:
                            st['p0'][k] = num(val)
                continue
            if c == 'o':
                if pref1 is not None and line.startswith(pref1):
                    k, _, val = line[len(pref1):].rstrip('\n').partition('=')
                    if k.startswith('ctl.'):
                        if k[4:] in CTL:
                            st['p1'][k] = num(val)
                    elif k in OBJ:
                        st['p1']['obj.' + k] = num(val)
                continue
            if c == 'g' and line.startswith('g.g_'):
                k, _, val = line[2:].rstrip('\n').partition('=')
                if k in G:
                    g[k] = num(val)
                    if k == 'g_pPlayerObj2' and isinstance(g[k], str) and g[k].startswith('obj['):
                        pref1 = g[k] + '.'
        evaluar(paso)
    return path, header, paso, {k: v for k, v in ev.items()}, {k: sorted(map(str, v))[:40] for k, v in vistos.items()}, dict(maxima)


if __name__ == '__main__':
    trazas = json.load(open('trazas_unicas.json'))
    if len(sys.argv) > 1:
        trazas = [t for t in trazas if any(a in t for a in sys.argv[1:])]
    trazas.sort(key=lambda t: -os.path.getsize(B + t))
    out = {}
    with Pool(10) as pool:
        for path, header, paso, ev, vistos, maxima in pool.imap_unordered(scan, trazas):
            out[path] = dict(header=header, ultimo=paso, ev=ev, vistos=vistos, maxima=maxima)
            print(path, paso, len(ev), flush=True)
    json.dump(out, open('traza_res.json' if len(sys.argv) == 1 else 'traza_res_prueba.json', 'w'), indent=0)
