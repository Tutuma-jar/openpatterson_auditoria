# pwr.py (t9g): el número de potenciadores a la vez (numPowerups) más alto en las 85 trazas LEVEL2P distintas
# (t9r6/agente2/trazas_unicas.json) y las de t9g; pwr y pwk solo cambian algo con tres o más.
import json, os, re
fs = json.load(open('t9r6/agente2/trazas_unicas.json'))
for r, ds, f2 in os.walk('t9g'):
    fs += [os.path.join(r, f) for f in f2 if f.endswith('.traza.txt')]
mx = 0; donde = None; n3 = 0
pat = re.compile(rb'numPowerups=(\d+)')
for f in fs:
    if not os.path.exists(f): continue
    for l in open(f, 'rb'):
        for m in pat.finditer(l):
            v = int(m[1])
            if v > mx: mx, donde = v, f
            n3 += v >= 3
print(len(fs), 'trazas; numPowerups máximo', mx, 'en', donde, '; líneas con 3 o más:', n3)
