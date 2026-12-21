import sys
TECLAS = "QWERTZUIOASDFGHJKL_PYXCVBNM>"   # _ borrar (0x12), > enviar (0x1B)
N = len(TECLAS)
L, R, U, D, X, T, S = 0x8000, 0x2000, 0x1000, 0x4000, 0x0040, 0x0010, 0x0800
out = []
def idle(n): out.append(f"{n}*0000")
def press(b, n=4, gap=8): out.append(f"{n}*{b:04X}"); idle(gap)
cur = 0
def ir(k):
    global cur
    d = (k - cur) % N
    if d <= N - d:
        for _ in range(d): press(R)
    else:
        for _ in range(N - d): press(L)
    cur = k
def tecla(c): ir(TECLAS.index(c)); press(X)
def codigo(t, fin=True):
    for c in t: tecla(c)
    ir(27); press(X)
def a_enigma():
    global cur
    press(X); idle(60)
cabecera = sys.argv[1]
# Del arranque a opciones, como shell_opciones (título: izquierda y X).
idle(400); press(L, gap=40); press(X, gap=40); idle(100)
a_enigma()
# Arriba y abajo por el teclado (las vueltas del original): abajo x3, arriba x3, izquierda, arriba, abajo x2.
for b, k in [(D,9),(D,18),(D,0),(U,18),(U,9),(U,0),(L,27),(U,17),(D,26),(D,8)]:
    press(b); cur = k
# Once letras, dos borrados, y enviar: mala.
for c in "QWERTZUIOPA": tecla(c)
tecla("_"); tecla("_")
ir(27); press(X); idle(40)
# Borra lo que queda (9 letras).
for _ in range(9): tecla("_")
codigos = sys.argv[2:]
for i, c in enumerate(codigos):
    codigo(c)
    idle(90)
    if i + 1 < len(codigos):
        a_enigma()
# Los créditos del equipo: dos páginas y triángulo al título.
idle(30); press(X, gap=40); press(X, gap=40); press(T, gap=60); idle(100)
print("# " + cabecera)
print("# (nativo_shell, por fotogramas, VSync/2). Volcado: shell_enigma.nativo (oraculo filtrar-shell); se compara con la shell del port en replay oraculo.")
print("@fotogramas")
print("\n".join(out))
