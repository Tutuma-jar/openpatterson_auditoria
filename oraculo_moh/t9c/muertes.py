# muertes.py CARPETA...: por cada muerte, el paso D, el jugador, el paso E en que acaba el cuerpo (BODY_ENDED) y el paso R
# en que pide la vida nueva (LVL_RESPAWN_P1/P2 en Player_UpdateDead), y el acuerdo.
import re, sys, os
for d in sys.argv[1:]:
    d = d.rstrip('/')
    n = os.path.basename(d)
    v = os.path.join(d, 'vectores')
    sd = open(os.path.join(v, 'Player_StartDeath.txt')).read().split('\nllamada ')
    p0 = None
    for l in open(os.path.join(d, n + '.traza.txt')):
        m = re.match(r'g\.g_pPlayerObj=(obj\[\w+\])', l)
        if m: p0 = m.group(1); break
    muertes = []
    for c in sd[1:]:
        paso = int(re.search(r'paso=(\d+)', c).group(1))
        obj = re.search(r'arg obj:p\.Obj=(obj\[\w+\])', c).group(1)
        muertes.append((paso, obj))
    # traza: bodyAnimFlags por paso
    flags = {}
    paso = None
    otro = None
    for l in open(os.path.join(d, n + '.traza.txt')):
        if l.startswith('@ '):
            paso = int(l[2:]); continue
        m = re.match(r'jugador\.ctl\.bodyAnimFlags=(-?\d+)', l)
        if m: flags[(paso, 'p0')] = int(m.group(1))
        m = re.match(r'(obj\[\w+\])\.ctl\.bodyAnimFlags=(-?\d+)', l)
        if m: flags[(paso, m.group(1))] = int(m.group(2))
    ud = open(os.path.join(v, 'Player_UpdateDead.txt')).read().split('\nllamada ')
    resp = []
    for c in ud[1:]:
        m = re.search(r'mem g\.?g_LevelFlags[^:]*: (-?\d+) -> (-?\d+)', c) or re.search(r'mem g_LevelFlags[^:]*: (-?\d+) -> (-?\d+)', c)
        if m:
            a, b = int(m.group(1)), int(m.group(2))
            if (b & 0x30000) & ~a or True:
                resp.append((int(re.search(r'paso=(\d+)', c).group(1)), a, b))
    ac = open(os.path.join(d, 'acuerdo.txt')).read().strip() if os.path.exists(os.path.join(d, 'acuerdo.txt')) else '-'
    print(n, 'p0', p0, 'acuerdo', ac.splitlines()[0][:60] if ac != '-' else '-')
    for D, obj in muertes:
        key = 'p0' if obj == p0 else obj
        E = next((p for p in range(D, D + 400) if flags.get((p, key), 0) & 2), None)
        print('  muerte', D, obj, 'k', 0 if key == 'p0' else 1, 'acaba', E)
    for r in resp[:12]:
        print('  levelflags', r)
