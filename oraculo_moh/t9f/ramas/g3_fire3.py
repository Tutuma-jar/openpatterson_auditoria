# En las trazas: pasos en que un jugador gasta una bala (clip[slot] baja) por arma, con el potenciador de cadencia o la mira.
import os, collections
from vec import folders
pref = {'jugador.ctl.': 0, 'obj[00040003].ctl.': 0, 'obj[00050004].ctl.': 1}
cnt = collections.Counter(); ej = {}
for g, p, _ in folders():
    t = os.path.join(p, g + '.traza.txt')
    if not os.path.exists(t): continue
    st = [dict(), dict()]; paso = 0
    for l in open(t, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            paso = int(l[2:]); continue
        for pf, k in pref.items():
            if l.startswith(pf):
                n, _, v = l[len(pf):].strip().partition('=')
                try: v = int(v)
                except: break
                s = st[k]
                if n.startswith('clip[') and n == 'clip[%d]' % s.get('slot', 0) and v == s.get(n, 0) - 1 and paso > 2:
                    key = (s.get('weapon'), 'cadencia' if s.get('powerFlags', 0) & 8 else '-', 'mira' if s.get('flags', 0) & 0x200040 else '-')
                    cnt[key] += 1
                    if key not in ej: ej[key] = '%s@%d/j%d' % (g, paso, k)
                s[n] = v
                break
for k, v in sorted(cnt.items(), key=str): print(k, v, ej[k])
