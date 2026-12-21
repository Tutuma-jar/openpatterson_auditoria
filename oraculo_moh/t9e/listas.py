# listas.py TRAZA: las listas de potenciadores de los dos jugadores (numPowerups, kind y time de cada ranura) al final
# de cada paso, de la traza del nativo; imprime los pasos en que cambia el número de alguno, con las dos listas.
import sys
st = {}; paso = 0; p2 = None; ant = None
def lista(pre):
    n = st.get(pre + 'ctl.numPowerups', 0)
    return [(st.get(pre + f'ctl.powerups[{i}].kind'), st.get(pre + f'ctl.powerups[{i}].time')) for i in range(n)]
def fin():
    global ant
    a = lista('jugador.'); b = lista((p2 or '?') + '.')
    nn = (len(a), len(b))
    if ant is not None and nn != ant:
        print(paso, 'p0', a, 'p1', b)
    ant = nn
for l in open(sys.argv[1], encoding='utf-8', errors='replace'):
    if l.startswith('@ '):
        if paso: fin()
        paso = int(l[2:]); continue
    if l.startswith('g.g_pPlayerObj2='):
        p2 = l.strip().split('=')[1]
    k, _, v = l.strip().partition('=')
    if 'ctl.powerups[' in k or 'ctl.numPowerups' in k:
        try: st[k] = int(v)
        except ValueError: pass
fin()
