# PlayerAxisWith / PlayerAxisWithFlag: llamadas con *v != 0 cuyo mando tiene algún byte analógico distinto de 0x80 y
# los bytes de los botones de la cruceta (arriba/abajo, bits 0x1000/0x4000 de la palabra) sin pulsar: candidatas a
# la rama del stick de andar como cabeceo (CtlAxisValueWith). Reutiliza g4_lib/vec de t9f/ramas (solo lectura).
import sys, os, collections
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
        v = s32b(c, 'v', True)
        if v is None: v = s32b(c, 'v', False)
        dentro = c['paso'] < acuerdo(g)
        aim = bool(c['antes'].get('ctl.flags', 0) & 0x20)
        k = ('antes del acuerdo' if dentro else 'después del acuerdo') + (' v!=0' if v else ' v=0') + (' AIMING' if aim else '')
        c1[k] += 1
        if v and len(ej[k]) < 4: ej[k].append('%s@%d pad=%s v=%d' % (g, c['paso'], ' '.join(pad), v))
    print(f)
    for k in sorted(c1): print('   %-40s %6d %s' % (k, c1[k], ' | '.join(ej[k])))
