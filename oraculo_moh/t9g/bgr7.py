# bgr7.py (t9g): Powerup_Grant con los dos jugadores vivos pone el tiempo en positivo (600, 1200 o 1800). En las trazas
# LEVEL2P (t9r6/agente2/trazas_unicas.json y t9g) busca powerups[i].time que pasa a una duración positiva desde algo que
# no es ella misma, su negativo (quitar la pausa en Powerups_Update) ni uno más (la cuenta atrás), y en los Powerup_Grant de todos los
# vectores, el signo del tiempo que escriben.
import json, os, re, hashlib
fs = json.load(open('t9r6/agente2/trazas_unicas.json'))
for r, ds, f2 in os.walk('t9g'):
    fs += [os.path.join(r, f) for f in f2 if f.endswith('.traza.txt')]
pat = re.compile(rb'(\S*powerups\[\d\]\.time)=(-?\d+)')
vivos = []
for f in fs:
    if not os.path.exists(f): continue
    ult = {}
    for l in open(f, 'rb'):
        if b'.time=' not in l: continue
        for m in pat.finditer(l):
            k, v = m[1], int(m[2]); a = ult.get(k, 0)
            if v in (600, 1200, 1800) and a not in (v, -v, v + 1): vivos.append((f, k.decode(), a, v))
            ult[k] = v
print(len(fs), 'trazas;', len(vivos), 'potenciadores dados con los dos vivos', vivos[:3])
vistos = set(); sig = {}
for r, ds, f2 in os.walk('.'):
    ds[:] = [d for d in ds if not d.startswith(('worktrees', 'target'))]
    if 'Powerup_Grant.txt' not in f2: continue
    b = open(os.path.join(r, 'Powerup_Grant.txt'), 'rb').read(); h = hashlib.md5(b).hexdigest()
    if h in vistos: continue
    vistos.add(h)
    for m in re.finditer(rb'powerups\[\d\]\.time: -?\d+ -> (-?\d+)', b):
        s = 'positivo' if int(m[1]) > 0 else 'negativo'; sig[s] = sig.get(s, 0) + 1
print(len(vistos), 'Powerup_Grant.txt distintos; el tiempo que escriben:', sig)
