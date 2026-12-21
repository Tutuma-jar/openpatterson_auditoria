# Llamadas de cada función de T9 en las corridas del nativo de LEVEL2P (y de LEVEL, por si acaso).
import csv, glob, os, json, sys
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
fs = list(dict.fromkeys(x['funcion'] for x in csv.DictReader(open(R, encoding='utf-8')) if x['tanda'] == 'T9'))
dirs = sys.argv[1:]
res = {f: {} for f in fs}
for d in dirs:
    for p in glob.glob(os.path.join(d, '*.llamadas.txt')):
        g = os.path.basename(p)[:-len('.llamadas.txt')]
        una = {}
        for line in open(p, encoding='utf-8'):
            paso, _, resto = line.partition(': ')
            paso = int(paso)
            for t in resto.split():
                f, _, n = t.rpartition('=')
                if f.startswith('asm_'):
                    f = f[4:]
                    if f.endswith('_caso'): f = f[:-5]
                if f in res:
                    e = una.setdefault(f, [0, paso])
                    e[0] += int(n)
        # La misma grabación en dos carpetas (con y sin vectores) cuenta una vez.
        for f, e in una.items():
            if e[0] > res[f].get(g, [0, 0])[0]:
                res[f][g] = e
json.dump(res, open('recuento.json', 'w'), indent=0)
for f in fs:
    r = res[f]
    print(f, ' '.join('%s=%d@%d' % (g, v[0], v[1]) for g, v in sorted(r.items())) or 'NINGUNA')
