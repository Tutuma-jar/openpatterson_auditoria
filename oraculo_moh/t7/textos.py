# Los textos en pantalla (g_Texts) al final de cada paso, de la traza del nativo (w_<grab>/<grab>.traza.txt, y
# va_cohete_7_1): vectores_t7/<grab>/textos.txt con «paso id:c id:c ...» (los g_TextCount primeros) cuando cambia.
import os, re
T7 = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(T7), 'vectores_t7')
cuenta = re.compile(r'^g\.g_TextCount=(-?\d+)')
campo = re.compile(r'^g\.g_Texts\[(\d+)\]\.(id|c)=(-?\d+)')
dirs = [d for d in sorted(os.listdir(T7)) if d.startswith('w_')] + ['va_cohete_7_1']
for d in dirs:
    g = d.split('_', 1)[1]
    tr = os.path.join(T7, d, g + '.traza.txt')
    if not os.path.exists(tr) or not os.path.isdir(os.path.join(SAL, g)):
        continue
    n = 0
    ids, cs = {}, {}
    paso = None
    out, ultimo = [], None
    def volcar():
        global ultimo
        if paso is None:
            return
        t = ' '.join('%d:%d' % (ids.get(i, 0), cs.get(i, 0)) for i in range(n))
        if t != ultimo:
            out.append('%d %s' % (paso, t))
            ultimo = t
    for l in open(tr, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            volcar()
            paso = int(l.split()[1])
            continue
        m = cuenta.match(l)
        if m:
            n = int(m.group(1))
            continue
        m = campo.match(l)
        if m:
            (ids if m.group(2) == 'id' else cs)[int(m.group(1))] = int(m.group(3))
    volcar()
    open(os.path.join(SAL, g, 'textos.txt'), 'w').write('\n'.join(out) + '\n')
    print(g, len(out))
