# akk1_tr.py (t9g): la espera de Player_AddKills en las trazas LEVEL2P (t9r6/agente2/trazas_unicas.json y t9g): una baja
# en la espera pone killsBlockUntil = g_TickCount, menor que el que había (g_TickCount + 150 al quedar en negativo).
# Cuenta, por objeto, las veces que killsBlockUntil sube (la baja negativa) y las que baja sin llegar a 0 (la espera).
import json, os, re
fs = json.load(open('t9r6/agente2/trazas_unicas.json'))
for r, ds, f2 in os.walk('t9g'):
    fs += [os.path.join(r, f) for f in f2 if f.endswith('.traza.txt')]
sube = baja = 0; donde = []
pat = re.compile(rb'(\S*)killsBlockUntil=(-?\d+)')
for f in fs:
    if not os.path.exists(f): continue
    ult = {}
    for l in open(f, 'rb'):
        if b'killsBlockUntil' not in l: continue
        for m in pat.finditer(l):
            k, v = m[1], int(m[2])
            a = ult.get(k)
            if a is not None and v > a: sube += 1
            if a is not None and 0 < v < a: baja += 1; donde.append(f)
            ult[k] = v
print(len(fs), 'trazas;', sube, 'veces que sube (la espera empieza);', baja, 'que baja sin llegar a 0 (una baja en la espera)', donde[:3])
