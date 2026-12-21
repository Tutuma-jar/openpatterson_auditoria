# Projectile_Create en todas las corridas con su vector: cuántas son de un arma con WEAPON_PULL_BACK (flags & 2 de
# g_Weapons[g_SlotWeapons[slot]]) y de qué jugador es el proyectil (vuelve.flags2 & OBJ2_PLAYER1/2).
import os, re, sys, glob
R = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh'
def tabla_armas(traza):
    w, s = {}, {}
    with open(traza, encoding='utf-8', errors='replace') as f:
        for l in f:
            if l.startswith('@ ') and l.strip() != '@ 1' and w: break
            m = re.match(r'(?:g\.)?g_Weapons\[(\d+)\]\.flags=(-?\d+)', l)
            if m: w.setdefault(int(m[1]), int(m[2]))
            m = re.match(r'(?:g\.)?g_SlotWeapons\[(\d+)\]=(-?\d+)', l)
            if m and int(m[1]) < 8: s.setdefault(int(m[1]), int(m[2]))
    return w, s
def llamadas(path):
    cur = None
    with open(path, encoding='utf-8', errors='replace') as f:
        for l in f:
            if l.startswith('llamada '):
                if cur: yield cur
                m = re.match(r'llamada (\d+) paso=(\d+)', l); cur = {'n': int(m[1]), 'paso': int(m[2]), 'kv': {}}
            elif cur is not None:
                m = re.match(r'  (\*?[\w.\[\]]+)[=:] ?(.*)', l)
                if m: cur['kv'].setdefault(m[1], m[2])
                if l.startswith('  desde '): cur['desde'] = l.split()[1]
    if cur: yield cur
tot = {}
for v in sorted(glob.glob(R + '/vectores_t9/*/vectores/Projectile_Create.txt')):
    if 'moh99_native_making' in v or 'target' in v: continue
    d = os.path.dirname(os.path.dirname(v)); g = os.path.basename(d)
    tr = os.path.join(d, g + '.traza.txt')
    if not os.path.exists(tr): continue
    w, s = tabla_armas(tr)
    n = pb = p1 = p2 = 0; ej = None; desde = {}
    for c in llamadas(v):
        kv = c['kv']
        if int(kv.get('*shooter.flags', '0')) & 1 == 0: continue
        n += 1
        slot = int(kv.get('*shooter.ctl.slot', '-1'))
        f2 = int(kv.get('*vuelve.flags2', '0'))
        if f2 & 0x1000: p1 += 1
        if f2 & 0x2000: p2 += 1
        desde[c.get('desde')] = desde.get(c.get('desde'), 0) + 1
        if slot in s and w.get(s[slot], 0) & 2:
            pb += 1
            if ej is None: ej = (c['n'], c['paso'], slot, s[slot], kv.get('*vuelve.pos.x'), kv.get('*vuelve.pos.z'))
    print(os.path.relpath(d, R).replace('\\', '/'), f'llamadas={n} pull_back={pb} p1={p1} p2={p2}', desde, 'ej', ej)
