import sys
# Entrada de shell_vuelta_galeria (F5): la galería y sus diapositivas desde el título, tras abandonar un nivel
# con las series 2, 4, 6 (tercer nivel de la misión 7 abierto) y las dos medallas abiertas (.vuelta).
L, R, U, D, X, T = 0x8000, 0x2000, 0x1000, 0x4000, 0x0040, 0x0010
out = []
def idle(n): out.append(f"{n}*0000")
def press(b, gap=40): out.append(f"4*{b:04X}"); idle(gap)

idle(300)
# Título: izquierda dos veces (0 -> 6 -> 5, sin pasar por la 4, que el port no tiene) y aceptar.
press(L); press(L); press(X, 60)
# Serie 2 (la primera abierta); las diapositivas siguen en la serie 1 (OnEnter no toca g_SlideSet).
press(X); press(D); press(X, 60)           # a las diapositivas
press(X, 50); press(X, 50); press(T, 60)   # dos más y vuelta a la galería
# Serie 4 y su vídeo (m_movie_g5).
press(U); press(X); press(X, 80)
# Serie 6 (por el nivel 3 de la misión 7) y sus diez diapositivas hasta volver.
press(U); press(X); press(D); press(X, 60)
for _ in range(10): press(X, 50)
idle(20)
# Serie 8: las diapositivas no valen; vuelta al vídeo (arriba) y el de la medalla.
press(U); press(X); press(D); press(X); press(U); press(X, 80)
# Serie 9 y su vídeo.
press(U); press(X); press(X, 80)
# Vueltas: 9 -> 2 (arriba) y 2 -> 9 (abajo); izquierda y derecha en la fila de series.
press(U); press(D); press(L); press(R)
# Dentro y fuera con triángulo, y al título.
press(X); press(T); press(T, 80)
# Otra vez a la galería: conserva la serie (9); triángulo al título.
press(L); press(L); press(X, 60); press(T, 100)
print("# " + sys.argv[1])
print("# (nativo_shell, por fotogramas, VSync/2). Volcado: shell_vuelta_galeria.nativo (oraculo filtrar-shell); se compara con la shell del port en replay oraculo.")
print("# Arranca como al volver de un nivel: nativo_shell --vuelta shell_vuelta_galeria.vuelta. La hace gen.py de oraculo_moh\\f5.")
print("@fotogramas")
print("\n".join(out))
