# q15: pasos de muerte de un jugador con el otro cerca, en todos los Player_OnTouch de vectores_t9.
import glob, os, re, sys
DEAD = 0x20000000
raiz = sys.argv[1]
tot = 0
for f in sorted(glob.glob(os.path.join(raiz, '*', 'vectores', 'Player_OnTouch.txt'))):
    g = f.split(os.sep)[-3]
    calls = []; cur = None
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'llamada (\d+) paso=(\d+)', line)
        if m:
            cur = {'n': int(m[1]), 'paso': int(m[2])}; calls.append(cur); continue
        if cur is None: continue
        m = re.match(r'\s+\*(obj|other)\.(type|flags|pos\.x|pos\.z|handle)=(-?\d+)', line)
        if m and (m[1] + '.' + m[2]) not in cur:
            cur[m[1] + '.' + m[2]] = int(m[3])
    pp = [c for c in calls if c.get('other.type') == 1 and c.get('obj.type') == 1]
    muertos = {}  # handle -> primer paso visto muerto
    vivos = {}    # handle -> último paso visto vivo
    for c in pp:
        for k in ('obj', 'other'):
            h = c[k + '.handle']
            if c[k + '.flags'] & DEAD:
                muertos.setdefault(h, []).append(c)
            else:
                vivos.setdefault(h, []).append(c['paso'])
    for h, cs in muertos.items():
        pasos_vivo = vivos.get(h, [])
        for c in cs:
            # paso de la muerte: el anterior (paso-1) lo vio vivo, o es el primero muerto tras verlo vivo
            antes = [p for p in pasos_vivo if p < c['paso']]
            if antes and max(antes) >= c['paso'] - 1:
                dx = (c['obj.pos.x'] - c['other.pos.x']) >> 16
                dz = (c['obj.pos.z'] - c['other.pos.z']) >> 16
                print(f"{g} llamada {c['n']} paso {c['paso']}: muere {h:08x}, vivo hasta {max(antes)}, dx {dx} dz {dz}")
                tot += 1
print('pasos de muerte con choque registrado:', tot)
