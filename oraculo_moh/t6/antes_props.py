# Como antes_de_diferir.py, pero para las funciones de los objetos del escenario: el límite de cada grabación es
# también el primer paso en que difiere algún objeto del escenario (obj(177x), objetos de tipo 177x, sin pareja del
# port de tipo 177x o sin pareja del nativo) o el jugador.
import glob, os, re
R = 'C:/Proyectos/OpenPatterson/openpatterson_rust/grabaciones/oraculo/'
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/'
FS = ['Prop_OnTouch','Prop_Create','FixedGun_Update','FixedGun_Create','AnimProp_Update','AnimProp_Create','SolidProp_Update','SolidProp_Create','BoxProp_Create','AnimSpinProp_Update','AnimSpinProp_Create','LoadScene']
lim = {}
for f in glob.glob(R + '*.estado'):
    g = os.path.basename(f)[:-7]
    p = None
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'\s+(.*?): desde el paso (\d+)', line)
        if not m: continue
        c, k = m.group(1), int(m.group(2))
        if 'floorY' in c or c.startswith('rand') or c.startswith('g.'): continue
        if c.startswith(('obj(1402)','obj(1405)','objetos de tipo 1402','objetos de tipo 1405','jugador','sin pareja nativo')) or re.search(r'177[0-9A]', c):
            p = k if p is None else min(p, k)
    lim[g] = p
tot = {f: [0, 0, set()] for f in FS}
for p in glob.glob(B + 'w_*/*.llamadas.txt'):
    g = os.path.basename(p).replace('.llamadas.txt', '')
    if g not in lim: continue
    L = lim[g] if lim[g] is not None else 10**9
    for line in open(p, encoding='utf-8'):
        k, _, rest = line.partition(':')
        k = int(k)
        for kv in rest.split():
            f, _, n = kv.rpartition('=')
            if f in tot:
                tot[f][0] += int(n)
                if k < L:
                    tot[f][1] += int(n); tot[f][2].add(g)
for f in FS:
    print(f'{f}: {tot[f][0]} llamadas, {tot[f][1]} antes de diferir ({len(tot[f][2])} grabaciones: {" ".join(sorted(tot[f][2]))})')
