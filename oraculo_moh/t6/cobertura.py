# Cobertura de las 172 funciones de T6 en las 28 grabaciones del oráculo.
import glob, json, os
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/'
lista = [l.strip() for l in open(B + 'lista.txt') if l.strip()]
niv = {}
for f in glob.glob(B + 'w_*/*.cobertura.txt'):
    g = os.path.basename(f).replace('.cobertura.txt', '')
    for l in open(f, encoding='utf-8'):
        if l.startswith('#'):
            continue
        p = l.rstrip('\n').split('\t')
        if p[0] in lista:
            niv.setdefault(p[0], {})[g] = (int(p[1]), int(p[2]))
json.dump(niv, open(B + 'cobertura_t6.json', 'w'), indent=0)
for fn in lista:
    d = niv.get(fn, {})
    n = {k: v for k, v in d.items() if v[0] > 0}
    print(fn, sum(v[0] for v in n.values()), len(n), ' '.join(f'{k.replace("nivel_","")}:{v[0]}@{v[1]}' for k, v in sorted(n.items())))
