# Cuenta, en Enemy_Fire, las balas o cohetes nuevos (mem obj[H].handle) y cuántos traen en mem rot.x, rot.y, speed y prevPos.
import glob, re, collections
R = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5'
tot = collections.Counter()
for p in sorted(glob.glob(R + '/*/Enemy_Fire.txt')):
    c = collections.Counter()
    cur = None
    def fin():
        if not cur: return
        for h, f in cur.items():
            c['nuevas'] += 1
            for k in ('rot.x', 'rot.y', 'speed', 'prevPos.x', 'type'):
                if k in f: c[k] += 1
    for line in open(p, encoding='utf-8', errors='replace'):
        if line.startswith('llamada'):
            fin(); cur = {}
            continue
        if cur is None or not line.startswith('  mem obj['): continue
        m = re.match(r'  mem obj\[([0-9A-F]{8})\]\.([\w.\[\]]+): (\S+) -> (\S+)', line)
        if not m: continue
        h, k = m.group(1), m.group(2)
        if k == 'handle': cur.setdefault(h, {})
        elif h in cur: cur[h][k] = m.group(4)
    fin()
    print(p.split('/')[-1].split('\\')[0], dict(c)); tot += c
print('total', dict(tot))
