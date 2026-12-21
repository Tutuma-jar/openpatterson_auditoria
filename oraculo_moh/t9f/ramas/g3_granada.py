# Cambios de ctl.weapon desde una granada (3/10) en los pasos comparados, con la munición de la ranura que deja.
import os, collections
from g3_update import acuerdo, base
pref = {'jugador.ctl.': 0, 'obj[00040003].ctl.': 0, 'obj[00050004].ctl.': 1}
tot = collections.Counter(); ej = collections.defaultdict(list)
for g in sorted(os.listdir(base)):
    t = os.path.join(base, g, g + '.traza.txt')
    if not os.path.exists(t) or not os.path.exists(os.path.join(base, g, 'jugadores.txt')): continue
    hasta = acuerdo(g); st = [dict(), dict()]; paso = 0; prevw = [None, None]
    for l in open(t, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            for k in (0, 1):
                w = st[k].get('weapon')
                if prevw[k] in (3, 10) and w != prevw[k] and paso > 1:
                    s = st[k].get('slot', 0)
                    vacia = st[k].get('clip[%d]' % s) == 0
                    key = 'deja granada'
                    tot[key] += 1
                    if len(ej[key]) < 5: ej[key].append('%s@%d/j%d' % (g, paso, k))
                prevw[k] = w
            paso = int(l[2:])
            if paso >= hasta: break
            continue
        for p, k in pref.items():
            if l.startswith(p):
                n, _, v = l[len(p):].strip().partition('=')
                try: st[k][n] = int(v)
                except: pass
print(dict(tot), dict(ej))
