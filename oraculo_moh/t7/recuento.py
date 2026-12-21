# Las llamadas de cada función de T7 en las corridas del nativo: las 29 de grabaciones/oraculo (w_<grab>) y la del
# cohete (va_cohete_7_1). recuento.json: función -> grabación -> [llamadas, primer paso]; ejecucion.json: el texto de
# la columna ejecucion del CSV.
import csv, glob, os, json
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
fs = list(dict.fromkeys(x['funcion'] for x in csv.DictReader(open(R, encoding='utf-8')) if x['tanda'] == 'T7'))
B = os.path.dirname(os.path.abspath(__file__))
res = {f: {} for f in fs}
dirs = sorted(glob.glob(os.path.join(B, 'w_*'))) + [os.path.join(B, 'va_cohete_7_1')]
for d in dirs:
    g = os.path.basename(d).split('_', 1)[1]
    p = os.path.join(d, g + '.llamadas.txt')
    for line in open(p, encoding='utf-8'):
        paso, _, resto = line.partition(': ')
        paso = int(paso)
        for t in resto.split():
            f, _, n = t.rpartition('=')
            if f in res:
                e = res[f].setdefault(g, [0, paso])
                e[0] += int(n)
json.dump(res, open(os.path.join(B, 'recuento.json'), 'w'), indent=0)
niveles = sum(1 for d in dirs if os.path.basename(d).startswith('w_nivel_'))
extra = len(dirs) - niveles
ej = {}
for f in fs:
    r = res[f]
    if not r:
        ej[f] = 'ninguna llamada en los %d niveles ni en las %d grabaciones de más (cohete_7_1 incluida)' % (niveles, extra)
        continue
    nv = {g: v for g, v in r.items() if g.startswith('nivel_')}
    ot = {g: v for g, v in r.items() if not g.startswith('nivel_')}
    partes = []
    if nv:
        g, v = max(nv.items(), key=lambda x: x[1][0])
        partes.append('%s: %d llamadas, primera en el paso %d (%d en %d niveles)' % (g, v[0], v[1], sum(x[0] for x in nv.values()), len(nv)))
    for g, v in sorted(ot.items()):
        if nv:
            partes.append('%s: %d' % (g, v[0]))
        else:
            partes.append('%s: %d llamadas, primera en el paso %d' % (g, v[0], v[1]))
    ej[f] = '; '.join(partes)
json.dump(ej, open(os.path.join(B, 'ejecucion.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for f in fs:
    print(f, '|', ej[f][:150])
