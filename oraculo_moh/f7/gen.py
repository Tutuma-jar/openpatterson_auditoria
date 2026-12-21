import sys
# Entradas de shell_mando y shell_mando2 (F7): las pantallas del mando (m_ctrl, m_config, m_calib) desde el arranque.
# shell_mando: un solo mando, digital. shell_mando2: el 1 analógico (con ejes) y el 2 digital, conectado.
# Uso: gen.py mando|mando2 "<cabecera>"
L, R, U, D, X, T, S, SEL = 0x8000, 0x2000, 0x1000, 0x4000, 0x0040, 0x0010, 0x0800, 0x0100
C = 0x80
out = []
dos = False
# Estado de cada mando: botones y, el 1 si es analógico, sus ejes (RX, RY, LX, LY como en el búfer).
ejes1 = None

def linea(b1=0, b2=0, e1=None):
    e = ejes1 if e1 is None else e1
    t = f"{b1:04X}"
    if e is not None:
        t += " " + " ".join(f"{v:02X}" for v in e)
    if dos:
        t += f" | {b2:04X}"
    return t

def idle(n, e1=None): out.append(f"{n}*{linea(e1=e1)}")
def press(b, n=4, gap=10): out.append(f"{n}*{linea(b1=b)}"); idle(gap)
def press2(b, n=4, gap=10): out.append(f"{n}*{linea(b2=b)}"); idle(gap)
def stick(lx, ly, n=4, gap=10, rx=C, ry=C):
    # El stick izquierdo (y el derecho) un momento y vuelta al centro.
    out.append(f"{n}*{linea(e1=[rx, ry, lx, ly])}"); idle(gap)
def poner(lx, ly, rx=C, ry=C):
    global ejes1
    ejes1 = [rx, ry, lx, ly]

def a_mando():
    # Del arranque al título, opciones (izquierda y X) y la fila 2, el mando.
    idle(400); press(L, gap=40); press(X, gap=40); idle(100)
    press(R, gap=20); press(R, gap=20); press(X, gap=60)

modo, cabecera = sys.argv[1], sys.argv[2]
if modo == "mando":
    a_mando()
    # m_ctrl con el mando digital: calibrar y vibración ocultas. La X del jugador 1 pasa al esquema.
    press(X, gap=20)
    # El esquema: dos a la derecha y el triángulo lo deja como estaba.
    press(X, gap=60); press(R, gap=20); press(R, gap=20); press(T, gap=60)
    # Otra vez: uno a la izquierda (esquema 0) y START lo acepta.
    press(X, gap=60); press(L, gap=20); press(S, gap=60)
    # Las filas: invertir, ayuda, zoom (dos veces) y rápida, con X; bajar desde la 5 da la vuelta.
    press(R); press(X); press(R); press(X); press(R); press(X); press(X); press(R); press(X)
    press(R); press(R); press(L); press(L); press(L); press(L); press(L); press(L)
    # El triángulo vuelve a la fila del jugador; el jugador 2 sin su mando no entra.
    press(T, gap=20); press(R, gap=20); press(X, gap=20); press(U, gap=20); press(D, gap=20)
    # La X otra vez con el jugador 2 y de vuelta al 1; arriba y abajo no hacen nada.
    press(X, gap=20); press(L, gap=20); press(X, gap=20)
    # Salir a opciones y volver: el jugador y lo puesto siguen.
    press(T, gap=20); press(T, gap=60); press(X, gap=60)
    press(X, gap=20); press(R); press(X); press(T, gap=20)
    # Al título y a opciones otra vez (el cursor de opciones se queda en el mando).
    press(T, gap=60); press(T, gap=60); press(L, gap=40); press(X, gap=60); press(X, gap=60)
    idle(60)
else:
    dos = True
    poner(C, C)
    a_mando()
    # m_ctrl con el 1 analógico: se ve calibrar, no la vibración. El jugador 2 con el stick, y la X del 1 no le vale.
    stick(0xFF, C, gap=20); press(X, gap=20)
    # La X del 2 pasa a sus filas; las del 1 ya no las mueven.
    press2(X, gap=20); press(R, gap=20); press2(R); press2(X); press2(R); press2(X); press2(R); press2(R)
    press(X, gap=20); press2(L); press2(L)
    # Su esquema con el mando 2: a la derecha y X.
    press2(X, gap=60); press2(R, gap=20); press2(X, gap=60)
    # El triángulo del 2: a la fila del jugador; el jugador 1 con la izquierda común, su X.
    press2(T, gap=20); press2(L, gap=20); press(X, gap=20)
    # Con el stick del 1 hasta calibrar (fila 6) y la X: m_calib.
    stick(0xFF, C); stick(0xFF, C); stick(0xFF, C); stick(0xFF, C); stick(0xFF, C)
    press(X, gap=60)
    # Elegir stick: con el stick a la derecha y a la izquierda; X en el izquierdo.
    stick(0xFF, C); stick(0x00, C); press(X, gap=20)
    # Las posiciones: el centro, arriba a la izquierda, arriba a la derecha, abajo a la derecha y abajo a la izquierda.
    press(X, gap=20)
    poner(0x00, 0x00); idle(10); press(X, gap=20)
    poner(0xFF, 0x00); idle(10); press(X, gap=20)
    poner(0xFF, 0xFF); idle(10); press(X, gap=20)
    poner(0x00, 0xFF); idle(10); press(X, gap=90)
    poner(C, C); idle(20)
    # La vuelta deja el cursor en el derecho, pero la izquierda del stick que quedó por leer lo pasa al izquierdo.
    # Con el stick a la derecha, el derecho: una posición mala, su aviso, SELECT repite, el centro bien y el
    # triángulo vuelve a elegir con el cursor en el derecho.
    stick(0xFF, C, gap=20); press(X, gap=20)
    poner(C, C, rx=0x00, ry=C); idle(10); press(X, gap=90)
    press(SEL, gap=20); poner(C, C); idle(10); press(X, gap=20)
    poner(C, C, rx=0x00, ry=0x00); idle(10); press(X, gap=20); poner(C, C)
    press(T, gap=30)
    # El izquierdo otra vez: el centro mal, su aviso, bien y el triángulo.
    stick(0x00, C, gap=20); press(X, gap=20)
    press(X, gap=90); poner(C, 0x00); idle(10); press(X, gap=90); poner(C, C); idle(10); press(X, gap=20)
    press(T, gap=30)
    # A la izquierda con el stick y el triángulo sale.
    stick(0x00, C, gap=20); press(T, gap=60)
    # Otra vez a calibrar; el mando 1 se vuelve digital y la pantalla sale sola.
    press(X, gap=60); press(X, gap=20); press(X, gap=20)
    ejes1 = None
    idle(120)
    # m_ctrl con el 1 digital; la vibración y calibrar ocultas. Al título.
    press(T, gap=20); press(T, gap=60); press(T, gap=60)

print("# " + cabecera)
print("# (nativo_shell, por fotogramas, VSync/2). Volcado: oraculo filtrar-shell; se compara con la shell del port.")
print("@fotogramas")
for l in out:
    print(l)
