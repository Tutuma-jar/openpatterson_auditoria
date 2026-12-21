# Segunda pasada por las trazas LEVEL2P (solo lectura): condiciones que la primera no separaba bien.
import json, os, re, sys, collections
from multiprocessing import Pool
import traza_scan as T

B = T.B
EXTRA_CTL = {'bodyAnimFlags', 'body.sel[0].anim', 'bodyAnim', 'restarts'}
T.CTL |= EXTRA_CTL


def scan(path):
    ev = T.ev_init()
    st = {'p0': {}, 'p1': {}}
    prev = {'p0': {}, 'p1': {}}
    g = {}
    pref1 = None
    paso = None
    spawns = []   # (paso, p, pos_dest, pos_antes, pos_otro)
    esc = None

    def v(X, k, d=0):
        x = X.get(k, d)
        return x if isinstance(x, int) else d

    def evaluar(paso):
        if paso is None:
            return
        sc = v(g, 'g_SlotCount', 4)
        sw = [v(g, 'g_SlotWeapons[%d]' % i, -1) for i in range(sc)]
        for p in ('p0', 'p1'):
            S = st[p]; P = prev[p]; o = 'p1' if p == 'p0' else 'p0'
            if not S or not P:
                continue
            alive = not (v(S, 'obj.flags') & T.OBJ_DEAD); palive = not (v(P, 'obj.flags') & T.OBJ_DEAD)
            slot = v(S, 'ctl.slot'); w = v(S, 'ctl.weapon')
            # ajb3: ninguna otra ranura con municion != -1
            if alive and sc > 1 and all(v(S, 'ctl.ammo[%d]' % j) == -1 for j in range(sc) if j != slot):
                T.add(ev, 'ajb3_otras_ranuras_todas_-1', paso, p)
            # bsw5: municion -1 en la ranura de la mano
            if alive and v(S, 'ctl.ammo[%d]' % slot) == -1:
                T.add(ev, 'bsw5_ammo[slot]==-1', paso, p + ' w=%d' % w)
            # ajn4: arma de cargador con cargador y reserva a 0 (si pulsa, Player_Fire con clip 0)
            if alive and w not in (3, 7, 10) and slot < sc and not (v(g, 'g_Weapons[%d].flags' % w) & 1):
                if v(S, 'ctl.clip[%d]' % slot) == 0 and v(S, 'ctl.ammo[%d]' % slot) == 0:
                    T.add(ev, 'ajn4_clip0_y_ammo0_en_mano', paso, p + ' w=%d' % w)
                if v(S, 'ctl.clip[%d]' % slot) == 0:
                    T.add(ev, 'clip0_en_mano', paso, p)
            # ahb5
            if not alive:
                sa = v(S, 'ctl.body.sel[0].anim', -1); bf = v(S, 'ctl.bodyAnimFlags')
                if sa in (0x27, 0x28):
                    T.add(ev, 'ahb5_sel_anim_27_28', paso, p + ' sa=%x bf=%x' % (sa, bf))
                    if bf & 2:
                        T.add(ev, 'ahb5_sel_anim_27_28_y_BODY_ENDED', paso, p)
                ba = v(S, 'ctl.bodyAnim'); pba = v(P, 'ctl.bodyAnim')
                if ba in (0x25, 0x26) and pba not in (0x25, 0x26):
                    pf = v(S, 'ctl.powerFlags') | v(P, 'ctl.powerFlags')
                    T.add(ev, 'lanzado_empieza', paso, p + ' v=%d,%d,%d' % (v(S, 'obj.vel.x'), v(S, 'obj.vel.y'), v(S, 'obj.speed')))
                    if v(S, 'obj.vel.x') == 0 and v(S, 'obj.speed') == 0:
                        T.add(ev, 'ahk2_lanzado_sin_impulso_horizontal', paso, p)
                    if pf & (1 << 8):
                        T.add(ev, 'ahk3_lanzado_con_air', paso, p)
                if pba in (0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26) or ba in (0x20, 0x21, 0x22):
                    pass
            # muerto cerca del otro
            Q = st[o]
            if Q and not alive and not (v(Q, 'obj.flags') & T.OBJ_DEAD):
                dx = v(S, 'obj.pos.x') - v(Q, 'obj.pos.x'); dz = v(S, 'obj.pos.z') - v(Q, 'obj.pos.z')
                d = T.approx_len2(dx, dz) >> 16
                if d <= 300:
                    T.add(ev, 'ajk4_muerto_vivo_d<=300', paso, p + ' d=%d' % d)
                if d <= 200:
                    T.add(ev, 'ajk4_muerto_vivo_d<=200', paso, p + ' d=%d' % d)
            # reaparece: punto de salida
            if alive and not palive and Q:
                spawns.append((paso, p, (v(S, 'obj.pos.x'), v(S, 'obj.pos.z')), (v(P, 'obj.pos.x'), v(P, 'obj.pos.z')),
                               (v(Q, 'obj.pos.x'), v(Q, 'obj.pos.z')), (v(prev[o], 'obj.pos.x'), v(prev[o], 'obj.pos.z'))))
        for p in ('p0', 'p1'):
            prev[p] = dict(st[p])

    with open(B + path, encoding='utf-8', errors='replace') as f:
        header = f.readline().strip()
        m = re.search(r'escenario=(\d+)', header)
        esc = m.group(1) if m else '?'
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
                        if k[4:] in T.CTL:
                            st['p0'][k] = T.num(val)
                    elif k.startswith('obj.') and k[4:] in T.OBJ:
                        st['p0'][k] = T.num(val)
                continue
            if c == 'o':
                if pref1 is not None and line.startswith(pref1):
                    k, _, val = line[len(pref1):].rstrip('\n').partition('=')
                    if k.startswith('ctl.'):
                        if k[4:] in T.CTL:
                            st['p1'][k] = T.num(val)
                    elif k in T.OBJ:
                        st['p1']['obj.' + k] = T.num(val)
                continue
            if c == 'g' and line.startswith('g.g_'):
                k, _, val = line[2:].rstrip('\n').partition('=')
                if k in T.G:
                    g[k] = T.num(val)
                    if k == 'g_pPlayerObj2' and isinstance(g[k], str) and g[k].startswith('obj['):
                        pref1 = g[k] + '.'
        evaluar(paso)
    return path, header, esc, {k: v for k, v in ev.items()}, spawns


