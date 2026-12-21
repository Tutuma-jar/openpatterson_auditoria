# tabla.py (t9f): la tabla de mutaciones de T9.md con los resultados de las tres pasadas:
# pasada1/resumen_f088c7e.txt (las que fallaron ahí siguen fallando: las pruebas solo se han endurecido),
# mut_ae603ac.txt (el resto, a ae603ac) y mutD/ (las que se repiten a abda022, 8ab5e77 y 08f82f8). Los porqués de las que
# viven, de la descripción («esperado vive (...)») o de razones.txt («id<TAB>porqué»).
import re, os, runpy
B = os.path.dirname(os.path.abspath(__file__))
desc = {}
src = open(os.path.join(B, 'mut.py'), encoding='utf-8').read()
for m in re.finditer(r"\('(\w+)', '((?:[^'\\]|\\.)*)'", src.split('MUT = [', 1)[1].split('\n]\n', 1)[0]):
    desc[m.group(1)] = m.group(2)
for f in ['mut1.py', 'mut2.py', 'mut3.py']:
    for m in runpy.run_path(os.path.join(B, 'ramas', f))['MUT']:
        desc[m[0]] = m[1]
res = {}
def leer(f, donde):
    for l in open(os.path.join(B, f), encoding='utf-8'):
        m = re.match(r'(\w+) (FALLA|PASA|NO COMPILA|NO APLICADA)[^:]*: ', l)
        if m:
            d = re.search(r'\[([^\[\]]* rc [^\[\]]*)\]\s*$', l)
            det = d.group(1) if d else ''
            pr = sorted({x for t in det.split(';') for x in t.split()[3:4] for x in x.split(',') if x})
            res[m.group(1)] = (m.group(2), donde, pr)
leer('pasada1/resumen_f088c7e.txt', 'f088c7e')
for k in [k for k, v in res.items() if v[0] != 'FALLA']:
    del res[k]
if os.path.exists(os.path.join(B, 'mut_ae603ac.txt')):
    leer('mut_ae603ac.txt', 'ae603ac')
else:  # mientras corre
    for x in 'ABC':
        if os.path.exists(os.path.join(B, f'mut{x}', 'resumen.txt')):
            leer(f'mut{x}/resumen.txt', 'ae603ac')
# Las que vuelven a correr tras endurecer las pruebas, en worktrees/T9F_mutD: cada archivo, al commit que lleva.
for f, c in [('resumen_abda022.txt', 'abda022'), ('resumen_8ab5e77.txt', '8ab5e77'), ('resumen.txt', '08f82f8')]:
    if os.path.exists(os.path.join(B, 'mutD', f)):
        leer('mutD/' + f, c)
razon = {}
if os.path.exists(os.path.join(B, 'razones.txt')):
    for l in open(os.path.join(B, 'razones.txt'), encoding='utf-8'):
        if '\t' in l:
            k, v = l.rstrip('\n').split('\t', 1)
            razon[k] = v
def limpiar(d):
    return re.sub(r';?\s*esperado vive.*$|\s*\[[^\]]*\]\s*$', '', d).replace('|', '\\|')
filas, faltan = [], []
for k, d in desc.items():
    if k not in res:
        faltan.append(k); continue
    e, donde, pr = res[k]
    fn = d.split(':', 1)[0] if ':' in d else ''
    if e == 'FALLA':
        por = 'falla ' + ', '.join(f'`{p}`' for p in pr[:3])
    else:
        m = re.search(r'esperado vive \(([^)]*)\)|sobrevive esperado: ([^\]]*)', d)
        por = razon.get(k) or (m and (m.group(1) or m.group(2))) or '¿?'
    filas.append((fn, k, limpiar(d.split(':', 1)[-1].strip()), f'{e} ({donde})', por.replace('|', '\\|')))
filas.sort()
print('| función | id | cambio | resultado | por qué |')
print('|---|---|---|---|---|')
for f in filas:
    print('| ' + ' | '.join(f) + ' |')
from collections import Counter
c = Counter(r[0] for r in res.values() if any(r is res[k] for k in desc if k in res))
print(f'\n{len(filas)} mutaciones: ' + ', '.join(f'{v} {k}' for k, v in sorted(c.items())))
if faltan:
    print('sin resultado:', ' '.join(faltan))
