# Los fundidos de pantalla (los objetos con onDraw o onUpdate de ScreenFade, type 50) al final de cada paso de la
# traza del nativo (w_<grab>/<grab>.traza.txt, que solo trae lo que cambia).
# Salida: vectores_t7/<grab>/fundidos.txt, una línea por fundido vivo y paso de la traza:
#   paso handle dibuja r0      (dibuja: 1 si tiene onDraw; r0: el rojo de la primitiva, el que se ve en LEVEL)
# y «paso handle borrado» en el paso en que desaparece.
import os, re
T7 = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(T7), 'vectores_t7')
campo = re.compile(r'^obj\[([0-9A-F]+)\]\.(.+?)=(.*)$')
borra = re.compile(r'^- obj\[([0-9A-F]+)\]$')
for d in sorted(os.listdir(T7)):
    if not d.startswith('w_'):
        continue
    g = d[2:]
    tr = os.path.join(T7, d, g + '.traza.txt')
    if not os.path.exists(tr) or not os.path.isdir(os.path.join(SAL, g)):
        continue
    todos, out, paso, borrados = {}, [], None, []

    def es_fundido(o):
        return o.get('type') == '50'

    def volcar():
        for h in borrados:
            out.append('%d %s borrado' % (paso, h))
        for h, o in sorted(todos.items()):
            if es_fundido(o):
                dib = 1 if o.get('onDraw', '0') not in ('0', '') else 0
                out.append('%d %s %d %s' % (paso, h, dib, o.get('ctl.prim[0].r0', '?')))

    for l in open(tr, encoding='utf-8', errors='replace'):
        l = l.rstrip('\n')
        if l.startswith('@ '):
            if paso is not None:
                volcar()
            paso = int(l.split()[1])
            borrados = []
            continue
        m = borra.match(l)
        if m and m.group(1) in todos:
            if es_fundido(todos[m.group(1)]):
                borrados.append(m.group(1))
            del todos[m.group(1)]
            continue
        m = campo.match(l)
        if m:
            todos.setdefault(m.group(1), {})[m.group(2)] = m.group(3)
    if paso is not None:
        volcar()
    open(os.path.join(SAL, g, 'fundidos.txt'), 'w').write('\n'.join(out) + '\n')
    print(g, sum(1 for x in out if 'borrado' in x))
