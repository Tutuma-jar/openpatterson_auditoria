# La tabla de mutaciones del informe T7 (mut/tabla.md), desde mutaciones.py y mut/resumen.txt.
import os, re
B = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(B, 'mutaciones.py'), encoding='utf-8').read().split('solo = set')[0]
g = {"__file__": os.path.join(B, "mutaciones.py")}
exec(src.replace("ENV = dict(os.environ,", "ENV = dict("), g)
res = {}
lineas = []
for nombre in ('resumen_2.txt', 'resumen.txt'):  # la segunda vuelta y, encima, lo que se volvió a correr en la tercera
    lineas += open(os.path.join(B, 'mut', nombre), encoding='utf-8').readlines()
for l in lineas:
    m = re.match(r'(\w+) .*? \((\w+)\) (detectada|NO DETECTADA|NO COMPILA):(.*)', l)
    if m:
        res[m.group(1)] = (m.group(2), m.group(3), sorted(set(re.findall(r"thread '(\w+)'", m.group(4)))))
def esc(x, n=90):
    x = ' '.join(x.split()).replace('|', '\\|')
    return x if len(x) <= n else x[:n].rstrip() + '…'
out = ['| mutación | función | sobre | cambio en el juego | resultado | prueba que falla |', '| --- | --- | --- | --- | --- | --- |']
for mid, fun, cambios, pruebas in g['M']:
    f, a, b = cambios[0]
    cambio = '%s: `%s` → `%s`' % (f.split('/')[-1], esc(a), esc(b)) + (' (y %d cambio más)' % (len(cambios) - 1) if len(cambios) > 1 else '')
    head, estado, fallan = res[mid]
    if mid == 'n04':
        estado, prueba = 'detectada por `replay todas`', '`t7_m06` no (equivalente en los datos del nativo); `replay todas`: piloto_9_1 distinta desde el paso 4194 (`mut\\n04_todas.log`)'
    elif mid == 'p04':
        estado, prueba = 'detectada por `replay todas`', '`t7_m06` no (la prueba da ella el paso en que se crea, del nativo); `replay todas`: 8 de 20 distintas (`mut\\p04_todas.log`)'
    else:
        prueba = ', '.join('`%s`' % t for t in fallan)
    out.append('| %s | `%s` | %s | %s | %s | %s |' % (mid, fun, head, cambio, estado, prueba))
open(os.path.join(B, 'mut', 'tabla.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 2)
