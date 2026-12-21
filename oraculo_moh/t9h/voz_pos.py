# La posición de la voz de enfundar (g_Voices[i].x/y/z = obj.pos >> 16 al llamar) frente a la del jugador al final del
# paso (jugadores.txt, la que pasa el port: e.pos tras Player_Update), en las grabaciones que traen las dos.
import glob, os, re, sys
raiz = sys.argv[1]; n = dif = 0; sinj = 0
for f in sorted(glob.glob(os.path.join(raiz, '*', 'vectores', 'Player_HolsterWeapon.txt'))):
    d = os.path.dirname(os.path.dirname(f)); g = os.path.basename(d)
    jf = os.path.join(d, 'jugadores.txt')
    jug = {}
    if os.path.exists(jf):
        for line in open(jf):
            m = re.match(r'jugador paso=(\d+) k=(\d+) (.*)', line)
            if m:
                kv = dict(x.split('=') for x in m[3].split())
                jug[(int(m[1]), int(m[2]))] = kv
    acu = os.path.join(d, 'acuerdo.txt')
    hasta = int(open(acu).read().split()[0]) if os.path.exists(acu) else 10**9
    cur = None; calls = []
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'llamada (\d+) paso=(\d+)', line)
        if m: cur = {'n': m[1], 'paso': int(m[2])}; calls.append(cur); continue
        if cur is None: continue
        m = re.match(r'\s+\*obj\.(handle|pos\.x|pos\.y|pos\.z)=(-?\d+)', line)
        if m and m[1] not in cur: cur[m[1]] = int(m[2])
        m = re.match(r'\s+mem g\.g_Voices\[\d+\]\.([xyz]): (-?\d+) -> (-?\d+)', line)
        if m: cur['v' + m[1]] = int(m[3])
    # el primer jugador: el handle menor
    hs = sorted({c['handle'] for c in calls})
    for c in calls:
        if 'vx' not in c and 'vz' not in c: continue
        k = hs.index(c['handle']) if len(hs) > 1 else None
        pre = [c['pos.' + a] >> 16 for a in 'xyz']
        voz = [c.get('v' + a, pre[i]) for i, a in enumerate('xyz')]
        assert voz == pre, (g, c['n'], voz, pre)
        key = None
        for kk in (0, 1):
            v = jug.get((c['paso'], kk))
            if v and k == kk: key = v
        if key is None or c['paso'] >= hasta:
            sinj += 1; continue
        post = [int(key['pos.' + a]) >> 16 for a in 'xyz']
        n += 1
        if post != voz:
            dif += 1; print(f"{g} llamada {c['n']} paso {c['paso']}: voz {voz}, fin del paso {post}")
print(f'voz = obj.pos>>16 en todas; {n} con jugadores.txt, {dif} distintas del final del paso; {sinj} sin dato del final')
