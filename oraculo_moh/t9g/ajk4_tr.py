# ajk4_tr.py (t9g): pasos con el jugador 2 muerto (OBJ_DEAD) y el 1 vivo, en todos los jugadores.txt de oraculo_moh
# (una vez cada archivo igual): la distancia de Player_OnTouch (inl_ApproxLen2: x + z - min/2) entre los dos. Solo el
# jugador 1 resuelve el choque, así que es el único caso en que importa que el otro esté muerto.
import os, re, hashlib
vistos = set(); mins = []
for r, ds, fs in os.walk('.'):
    ds[:] = [d for d in ds if not d.startswith(('worktrees', 'target'))]
    if 'jugadores.txt' not in fs: continue
    b = open(os.path.join(r, 'jugadores.txt'), 'rb').read(); h = hashlib.md5(b).hexdigest()
    if h in vistos: continue
    vistos.add(h)
    pasos = {}
    for l in b.decode('utf-8', 'replace').splitlines():
        d = dict(re.findall(r'(\S+)=(-?\d+)', l))
        if 'paso' in d: pasos.setdefault(int(d['paso']), {})[int(d['k'])] = d
    for p, js in pasos.items():
        if 0 in js and 1 in js and int(js[1]['flags']) & 0x20000000 and not int(js[0]['flags']) & 0x20000000:
            x = abs(int(js[0]['pos.x']) - int(js[1]['pos.x'])) >> 16; z = abs(int(js[0]['pos.z']) - int(js[1]['pos.z'])) >> 16
            mins.append((x + z - (min(x, z) >> 1), r, p))
mins.sort()
print(len(vistos), 'jugadores.txt distintos;', len(mins), 'pasos con el 2 muerto y el 1 vivo; los más cerca:', mins[:4])
print('a 300 o menos:', sum(m[0] <= 300 for m in mins))
