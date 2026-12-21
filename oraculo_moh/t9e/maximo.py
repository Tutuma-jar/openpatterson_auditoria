# maximo.py TRAZA...: el mayor numPowerups de cada jugador en cada traza del nativo.
import sys, re
for t in sys.argv[1:]:
    m = 0
    for l in open(t, encoding='utf-8', errors='replace'):
        if 'ctl.numPowerups=' in l:
            try: m = max(m, int(l.split('=')[1]))
            except ValueError: pass
    print(m, t)
