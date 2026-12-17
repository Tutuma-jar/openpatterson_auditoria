# El volumen de cada voz (g_Voices[i].volume) al final de cada paso, de la traza del nativo (w_<grab>/<grab>.traza.txt).
# Salida: vectores_t7/<grab>/voces.txt con «paso voz volumen» cuando cambia, y yaw.txt con «paso ctl.yaw» del
# jugador 0 (jugador.ctl.yaw) cuando cambia.
import os, re, sys
T7 = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(T7), 'vectores_t7')
pat = re.compile(r'^g\.g_Voices\[(\d+)\]\.volume=(-?\d+)')
yaw = re.compile(r'^jugador\.ctl\.yaw=(-?\d+)')
for d in sorted(os.listdir(T7)):
    if not d.startswith('w_'):
        continue
    g = d[2:]
    tr = os.path.join(T7, d, g + '.traza.txt')
    if not os.path.exists(tr):
        continue
    paso = 0
    vol = {}
    out = []
    yaws = []
    for l in open(tr, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            paso = int(l.split()[1])
            continue
        y = yaw.match(l)
        if y:
            yaws.append('%d %s' % (paso, y.group(1)))
            continue
        m = pat.match(l)
        if m:
            i, v = int(m.group(1)), int(m.group(2))
            if vol.get(i) != v:
                vol[i] = v
                out.append('%d %d %d' % (paso, i, v))
    if os.path.isdir(os.path.join(SAL, g)):
        open(os.path.join(SAL, g, 'voces.txt'), 'w').write('\n'.join(out) + '\n')
        open(os.path.join(SAL, g, 'yaw.txt'), 'w').write('\n'.join(yaws) + '\n')
    print(g, len(out), len(yaws))
