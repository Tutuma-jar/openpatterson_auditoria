# Cuenta, en los vectores de Enemy_OnDamage y Dog_OnDamage, las llamadas con pieza del causante (part >= 0)
# según su clase (IS_HIT_PART: 5, 6, 9) y su daño.
import glob, os, re, sys
from collections import Counter
base = sys.argv[1]
c = Counter(); ej = []
for nombre in ("Enemy_OnDamage", "Dog_OnDamage"):
    for f in sorted(glob.glob(os.path.join(base, "*", nombre + ".txt"))):
        corrida = os.path.basename(os.path.dirname(f))
        llam = None
        def cerrar(ll):
            if ll is None: return
            p = ll.get("part")
            if p is None: c[(nombre, "sin part")] += 1; return
            if p < 0: c[(nombre, "part<0")] += 1; return
            k = ll.get(f"other.parts[{p}].kind"); d = ll.get(f"other.parts[{p}].damage")
            golpe = k in (5, 6, 9)
            c[(nombre, "golpea" if golpe else "no golpea", "con daño" if d else "sin daño", "jugador" if ll.get("other.type") == 1 else "otro")] += 1
            if not golpe and d: ej.append((nombre, corrida, ll["n"], ll["paso"], k, d))
        for line in open(f, encoding="utf-8", errors="replace"):
            m = re.match(r"llamada (\d+) paso=(\d+)", line)
            if m:
                cerrar(llam); llam = {"n": int(m[1]), "paso": int(m[2])}; continue
            if llam is None: continue
            m = re.match(r"\s+arg part:s32=(-?\d+)", line)
            if m: llam["part"] = int(m[1]); continue
            m = re.match(r"\s+\*(other\.(?:parts\[\d+\]\.(?:kind|damage)|type))=(-?\d+)$", line)
            if m and m[1] not in llam: llam[m[1]] = int(m[2])
        cerrar(llam)
for k, v in sorted(c.items()): print(v, k)
print("no golpea con daño:", ej[:20], len(ej))
