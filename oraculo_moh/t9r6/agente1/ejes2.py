# PlayerAxisWith(Flag) con stick: cuántas llevan el stick de andar (4.º byte analógico, LY) fuera del centro
# (|LY-0x80| > 0x20), con el de cabeceo (RY, 2.º) en el centro, y qué *v deja el nativo; para WithFlag, si apunta.
import sys, collections
sys.path.insert(0, r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f/ramas')
sys.dont_write_bytecode = True
exec(open(r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f/ramas/g4_ejes2.py').read().split("for f in ['PlayerAxis'")[0])
for f in ['PlayerAxisWith', 'PlayerAxisWithFlag']:
    c1 = collections.Counter(); ej = collections.defaultdict(list)
    for g, c in calls(f):
        e = entrada(g)
        if e is None or c['paso'] - 1 >= len(e): continue
        pad = e[c['paso'] - 1][c['args']['pad']]
        if all(x == '80' for x in pad[1:]): continue
        rx, ry, lx, ly = [int(x, 16) for x in pad[1:5]]
        v = s32b(c, 'v', True)
        if v is None: v = s32b(c, 'v', False)
        aim = bool(c['antes'].get('ctl.flags', 0) & 0x20)
        andar = abs(ly - 0x80) > 0x20
        cab = abs(ry - 0x80) > 0x20
        k = 'andar=%d cabeceo=%d aim=%d v%s' % (andar, cab, aim, '!=0' if v else '=0')
        c1[k] += 1
        if len(ej[k]) < 3: ej[k].append('%s@%d pad=%s v=%d' % (g, c['paso'], ' '.join(pad), v))
    print(f)
    for k in sorted(c1): print('   %-36s %6d %s' % (k, c1[k], ' | '.join(ej[k])))
