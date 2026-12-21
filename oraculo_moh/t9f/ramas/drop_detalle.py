"""Player_DropPowerup: que palabras del recogible nuevo compara player_drop_powerup en cada rama. Solo lectura."""
import os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ramas_lib import carpetas, llamadas, cheats, num
c = collections.Counter(); ej = collections.defaultdict(list)
def k(x, g, l):
    c[x] += 1
    if len(ej[x]) < 4: ej[x].append(f"{g}:{l.paso}")
for g, r in carpetas():
    ch = (cheats(g, r) or 0) & 1
    for l in llamadas(r, "Player_DropPowerup"):
        o = l.m("g.g_pDropOwner")
        rama_d = "B4 primero" if (o and o[0] in ("0",)) else ("B3 alterna" if o else "dueno?")
        nuevo = next((x[2] for x in l.mem if x[0].startswith("g.g_ObjectTable[") and x[2].startswith("obj[")), None)
        ctl = l.m(f"{nuevo}.ctl") if nuevo else None
        vis = ctl is not None and ctl[1].startswith("ram:")
        k(f"truco={ch} visible={vis}", g, l)
        k(f"{rama_d} visible={vis}", g, l)
        semilla = l.m("g_CrtSavedRa+0x4")
        k(f"truco={ch} semilla_cambia={semilla is not None}", g, l)
        if vis:
            d = int(ctl[1][4:], 16)
            w = lambda off: l.m(f"ram:{d+off:08X}")
            k(f"truco={ch} index_escrito={w(4) is not None} model_escrito={w(8) is not None} hPlayer_escrito={w(0x20) is not None} timer_escrito={w(0xC) is not None}", g, l)
            k(f"{rama_d} hPlayer_escrito={w(0x20) is not None}", g, l)
            # DropCtl: ammo/slots (offsets desconocidos aqui: cuantas palabras mas escribe)
            extra = [x for x in l.mem if x[0].startswith("ram:") and d <= int(x[0][4:], 16) < d + 0x80]
            k(f"truco={ch} palabras del ctl escritas={len(extra)}", g, l)
for x in sorted(c): print(x, c[x], ej[x])