if __name__ == '__main__':
    trazas = json.load(open('trazas_unicas.json'))
    trazas.sort(key=lambda t: -os.path.getsize(B + t))
    out = {}
    with Pool(10) as pool:
        for path, header, esc, ev, spawns in pool.imap_unordered(scan, trazas):
            out[path] = dict(header=header, esc=esc, ev=ev, spawns=spawns)
    json.dump(out, open('traza_res2.json', 'w'), indent=0)
    # puntos de salida conocidos por escenario y far
    pts = collections.defaultdict(set)
    for t, r in out.items():
        for s in r['spawns']:
            pts[r['esc']].add(tuple(s[2]))
    def dxz(a, b):
        dx = abs(a[0] - b[0]); dz = abs(a[1] - b[1]); return dx + dz - (min(dx, dz) >> 1)
    nfar0 = 0; tot = 0; ejem = []
    for t, r in out.items():
        for paso, p, dest, antes, otro, otro_prev in r['spawns']:
            tot += 1
            far = sum(1 for q in pts[r['esc']] if dxz(q, antes) >= 0x07D00000 and dxz(q, otro_prev) >= 0x07D00000)
            if far == 0:
                nfar0 += 1; ejem.append((t, paso, p))
    print('reapariciones', tot, 'con far(conocidos)==0:', nfar0, ejem[:10])
    print({k: len(v) for k, v in pts.items()})
    agg = collections.defaultdict(lambda: [0, []])
    for t, r in out.items():
        for k, (n, ej) in r['ev'].items():
            agg[k][0] += n
            if len(agg[k][1]) < 6:
                agg[k][1].append((t.split('/')[-2], ej[:2]))
    for k in sorted(agg):
        print(k, agg[k][0], agg[k][1])
