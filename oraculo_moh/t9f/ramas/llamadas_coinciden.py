"""Pasos de <g>.llamadas.txt en que una funcion coincide con otra (p. ej. Powerup_OnTouchDrop y Powerup_ShowRefused).

Solo lectura. Uso: python llamadas_coinciden.py FUNC OTRA [OTRA...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ramas_lib import carpetas, cheats

f, otras = sys.argv[1], sys.argv[2:]
for g, ruta in carpetas():
    p = os.path.join(ruta, g + ".llamadas.txt")
    if not os.path.exists(p):
        continue
    ch = cheats(g, ruta)
    with open(p, encoding="utf-8", errors="replace") as fh:
        for linea in fh:
            if f + "=" not in linea:
                continue
            paso, _, resto = linea.partition(":")
            d = dict(x.split("=", 1) for x in resto.split() if "=" in x)
            if f in d:
                hay = {o: d[o] for o in otras if o in d}
                print(f"{g}:{paso.strip()} cheats={ch} {f}={d[f]} {hay}")
