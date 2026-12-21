# Cobertura de las 128 funciones de T4 en las 28 grabaciones del oráculo (22 niveles + 6 extra).
import glob, json, os
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4/'
lista = [l.strip() for l in open(B + 'lista.txt') if l.strip()]
niv = {}
for f in glob.glob(B + 'w_*/nivel_*.cobertura.txt') + glob.glob(B + 'extra/*/*.cobertura.txt'):
    g = os.path.basename(f).replace('.cobertura.txt', '')
    for l in open(f, encoding='utf-8'):
        if l.startswith('#'):
            continue
        p = l.rstrip('\n').split('\t')
        if p[0] in lista:
            niv.setdefault(p[0], {})[g] = (int(p[1]), int(p[2]))
json.dump(niv, open(B + 'cobertura_t4.json', 'w'), indent=0)
for fn in lista:
    d = niv.get(fn, {})
    n22 = {k: v for k, v in d.items() if k.startswith('nivel_') and v[0] > 0}
    ex = {k: v for k, v in d.items() if not k.startswith('nivel_') and v[0] > 0}
    print(fn, sum(v[0] for v in n22.values()), len(n22), ' '.join(f'{k}:{v[0]}' for k, v in ex.items()))
