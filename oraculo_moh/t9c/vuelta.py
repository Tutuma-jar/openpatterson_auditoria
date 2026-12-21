# vuelta.py: las corridas de E2 (T9R 2.ª): la entrada de mata2_12_5 hasta que muere el jugador 0 (paso 1546) y, desde
# ahí, él sin tocar nada hasta el paso 1619 (su cuerpo acaba en el 1617) y luego solo un botón: L2, R2 o L3. Cortadas
# poco después de cuando el nativo pide la vida nueva. Deja t9c/vuelta/vuelta_12_5<x>.entrada.txt.
import os
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
src = os.path.join(B, 'vectores_t9', 'mata2_12_5', 'mata2_12_5.entrada.txt')
pasos = []
for l in open(src):
    l = l.strip()
    if not l or l.startswith('#'):
        continue
    n, r = 1, l
    if '*' in l and '|' not in l.split('*')[0]:
        n, r = l.split('*', 1)
        n = int(n)
    pasos += [r.strip()] * n
NEUTRO = '0000 80 80 80 80'
VARIANTES = {'a': ('0001', 1620, 1640, 1700, 'L2'), 'b': ('0002', 1620, 1640, 1700, 'R2'),
             'c': ('0200', 1620, 1900, 1900, 'L3')}
for x, (boton, desde, hasta, fin, nombre) in VARIANTES.items():
    out = []
    for i in range(fin):
        paso = i + 1
        p0, p1 = [s.strip() for s in pasos[i].split('|')]
        if paso >= 1546:
            p0 = f'{boton} 80 80 80 80' if desde <= paso < hasta else NEUTRO
        out.append(f'{p0} | {p1}')
    d = os.path.join(B, 't9c', 'vuelta')
    with open(os.path.join(d, f'vuelta_12_5{x}.entrada.txt'), 'w', newline='\n') as f:
        f.write(f'# vuelta_12_5{x}: mata2_12_5 hasta el paso 1545; el jugador 0, muerto en el 1546, solo mantiene {nombre}'
                f' en los pasos {desde}-{hasta - 1}; {fin} pasos\n')
        f.write('\n'.join(out) + '\n')
    print(x, len(out))
