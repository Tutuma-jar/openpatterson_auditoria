# sin_ejecutar.py (T9R 6.ª): las filas T9 «sin ejecutar» frente a TODAS las coberturas de oraculo_moh (sin worktrees
# ni targets): cuántas llamadas y dónde. Solo cuentan coberturas de LEVEL2P (dónde = src/level2p/...).
import csv, os, collections
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria'
B = R + r'\oraculo_moh'
filas = [x for x in csv.DictReader(open(R + r'\auditoria_openpatterson\revision\funciones.csv', encoding='utf-8'))
         if x['tanda'] == 'T9' and 'sin ejecutar' in x['excepcion'].lower()]
cob = []
for d, ds, fs in os.walk(B):
    ds[:] = [x for x in ds if not x.startswith('worktrees') and not x.startswith('target')]
    cob += [os.path.join(d, f) for f in fs if f.endswith('.cobertura.txt')]
veces = collections.defaultdict(list); exes = collections.Counter()
for c in cob:
    ls = [l.rstrip('\n').split('\t') for l in open(c, encoding='utf-8', errors='replace') if not l.startswith('#')]
    lv2 = any(len(p) >= 4 and 'src/level2p/' in p[3] for p in ls)
    exes['level2p' if lv2 else 'otro'] += 1
    if not lv2: continue
    for p in ls:
        if len(p) >= 3 and p[1].lstrip('-').isdigit() and int(p[1]) > 0:
            veces[p[0]].append((os.path.relpath(c, B), int(p[1]), p[2]))
print(len(filas), 'filas «sin ejecutar»,', len(cob), 'coberturas', dict(exes))
for x in filas:
    v = veces.get(x['funcion'], [])
    print(('LLAMADAS ' if v else 'sin      ') + x['funcion'], sum(n for _, n, _ in v), v[:3])
