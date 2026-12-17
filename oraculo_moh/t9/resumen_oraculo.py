# Para cada grabación que CAMBIA en replay oraculo: el primer paso de diferencia de cada campo del jugador (y de los
# recuentos de objetos) antes y ahora. Uso: resumen_oraculo.py LOG
import re,sys,collections
g=None; d=collections.defaultdict(lambda: collections.defaultdict(dict))
for l in open(sys.argv[1],encoding='utf-8',errors='replace'):
    m=re.match(r'grabaciones/oraculo\\(\S+): CAMBIA',l)
    if m: g=m.group(1); continue
    if not l.startswith('  '): g=None if 'CAMBIA' not in l else g; continue
    m=re.match(r'\s+(antes|ahora):\s+(\S+(?: de tipo \S+)?): desde el paso (\d+)',l)
    if m and g:
        cuando,campo,paso=m.groups()
        if campo.startswith('jugador') or campo.startswith('objetos') or campo.startswith('enemigo'):
            d[g][campo][cuando]=int(paso)
for g,c in d.items():
    print('==',g)
    for campo,v in sorted(c.items(), key=lambda x: min(x[1].values())):
        a=v.get('antes','-'); h=v.get('ahora','-')
        if a!=h: print('  %-40s antes %-6s ahora %s' % (campo,a,h))
