import glob, os, re, sys, collections
c = collections.Counter(); ej = {}
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*', 'vectores', 'Player_OnTouch.txt'))):
    cur = None
    def fin():
        if cur is None: return
        k = (cur.get('type'), cur.get('mov', False), cur.get('vuelve'))
        c[k] += 1; ej.setdefault(k, f"{f.split(os.sep)[-3]} llamada {cur['n']} paso {cur['paso']}")
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'llamada (\d+) paso=(\d+)', line)
        if m:
            fin(); cur = {'n': m[1], 'paso': m[2]}; continue
        if cur is None: continue
        m = re.match(r'\s+\*other\.type=(-?\d+)', line)
        if m and 'type' not in cur: cur['type'] = int(m[1])
        if line.startswith('  despues *obj.move') or line.startswith('  despues *other.move'): cur['mov'] = True
        m = re.match(r'\s*vuelve[= ](-?\d+)', line)
        if m: cur['vuelve'] = int(m[1])
    fin()
for k, v in sorted(c.items(), key=str): print(k, v, ej[k])
