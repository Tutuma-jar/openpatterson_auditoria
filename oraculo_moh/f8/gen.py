import sys
# Entradas de shell_modelos y shell_vuelta_titulo1 (F8): los actores del título (mtitle2 desde el arranque, mtitle1
# al volver de un nivel con g_TitleCount par). El cursor recorre las opciones (con las dos primeras, la otra luz),
# entra y sale de opciones (ActorTrack_NextKey al salir del título) y espera al vídeo de demostración.
# Uso: gen.py modelos|titulo1 "<cabecera>"
L, R, U, D, X, T, S = 0x8000, 0x2000, 0x1000, 0x4000, 0x0040, 0x0010, 0x0800
out = []
def idle(n): out.append(f"{n}*0000")
def press(b, n=4, gap=10): out.append(f"{n}*{b:04X}"); idle(gap)

modo, cabecera = sys.argv[1], sys.argv[2]
idle(400 if modo == "modelos" else 300)
# Sin pasar por dos jugadores (la 4, deshabilitada en el port: docs/divergencias.md): 2, 3, 2, 1, 6 (la 0 está
# deshabilitada), 5, 6 y 1.
for b in [R, R, L, L, L, L, R, R]:
    press(b, gap=30)
# A opciones (la 6) y vuelta, dos veces.
press(L, gap=40); press(X, gap=80); press(T, gap=120)
press(X, gap=80); press(T, gap=120)
# El vídeo de espera y otra vez el título.
idle(1300)
print(cabecera)
print("@fotogramas")
print("\n".join(out))
