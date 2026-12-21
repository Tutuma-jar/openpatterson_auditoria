import sys
# Entradas de shell_nombre y shell_vuelta_nombre (F6): la pantalla del nombre (m_pname) desde la sala de guerra
# (arranque) y desde el fin de misión (vuelta de 1_1 ganado sin nombre).
# Uso: gen.py nombre|vuelta "<cabecera>"
TECLAS = "QWERTZUIOASDFGHJKL_PYXCVBNM>"   # _ borrar (0x12), > aceptar (0x1B)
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
def teclear(t):
    for c in t: tecla(c)
def entrar():
    # La pantalla empieza con el cursor donde se dejó (el teclado es el mismo elemento); se lleva a la 0 al entrar.
    global cur
    idle(60)

modo, cabecera = sys.argv[1], sys.argv[2]
if modo == "nombre":
    # Del arranque a la sala de guerra (como shell_guerra) y a «guardar» (la cuarta).
    idle(400); press(R, gap=40); press(X, gap=40); idle(100)
    press(R, gap=20); press(R, gap=20); press(R, gap=20)
    press(X, gap=60)
    # Las flechas por el teclado (vueltas del original) y START, que no hace nada.
    for b, k in [(D,9),(D,18),(D,0),(U,18),(L,17),(U,8),(L,7),(R,8),(R,9),(U,0),(L,27),(U,17),(D,26),(D,8)]:
        press(b); cur = k
    press(S)
    # Aceptar sin letras: nada.
    ir(27); press(X, gap=30)
    # Once letras, dos borrados, una más; y el triángulo: a la sala de guerra sin nombre.
    teclear("PATTERSONJI"); tecla("_"); tecla("_"); tecla("N")
    press(T, gap=60)
    # Otra vez a guardar: la pantalla vacía, con el cursor donde quedó.
    press(X, gap=60)
    teclear("JIMMY"); ir(27); press(X, gap=60)
    # Guardar sin tarjeta: X no guarda; el triángulo vuelve a la sala de guerra.
    press(X, gap=40); press(T, gap=60)
    # Con nombre, guardar va directo; vuelta y al título.
    press(X, gap=60); press(T, gap=60); press(T, gap=100)
else:
    # Vuelta de 1_1 ganado (como shell_vuelta_guardar): evaluación, condecoración y fin de misión; «guardar».
    idle(200); press(X, gap=40); idle(100); press(X, gap=40); idle(300)
    press(X, gap=60)
    # Dos letras y el triángulo: al fin de misión (ya no se guarda desde él).
    teclear("AB"); press(T, gap=60)
    # Otra vez: nueve letras y aceptar, a guardar; el triángulo vuelve al fin de misión.
    press(X, gap=60)
    teclear("QWERTZUIO"); ir(27); press(X, gap=60)
    # (Sin pulsar X en guardar: sin tarjeta, el nativo no apunta el progreso y el port sí, como en
    # shell_vuelta_guardar; eso no es de la pantalla del nombre.)
    idle(44); press(T, gap=60)
    # Con nombre, guardar va directo; y vuelta.
    press(X, gap=60); press(T, gap=60)
    idle(100)
print("# " + cabecera)
print(f"# (nativo_shell, por fotogramas, VSync/2). Volcado: shell_{'vuelta_' if modo != 'nombre' else ''}nombre.nativo (oraculo filtrar-shell); se compara con la shell del port en replay oraculo.")
if modo != "nombre":
    print("# Arranca como al volver de un nivel: nativo_shell --vuelta shell_vuelta_nombre.vuelta. La hace gen.py de oraculo_moh\\f6.")
else:
    print("# La hace gen.py de oraculo_moh\\f6.")
print("@fotogramas")
print("\n".join(out))
total = sum(int(l.split('*')[0]) for l in out)
print(f"total {total}", file=sys.stderr)
