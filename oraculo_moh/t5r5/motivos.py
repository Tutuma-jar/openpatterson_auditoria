# Cuenta, en todas las corridas de vectores_t5, los motivos de las mutaciones que pasan (5.ª revisión de T5).
import glob, os, re, math

V = "C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5"
HIT = {5, 6, 9}


def llamadas(path):
    cur = None
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("llamada "):
                if cur:
                    yield cur
                m = re.match(r"llamada (\d+) paso=(\d+)", line)
                cur = {"n": int(m.group(1)), "paso": int(m.group(2)), "a": {}, "d": {}}
                continue
            if cur is None:
                continue
            s = line.strip()
            if s.startswith("arg "):
                k, _, v = s[4:].partition("=")
                cur["a"][k.split(":")[0]] = v
            elif s.startswith("*"):
                k, _, v = s[1:].partition("=")
                cur["a"].setdefault(k, v)
            elif s.startswith("mem ") and ": " in s and " -> " in s:
                k = s[4:].split(" ")[0].rstrip(":")
                cur["d"][k] = s.rsplit(" -> ", 1)[1]
            elif s.startswith("despues *"):
                k, _, v = s[9:].partition("=")
                cur["d"][k] = v
    if cur:
        yield cur


def num(v):
    try:
        return int(v)
    except Exception:
        return None


out = []
# 1) Daño: explosiones y piezas del arma del jugador
expl = []
piezas = []
for fn in ("Enemy_OnDamage", "Dog_OnDamage"):
    for p in sorted(glob.glob(f"{V}/*/{fn}.txt")):
        corrida = os.path.basename(os.path.dirname(p))
        for c in llamadas(p):
            a = c["a"]
            t = num(a.get("other.type"))
            hit = num(a.get("hit"))
            part = num(a.get("part"))
            salud = num(a.get("obj.health"))
            if t == 0x31:
                kind = num(a.get(f"obj.parts[{hit}].kind"))
                expl.append((fn, corrida, c["n"], c["paso"], salud, hit, kind, num(a.get(f"other.parts[{part}].kind")), num(a.get(f"other.parts[{part}].damage"))))
            if t == 1:
                n = num(a.get("other.numParts")) or 0
                ks = [num(a.get(f"other.parts[{i}].kind")) for i in range(n)]
                golpean = [i for i, k in enumerate(ks) if k in HIT]
                piezas.append((fn, corrida, c["n"], c["paso"], part, ks, golpean))

out.append(f"== Explosiones (other.type 0x31) en Enemy_OnDamage y Dog_OnDamage: {len(expl)}")
sin_salud = [e for e in expl if e[4] is not None and e[4] <= 0]
cabeza = [e for e in expl if not (e[4] is not None and e[4] <= 0) and e[5] == 0]
otras = [e for e in expl if e not in sin_salud and e not in cabeza]
out.append(f"   con la salud del soldado <= 0 antes: {len(sin_salud)}")
out.append(f"   con salud y en la pieza 0 (cabeza): {len(cabeza)}")
out.append(f"   con salud y fuera de la cabeza: {len(otras)}")
for e in expl:
    out.append(f"   {e}")
out.append("")
out.append(f"== Golpes del jugador (other.type 1): {len(piezas)}")
varias = [p for p in piezas if len(p[6]) > 1]
golpea_la_suya = [p for p in piezas if p[4] in p[6]]
out.append(f"   con la pieza del golpe de clase que golpea: {len(golpea_la_suya)}")
out.append(f"   con más de una pieza del arma que golpea: {len(varias)}")
for p in golpea_la_suya + varias:
    out.append(f"   {p}")
out.append("")

# 2) Alcance de la vista en Enemy_AlertStep: distancia de b a a frente a a.ai.sightRange
al = []
for p in sorted(glob.glob(f"{V}/*/Enemy_AlertStep.txt")):
    corrida = os.path.basename(os.path.dirname(p))
    for c in llamadas(p):
        a = c["a"]
        if "b.handle" not in a or "a.handle" not in a:
            continue
        pa = [num(a.get(f"a.pos.{k}")) for k in "xyz"]
        pb = [num(a.get(f"b.pos.{k}")) for k in "xyz"]
        rng = num(a.get("a.ai.sightRange"))
        if None in pa or None in pb:
            al.append((corrida, c["n"], c["paso"], "sin pos", rng))
            continue
        d = [(x - y) / 65536 for x, y in zip(pa, pb)]
        dxz = math.hypot(d[0], d[2])
        d3 = math.sqrt(sum(v * v for v in d))
        req_a = num(a.get("b.request"))
        hn = num(a.get("b.handle"))
        nombre = f"obj[{hn:08X}].request" if hn is not None else ""
        req_d = num(c["d"].get(nombre)) if nombre in c["d"] else None
        al.append((corrida, c["n"], c["paso"], round(dxz), round(d3), rng, req_a, req_d))
out.append(f"== Enemy_AlertStep con a y b: {len(al)}")
for x in al:
    out.append(f"   {x}")
open("C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r5/motivos.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[:12]))
