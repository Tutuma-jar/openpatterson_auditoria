# sin_ejecutar.py: las filas T9 con excepción «sin ejecutar» frente a las coberturas de todas las carpetas de
# vectores_t9 y de los pilotos (t9e/pila, t9e/expira/init_*): cuántas llamadas tiene cada una y dónde.
import csv, glob, os, collections
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria'
filas = [x for x in csv.DictReader(open(R + r'\auditoria_openpatterson\revision\funciones.csv', encoding='utf-8'))
         if x['tanda'] == 'T9' and 'sin ejecutar' in x['excepcion'].lower()]
cob = glob.glob(R + r'\oraculo_moh\vectores_t9\*\*.cobertura.txt') + \
      glob.glob(R + r'\oraculo_moh\t9e\pila\*\*.cobertura.txt') + glob.glob(R + r'\oraculo_moh\t9e\pila\*.cobertura.txt') + \
      glob.glob(R + r'\oraculo_moh\t9e\expira\init_*\*.cobertura.txt') + \
      glob.glob(R + r'\oraculo_moh\t9f\cob\*\*.cobertura.txt') + glob.glob(R + r'\oraculo_moh\t9f\ven\*\*.cobertura.txt')
veces = collections.defaultdict(list)
for c in cob:
    for l in open(c, encoding='utf-8', errors='replace'):
        if l.startswith('#'): continue
        p = l.rstrip('\n').split('\t')
        if len(p) >= 3 and p[1].isdigit() and int(p[1]) > 0:
            veces[p[0]].append((os.path.basename(c).replace('.cobertura.txt', ''), int(p[1]), p[2]))
print(len(filas), 'filas «sin ejecutar»,', len(cob), 'coberturas')
for x in filas:
    v = veces.get(x['funcion'], [])
    print(('LLAMADAS ' if v else 'sin      ') + x['funcion'], sum(n for _, n, _ in v), v[:4])
