# resto.py (t9g): las mutaciones de mut.py sin resultado en ningún resumen (mut*, resumen.txt), repartidas en N listas
# lista_r<i>.txt. Uso: python resto.py N
import glob, os, sys
src = open('mut.py', encoding='utf-8').read().split("ids = sys.argv[1:]")[0]
os.environ['COMPROBAR'] = 'x'
g = {}; exec(compile(src, 'mut.py', 'exec'), g)
ids = [m[0] for m in g['MUT']]
hechas = set()
for f in glob.glob('mut*/resumen.txt'):
    for l in open(f, encoding='utf-8'):
        p = l.split()
        if len(p) > 1 and p[0] != 'fin':
            hechas.add(p[0])
resto = [i for i in ids if i not in hechas]
n = int(sys.argv[1])
for k in range(n):
    open(f'lista_r{k}.txt', 'w').write('\n'.join(resto[k::n]))
print(len(ids), 'mutaciones,', len(hechas), 'hechas,', len(resto), 'por hacer')
