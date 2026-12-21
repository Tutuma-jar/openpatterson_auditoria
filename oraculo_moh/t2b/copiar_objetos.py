# Copia a vectores_t2/<nivel>/mira/objetos.txt, de la traza del nativo de cada corrida de t2b, el tipo y las
# banderas (flags, flags2) de cada objeto del escenario (tipos 0x1770-0x177F) cada vez que cambian: para
# t2_m02::objetos_que_ve_la_mira.
import glob, os, re
T2B = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2b'
DST = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2'
R = re.compile(r'^(obj\[[0-9A-F]+\])\.(type|flags|flags2)=(-?\d+)$')
tot = 0
for w in sorted(glob.glob(T2B + '/w_*')):
    n = os.path.basename(w)[2:]
    tr = glob.glob(w + '/*.traza.txt')
    if not tr: continue
    est, vistos, paso = {}, set(), 0
    for l in open(tr[0], encoding='utf-8'):
        if l.startswith('@ '):
            paso = int(l[2:]); continue
        m = R.match(l.strip())
        if not m: continue
        h, c, v = m.groups()
        est.setdefault(h, {})[c] = int(v)
        o = est[h]
        if all(k in o for k in ('type', 'flags', 'flags2')) and 0x1770 <= o['type'] <= 0x177F:
            vistos.add((o['type'], o['flags'], o['flags2'], h, paso) if False else (o['type'], o['flags'], o['flags2']))
            est[h]['_paso'] = paso
    os.makedirs(f'{DST}/{n}/mira', exist_ok=True)
    with open(f'{DST}/{n}/mira/objetos.txt', 'w', encoding='utf-8') as f:
        f.write('# tipo flags flags2 de los objetos del escenario de la traza del nativo (t2b/copiar_objetos.py)\n')
        for t in sorted(vistos):
            f.write('%d %d %d\n' % t)
    tot += len(vistos)
    print(n, len(vistos))
print('total', tot)
