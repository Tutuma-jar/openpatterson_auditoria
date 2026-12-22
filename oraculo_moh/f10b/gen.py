import sys
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
# Entradas de shell_dos_partida, shell_dos_titulo, shell_dos_guerra y shell_vuelta_dos (F10b): las pantallas de dos jugadores.
# Uso: gen.py partida|titulo|guerra|vuelta
L, R, U, D, X, T, S = 0x8000, 0x2000, 0x1000, 0x4000, 0x0040, 0x0010, 0x0800
C = 0x80
out = []
dos = True      # el mando 2, enchufado
ejes = None     # el mando 1, analógico con estos ejes (RX, RY, LX, LY)
ejes2 = None

def pad(b, e): return f"{b:04X}" + ("" if e is None else " " + " ".join(f"{v:02X}" for v in e))
def linea(b1=0, b2=0, e1=None, e2=None):
    t = pad(b1, e1 or ejes)
    return t + " | " + (pad(b2, e2 or ejes2) if dos else "-")
def idle(n): out.append(f"{n}*{linea()}")
def p1(b, gap=20, n=4): out.append(f"{n}*{linea(b1=b)}"); idle(gap)
def p2(b, gap=20, n=4): out.append(f"{n}*{linea(b2=b)}"); idle(gap)
def los_dos(b1, b2, gap=20, n=4): out.append(f"{n}*{linea(b1=b1, b2=b2)}"); idle(gap)
def stick1(lx, gap=20, n=4): out.append(f"{n}*{linea(e1=[C, C, lx, C])}"); idle(gap)
def stick2(lx, gap=20, n=4): out.append(f"{n}*{linea(e2=[C, C, lx, C])}"); idle(gap)

modo = sys.argv[1]
if modo == "partida":
    cab = "Título, m_play sin el mando 2 (negativa y aviso), con él, personajes, opciones y empezar"
    dos = False
    idle(440)
    # Del 1 al 4 del título y X: m_play.
    p1(R); p1(R); p1(R); p1(X, 70)
    # Sin el mando 2: el aviso y la negativa, con X y con START.
    p1(X); p1(S)
    # A la izquierda (personajes) sí se entra; el jugador 2 no puede fijar el suyo. Triángulo vuelve.
    p1(L); p1(X, 60); p1(R); p1(T, 60)
    # Se enchufa: el aviso se quita. Otra vez a personajes (el cursor sigue allí), ahora con la X del 2.
    dos = True
    idle(30); p2(X, 60)
    # Cada uno el suyo: el 1 a la derecha dos veces y una a la izquierda; el 2, a la izquierda dos (da la vuelta entre
    # los abiertos) y tres a la derecha.
    p1(R); p1(R); p2(L); p2(L); p2(R); p1(L); p2(R); p2(R)
    # Los dos a la vez: el 1 a la 3 y el 2 a la 2.
    los_dos(R, R)
    # El 1 fija la 3: ya no se mueve, y START no hace nada. Lo suelta con el triángulo.
    p1(X); p1(R); p1(L); p1(S); p1(T)
    # El 2 va a la 3 y la fija; no se mueve; el 1 no puede con la misma ni salir con el triángulo.
    p2(R); p2(X); p2(L); p1(X); p1(T); p2(X)
    # El 2 la suelta; la fija el 1; ahora es el 2 el que no puede, y a la izquierda fija la 2: fijados los dos, se sale.
    p2(T); p1(X); p2(X); p2(T); p2(L); p2(X, 60)
    # Opciones de partida: desde los personajes, dos a la izquierda.
    p2(L); p1(L); p1(S, 60)
    # El tipo de partida: de tiempo a victorias y la vuelta entera; el mando 2 no manda.
    for _ in range(9): p1(X, 8)
    for b in (X, L, R, S): p2(b)
    p1(S)
    # Las armas y el escenario, con la vuelta de los abiertos; el cursor da la vuelta.
    p1(R); p1(X); p1(X); p1(R); p1(X); p1(X); p1(X); p1(R); p1(L); p1(L); p1(X)
    # El triángulo del 2 vuelve; otra vez dentro, todo sigue.
    p2(T, 60); p1(X, 60); p1(T, 60)
    # A empezar, con el mando 2.
    p2(L); p2(S, 60)
    idle(20)
elif modo == "titulo":
    cab = "El mando 2 en el título, la sala de guerra y las misiones; los dos con sticks"
    ejes = [C] * 4
    ejes2 = [C] * 4
    idle(440)
    # Con el cursor en la 1 el mando 2 no acepta (X y START); se mueve con su stick y su cruceta.
    p2(X); p2(S); stick2(0xFF); stick2(0x00); p2(R)
    # En la 2 sí: START del 2.
    p2(S, 70)
    # Es la sala de guerra: de vuelta con triángulo (el cursor, otra vez en la 1).
    p2(T, 90)
    # Hasta m_play con el stick de los dos y la X del 2; allí, los sticks también.
    stick1(0xFF); stick2(0xFF); stick1(0xFF); p2(X, 70)
    stick1(0xFF); stick2(0xFF); stick2(0x00); stick1(0x00); stick1(0x00)
    # Personajes con los sticks y salir sin fijar con el triángulo del 1.
    p1(X, 60); stick1(0xFF); stick2(0x00); stick2(0x00); p1(T, 60)
    # Opciones con el stick del 1; el del 2, negativa.
    p1(L); p2(L); p2(X, 60); stick1(0xFF); stick2(0xFF); stick1(0x00); stick1(0x00); p1(X); p1(T, 60)
    # El triángulo de m_play lleva al título; allí, de la 1 a la 5.
    p2(T, 90); stick1(0xFF); stick1(0xFF); stick1(0xFF); stick1(0xFF)
    idle(60)
elif modo == "guerra":
    cab = "El mando 2 en la sala de guerra (la partida nueva es del 1) y en las misiones (lanzar es del 1)"
    ejes = [C] * 4
    ejes2 = [C] * 4
    idle(440)
    # La sala de guerra es la 2 del título.
    p1(R); p2(X, 70)
    # La partida nueva es la fila 4, a la izquierda de la 0: con el 2, la negativa, con X y con START.
    stick2(0x00); p2(X); p2(S)
    # Las misiones (la fila 0) se abren con el 2 y él elige misión, pero el nivel no lo lanza; el 1, sí.
    p2(R); p2(X, 70); p2(X); p2(X); p2(S); p2(T); stick2(0xFF); p2(S); p2(T); stick1(0x00); p1(X)
    p1(X, 90)
    idle(60)
else:
    cab = "La vuelta de una partida a dos: m_play con todo como estaba, personajes, opciones y otra"
    dos = False
    idle(60)
    # Sin el mando 2, el aviso; al enchufarlo, las opciones y los personajes de antes.
    p1(X); dos = True; idle(20)
    p1(R); p1(X, 60); p1(R); p1(R); p1(X); p1(T, 60)
    p1(R); p1(R); p1(X, 60); p1(X); p2(R); p2(X, 60)
    # Al título (el cursor, por la razón de antes de la partida) y de vuelta.
    p2(T, 100); p1(R); p1(R); p1(R); p2(X, 70)
    # El cursor sigue donde estaba (volver); a la 0 y a jugar.
    p1(L); p2(L); p1(S, 60)
    idle(20)
print(f"# F10b: {cab}.")
print("# (nativo_shell, por fotogramas, VSync/2). Volcado: oraculo filtrar-shell; se compara con la shell del port.")
print("@fotogramas")
print("\n".join(out))
