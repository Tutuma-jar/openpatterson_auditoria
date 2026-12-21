# Recuento independiente (T5R): por grabación, primer paso con diferencia de soldado/perro/jugador en el .estado del
# worktree T5R; por función de T5, llamadas totales y antes de ese paso en las 28 corridas (t5/w_*/*.llamadas.txt).
import glob, os, re, csv, json, collections
R = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R/grabaciones/oraculo/'
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5/'
fns = [r['funcion'] for r in csv.DictReader(open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv', encoding='utf-8')) if r['tanda'] == 'T5']
prim = {}; prim_any = {}
for f in glob.glob(R + '*.estado'):
    g = os.path.basename(f)[:-7]
    if g.startswith('shell_'): continue
    p = None; pa = None
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'\s+(.*?): desde el paso (\d+)', line)
        if not m: continue
        campo, paso = m.group(1), int(m.group(2))
        if pa is None or paso < pa: pa = paso
        if 'floorY' in campo: continue
        if campo.startswith(('obj(1402)', 'obj(1405)', 'objetos de tipo 1402', 'objetos de tipo 1405', 'jugador')):
            if p is None or paso < p: p = paso
    prim[g] = p; prim_any[g] = pa
res = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, None]))
for f in sorted(glob.glob(B + 'w_*/*.llamadas.txt')):
    g = os.path.basename(f).replace('.llamadas.txt', '')
    lim = prim.get(g, 'SIN_ESTADO')
    for l in open(f, encoding='utf-8'):
        paso, resto = l.split(':', 1); paso = int(paso)
        for par in resto.split():
            fn, n = par.rsplit('=', 1)
            if fn not in fns: continue
            d = res[fn][g]; d[0] += int(n)
            if lim is None or (lim != 'SIN_ESTADO' and paso < lim): d[1] += int(n)
            if d[2] is None: d[2] = paso
print('corridas', len(glob.glob(B + 'w_*/*.llamadas.txt')))
print('primera (soldado/perro/jugador):', json.dumps(prim, sort_keys=True))
print('primera (cualquier campo):', json.dumps(prim_any, sort_keys=True))
for fn in fns:
    d = res.get(fn, {})
    tot = sum(v[0] for v in d.values()); antes = sum(v[1] for v in d.values())
    det = ' '.join(f'{g}:{v[0]}/{v[1]}@{v[2]}' for g, v in sorted(d.items()) if v[0])
    print(f'{fn}: total {tot}, antes {antes} | {det}')
