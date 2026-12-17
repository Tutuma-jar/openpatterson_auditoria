# Entrada de nativo_level2p para que los dos jugadores se encuentren y se disparen: cada uno gira, anda y dispara a
# pulsos (X cada dos pasos), con patrones distintos. Uso: gen_lucha.py SALIDA PASOS SEMILLA
import sys, random
sal, pasos, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
r = random.Random(sem)
ARR, DER, IZQ, X, CIR, TRI, L1, R1 = 0x1000, 0x2000, 0x8000, 0x40, 0x20, 0x10, 0x4, 0x8
def plan():
    # tramos: (duración, botones base)
    t = []
    while sum(d for d, _ in t) < pasos + 50:
        k = r.random()
        if k < 0.35: t.append((r.randint(4, 14), DER if r.random() < .5 else IZQ))
        elif k < 0.75: t.append((r.randint(10, 40), ARR | (DER if r.random() < .2 else 0)))
        elif k < 0.85: t.append((r.randint(5, 20), L1 if r.random() < .5 else R1))
        elif k < 0.9: t.append((2, CIR))
        else: t.append((r.randint(5, 25), 0))
    out = []
    for d, b in t:
        out += [b] * d
    return out
a, b = plan(), plan()
with open(sal, 'w') as f:
    f.write('# lucha semilla %d\n' % sem)
    for i in range(pasos):
        fa = X if i % 2 == 0 else 0
        fb = X if i % 2 == 1 else 0
        f.write('%04X | %04X\n' % (a[i] | fa, b[i] | fb))
