# De la traza de cada corrida de t6: la dirección de la definición de cada entidad (ent[i].def) del primer bloque
# en que aparecen, a vectores_t6/<g>/entidades.txt ("i dirección"). Sirve para pasar los punteros a Entity y
# EntityDef de los vectores a índices de entidad.
import glob, os, re
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
for d in sorted(glob.glob(B + 't6/w_*')):
    g = os.path.basename(d)[2:]
    t = glob.glob(d + '/*.traza.txt')[0]
    defs = {}
    for l in open(t, encoding='utf-8'):
        m = re.match(r'ent\[(\d+)\]\.def=ram:([0-9A-F]+)', l)
        if m and int(m.group(1)) not in defs:
            defs[int(m.group(1))] = m.group(2)
    n = g[len('nivel_'):] if g.startswith('nivel_') else g
    with open(B + 'vectores_t6/' + n + '/entidades.txt', 'w') as f:
        for i in sorted(defs):
            f.write(f'{i} {defs[i]}\n')
    print(n, len(defs))
