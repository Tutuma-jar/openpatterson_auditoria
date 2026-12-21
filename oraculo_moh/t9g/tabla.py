# tabla.py (t9g): la tabla de mutaciones de T9 desde los resumen.txt (mut, mutb, mutc y, si está, mutv: las vivas
# repetidas a la HEAD final, que mandan). Escribe tabla.md (| función | id | cambio | resultado | por qué |) y cuenta.
# RAZONES: el porqué de cada una que vive (razones.txt: «id<TAB>texto»).
import glob, os, re, collections
src = open('mut.py', encoding='utf-8').read().split("ids = sys.argv[1:]")[0]
os.environ['COMPROBAR'] = 'x'
g = {}; exec(compile(src, 'mut.py', 'exec'), g)
res = {}
for f in ['mut/resumen.txt', 'mutb/resumen.txt', 'mutc/resumen.txt', 'mutv1/resumen.txt', 'mutv2/resumen.txt',
          'mutv3/resumen.txt']:
    if not os.path.exists(f): continue
    for l in open(f, encoding='utf-8'):
        m = re.match(r'(\S+) (FALLA|PASA|NO COMPILA|NO APLICADA)', l)
        if m: res[m[1]] = (m[2], l.strip())
raz = {}
if os.path.exists('razones.txt'):
    for l in open('razones.txt', encoding='utf-8'):
        if '\t' in l:
            i, t = l.rstrip('\n').split('\t', 1); raz[i] = t
filas = []; cuenta = collections.Counter()
for m in g['MUT']:
    mid, que = m[0], m[1]
    est, linea = res.get(mid, ('SIN CORRER', ''))
    cuenta[est] += 1
    fun = que.split(':')[0]
    cambio = que.split(':', 1)[1].strip() if ':' in que else que
    solo_sim = est == 'FALLA' and not re.search(r't9_\w+ rc 101', linea)
    if solo_sim:
        x = re.search(r'sim rc 101 ([\w:,]+)', linea)
        r = raz.get(mid, '**SIN RAZÓN**')
        porque = r if r.startswith('la mata solo') else f'la mata solo `sim::{x[1] if x else "?"}`, sin datos del nativo: {r}'
        est = 'FALLA (solo sim)'
        cuenta['FALLA (solo sim)'] += 1; cuenta['FALLA'] -= 1
    elif est == 'FALLA':
        fl = re.findall(r'(\w+) rc 101 ([\w,]+)', linea)
        porque = 'falla ' + ', '.join(f'`{t}::{x}`' for t, xs in fl for x in xs.split(',') if x)
    else:
        porque = raz.get(mid, '**SIN RAZÓN**')
    filas.append((fun, mid, cambio.replace('|', '/'), est, porque.replace('|', '/')))
filas.sort()
with open('tabla.md', 'w', encoding='utf-8') as o:
    o.write('| función | id | cambio | resultado | por qué |\n|---|---|---|---|---|\n')
    for f in filas: o.write('| ' + ' | '.join(f) + ' |\n')
print(dict(cuenta))
print('vivas:', ' '.join(f[1] for f in filas if f[3] == 'PASA'))
print('sin razón:', ' '.join(f[1] for f in filas if f[3] != 'FALLA' and f[3] != 'SIN CORRER' and '**SIN RAZÓN**' in f[4]))
