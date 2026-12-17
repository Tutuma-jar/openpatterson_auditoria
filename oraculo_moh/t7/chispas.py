# Los grupos de chispas (SparksCtl, los objetos con ctl.sparks) al final de cada paso, de la traza del nativo
# (w_<grab>/<grab>.traza.txt, que solo trae lo que cambia).
# Salida: vectores_t7/<grab>/chispas.txt, una línea por grupo vivo y paso:
#   paso handle vida n | fx fy fz tx ty tz r0 g0 b0 r1 g1 b1 | ...   (las n chispas)
# y «paso handle borrado» en el paso en que desaparece.
import os, re
T7 = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(T7), 'vectores_t7')
campo = re.compile(r'^obj\[([0-9A-F]+)\]\.ctl\.(.+?)=(-?\d+)$')
borra = re.compile(r'^- obj\[([0-9A-F]+)\]$')
for d in sorted(os.listdir(T7)):
    if not d.startswith('w_'):
        continue
    g = d[2:]
    tr = os.path.join(T7, d, g + '.traza.txt')
    if not os.path.exists(tr) or not os.path.isdir(os.path.join(SAL, g)):
        continue
    ctl = {}
    todos = {}
    out = []
    paso = None
    borrados = []

    def volcar():
        for h in borrados:
            out.append('%d %s borrado' % (paso, h))
        for h, c in sorted(ctl.items()):
            n = c.get('count', 0)
            s = []
            for i in range(n):
                k = lambda f: str(c.get('sparks[%d].%s' % (i, f), 0))
                s.append(' '.join(k(f) for f in ['from.x', 'from.y', 'from.z', 'to.x', 'to.y', 'to.z',
                                                  'col0[0]', 'col0[1]', 'col0[2]', 'col1[0]', 'col1[1]', 'col1[2]']))
            out.append('%d %s %d %d | %s' % (paso, h, c.get('life', 0), n, ' | '.join(s)))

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
            if m.group(1) in ctl:
                borrados.append(m.group(1))
                del ctl[m.group(1)]
            del todos[m.group(1)]
            continue
        m = campo.match(l)
        if m:
            h, f, v = m.groups()
            todos.setdefault(h, {})[f] = int(v)
            if f.startswith('sparks['):
                ctl[h] = todos[h]
    if paso is not None:
        volcar()
    open(os.path.join(SAL, g, 'chispas.txt'), 'w').write('\n'.join(out) + '\n')
    print(g, sum(1 for x in out if 'borrado' in x))
