# r6xo.py (t9g): Powerup_Expire del empujón (FORCE, clase 14) apaga g_PushDir solo si el otro jugador no lo tiene. En
# las trazas LEVEL2P (t9r6/agente2/trazas_unicas.json y t9g) sigue, por jugador, la clase de cada ranura y numPowerups,
# y cuenta los pasos en que los dos tienen el empujón a la vez; y en los Powerup_Expire de oraculo_moh, los del empujón.
import json, os, re, hashlib
fs = json.load(open('t9r6/agente2/trazas_unicas.json'))
for r, ds, f2 in os.walk('t9g'):
    fs += [os.path.join(r, f) for f in f2 if f.endswith('.traza.txt')]
pk = re.compile(rb'(\S*)\.ctl\.powerups\[(\d)\]\.kind=(-?\d+)'); pn = re.compile(rb'(\S*)\.ctl\.numPowerups=(-?\d+)')
ambos = 0; donde = []; con_empuje = 0
for f in fs:
    if not os.path.exists(f): continue
    kind = {}; num = {}
    for l in open(f, 'rb'):
        if b'owerups' not in l: continue
        for m in pk.finditer(l): kind[(m[1], int(m[2]))] = int(m[3])
        for m in pn.finditer(l): num[m[1]] = int(m[2])
        tienen = [j for j in num if any(kind.get((j, i)) == 14 for i in range(num[j]))]
        con_empuje += len(tienen) > 0
        if len(tienen) >= 2: ambos += 1; donde.append(f)
print(len(fs), 'trazas;', con_empuje, 'líneas con alguien con el empujón;', ambos, 'con los dos a la vez', donde[:2])
