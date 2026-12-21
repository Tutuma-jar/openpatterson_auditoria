# sin_ejecutar.py (copiado de t9r3, 4.ª T9R): las filas T9 «sin ejecutar» frente a las coberturas (y los .llamadas.txt) de todas las corridas de
# vectores_t9.
import csv, glob, os, re, sys
csvp, vec = sys.argv[1], sys.argv[2]
r = list(csv.DictReader(open(csvp, encoding='utf-8')))
filas = [x for x in r if x['tanda'] == 'T9' and x['excepcion'].startswith('sin ejecutar')]
cob = {}
for f in glob.glob(os.path.join(vec, '*', '*.cobertura.txt')):
    g = os.path.basename(os.path.dirname(f))
    for l in open(f, encoding='utf-8'):
        if l.startswith('#'):
            continue
        p = l.rstrip('\n').split('\t')
        if len(p) >= 3 and p[1].isdigit() and int(p[1]) > 0:
            cob.setdefault(p[0], []).append((g, int(p[1]), int(p[2])))
print(len(filas), 'filas T9 sin ejecutar;', len(glob.glob(os.path.join(vec, '*', '*.cobertura.txt'))), 'coberturas')
for x in filas:
    n = x['funcion']
    hits = cob.get(n, []) + cob.get('asm_' + n, [])
    print(('EJECUTADA ' if hits else 'no        ') + n, hits[:6])
