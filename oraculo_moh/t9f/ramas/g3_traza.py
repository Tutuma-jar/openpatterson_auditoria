# Recorre la traza del nativo (paso < acuerdo) y cuenta pasos con campos de los jugadores distintos de 0 / que cambian.
import os, re, sys, collections
from vec import RAIZ
from g3_update import acuerdo, base
KEYS = sys.argv[1].split(',')   # p.ej. ctl.knockFrames,ctl.throwCharge
solo_jug = len(sys.argv) > 2
pref = {'jugador.': 0, 'obj[00040003].': 0, 'obj[00050004].': 1}
cnt = collections.Counter(); chg = collections.Counter(); ej = collections.defaultdict(list)
for g in sorted(os.listdir(base)):
    t = os.path.join(base, g, g + '.traza.txt')
    if not os.path.exists(t): continue
    if solo_jug and not os.path.exists(os.path.join(base, g, 'jugadores.txt')): continue
    hasta = acuerdo(g)
    st = {}; prev = {}; paso = None
    def fin(p):
        for (k, kk), v in st.items():
            if v not in (0, None):
                cnt[kk] += 1
                if len(ej[kk]) < 3: ej[kk].append('%s@%d/j%d' % (g, p, k))
            if prev.get((k, kk)) != v: chg[kk] += 1
        prev.update(st)
    for l in open(t, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            if paso is not None and paso < hasta: fin(paso)
            paso = int(l[2:]);
            if paso >= hasta: break
            continue
        for p, k in pref.items():
            if l.startswith(p):
                rest = l[len(p):].rstrip('\n')
                if rest.startswith('obj.'): rest = rest[4:]
                name, _, v = rest.partition('=')
                if name in KEYS:
                    try: st[(k, name)] = int(v)
                    except: st[(k, name)] = v
print('pasos-jugador con campo != 0 (y cambios):')
for kk in KEYS: print('  %-25s %7d  cambios %6d  %s' % (kk, cnt[kk], chg[kk], ' '.join(ej[kk])))
