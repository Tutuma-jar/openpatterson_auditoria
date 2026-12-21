# ejec.py: para las filas de T9 con prueba cuyo «ejecucion» dice que no hubo llamadas, pone las de vectores_t9.
import csv, io, os, re, collections, sys
RV = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
V9 = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9'
raw = open(RV, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(raw))); campos = csv.DictReader(io.StringIO(raw)).fieldnames
quiero = {x['funcion'] for x in filas if x['tanda'] == 'T9' and x['prueba'] and x['ejecucion'].startswith('ninguna llamada')}
cuenta = collections.defaultdict(dict)
for g in sorted(os.listdir(V9)):
    f = os.path.join(V9, g, g + '.llamadas.txt')
    if not os.path.exists(f):
        continue
    for l in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'(\d+):\s*(.*)', l)
        if not m:
            continue
        for fn, n in re.findall(r'(\w+)=(\d+)', m.group(2)):
            if fn in quiero:
                c = cuenta[fn].setdefault(g, [0, int(m.group(1))])
                c[0] += int(n)
for x in filas:
    if x['tanda'] == 'T9' and x['funcion'] in quiero:
        c = cuenta.get(x['funcion'])
        if not c:
            print('sin llamadas', x['funcion']); continue
        orden = sorted(c.items(), key=lambda kv: -kv[1][0])
        tot = sum(v[0] for v in c.values())
        g0, (n0, p0) = orden[0]
        x['ejecucion'] = (f'{g0}: {n0} llamadas, primera en el paso {p0} ({tot} en {len(c)} corridas de vectores_t9); '
                          + '; '.join(f'{g}: {v[0]}' for g, v in orden[1:8]))
        print(x['funcion'], '|', x['ejecucion'][:100])
out = io.StringIO()
csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in raw else '\n').writeheader()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in raw else '\n'); w.writerows(filas)
if '--escribe' in sys.argv:
    open(RV, 'w', encoding='utf-8', newline='').write(out.getvalue())
