"""Busca en las trazas del nativo (delta por paso) las ramas que no tienen llamadas comparadas.

Solo lectura. Trazas: vectores_t9/<g>/<g>.traza.txt y t9e/pila/<run>/tramo.traza.
Eventos:
  H    Powerup_UpdateHidden llega a 0: onUpdate UpdateHidden -> Update.
  UB2b Powerup_Update llega a 0 con reaparicion: onUpdate Update -> UpdateHidden con timer 1 antes.
  UB2a Powerup_Update llega a 0 sin reaparicion: timer 1 y el objeto pasa a borrado (flags OBJ_DELETED).
  F2   cae (UpdateFalling) con vida que cuenta (timer != -1) [pasos].
  GA   Powerup_Grant con tiempo positivo (los dos vivos).
  GN   Powerup_Grant con tiempo negativo.
  GR   Powerup_Grant renueva uno que ya tiene (misma clase, salto de tiempo a +-duracion).
  G3   tres o mas potenciadores en un jugador.
  FF   los dos jugadores con FORCE (14) a la vez.
  P    Powerups_Pause con alguno que corre (tiempos positivos que pasan a su negativo).
Uso: python traza_eventos.py
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ramas_lib import RAIZ, carpetas  # noqa: E402

DUR = {1200, 1800, 600}
RX = re.compile(r"^(jugador\.ctl|obj\[[0-9A-F]+\]\.ctl)\.(numPowerups|powerups\[(\d)\]\.(kind|time))=(-?\d+)")


def trazas():
    out = []
    for g, ruta in carpetas():
        p = os.path.join(ruta, g + ".traza.txt")
        if os.path.exists(p):
            out.append((g, p))
    pila = os.path.join(RAIZ, "t9e", "pila")
    if os.path.isdir(pila):
        for n in sorted(os.listdir(pila)):
            p = os.path.join(pila, n, "tramo.traza")
            if os.path.exists(p):
                out.append((n, p))
    return out


def escanear(g, p, ev):
    obj = collections.defaultdict(dict)  # obj -> campo -> valor (pickups)
    jug = collections.defaultdict(lambda: {"n": 0, "k": {}, "t": {}})
    prev_obj = {}
    prev_jug = {}
    paso = 0

    def fin_paso():
        # comparar con el paso anterior
        for o, st in obj.items():
            pv = prev_obj.get(o, {})
            ou, nu = pv.get("onUpdate"), st.get("onUpdate")
            if ou and nu and ou != nu:
                if "UpdateHidden" in ou and nu.endswith("Powerup_Update"):
                    ev["H"].append(f"{g}:{paso}")
                if ou.endswith("Powerup_Update") and "UpdateHidden" in nu and pv.get("ctl.timer") == "1":
                    ev["UB2b"].append(f"{g}:{paso}")
            if nu and "UpdateFalling" in nu and st.get("ctl.timer") not in (None, "-1"):
                ev["F2"].append(f"{g}:{paso}")
            if pv.get("ctl.timer") == "1" and st.get("ctl.timer") == "0":
                ev["UB2a?"].append(f"{g}:{paso}")
        for j, st in jug.items():
            pv = prev_jug.get(j)
            if pv is None:
                continue
            n0, n1 = pv["n"], st["n"]
            if n1 >= 3:
                ev["G3"].append(f"{g}:{paso}")
            for i in range(n1):
                k1, t1 = st["k"].get(i), st["t"].get(i)
                k0, t0 = pv["k"].get(i), pv["t"].get(i)
                if t1 is None:
                    continue
                if i >= n0 or k1 != k0:
                    ev["GA" if t1 > 0 else "GN"].append(f"{g}:{paso} kind={k1} t={t1}")
                elif abs(t1) in DUR and t0 is not None and t1 != -t0 and t1 != t0 - 1 and t1 != t0:
                    ev["GR"].append(f"{g}:{paso} kind={k1} {t0}->{t1}")
                elif t0 is not None and t0 > 0 and t1 < 0 and -t1 in (t0, t0 - 1):
                    ev["P"].append(f"{g}:{paso} kind={k1} t={t0}")
        ks = [set(st["k"].get(i) for i in range(st["n"])) for st in jug.values()]
        if len(ks) >= 2 and all(14 in s for s in ks[:2]):
            ev["FF"].append(f"{g}:{paso}")

    with open(p, encoding="utf-8", errors="replace") as f:
        for linea in f:
            if linea.startswith("@ "):
                if paso:
                    fin_paso()
                    prev_obj.clear()
                    prev_obj.update({o: dict(st) for o, st in obj.items()})
                    prev_jug.clear()
                    prev_jug.update({j: {"n": st["n"], "k": dict(st["k"]), "t": dict(st["t"])}
                                     for j, st in jug.items()})
                paso = int(linea[2:])
                continue
            m = RX.match(linea)
            if m:
                who = m.group(1)
                st = jug[who]
                if m.group(2) == "numPowerups":
                    st["n"] = int(m.group(5))
                elif m.group(4) == "kind":
                    st["k"][int(m.group(3))] = int(m.group(5))
                else:
                    st["t"][int(m.group(3))] = int(m.group(5))
                continue
            if linea.startswith("obj["):
                a, _, v = linea.rstrip("\n").partition("=")
                o, _, campo = a.partition("].")
                if campo in ("onUpdate", "ctl.timer", "ctl.life", "ctl.respawn"):
                    obj[o][campo] = v
        fin_paso()


def main():
    ev = collections.defaultdict(list)
    for g, p in trazas():
        escanear(g, p, ev)
    for k in ("H", "UB2b", "UB2a?", "F2", "GA", "GN", "GR", "G3", "FF", "P"):
        v = ev.get(k, [])
        print(f"{k}: {len(v)}")
        for x in v[:15]:
            print("   ", x)


if __name__ == "__main__":
    main()
