# Las mutaciones que pasan las pruebas, contra todas las grabaciones: si `replay oraculo` y `replay todas` no cambian
# con la mutación, el motivo vale en todas las grabaciones.
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import mut

L = "C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r5/replay"
os.makedirs(L, exist_ok=True)
QUE = sys.argv[1:]
r = open(os.path.join(L, "resumen.txt"), "a", encoding="utf-8")
DISC = mut.ENV["OPENPATTERSON_DISC"]
for nombre, f, viejo, nuevo, _ in mut.M:
    if not any(nombre.startswith(q) for q in QUE):
        continue
    s = mut.leer(f)
    open(os.path.join(mut.W, f), "w", encoding="utf-8", newline="").write(s.replace(viejo, nuevo))
    for modo, args in (("oraculo", ["oraculo", DISC]), ("todas", ["todas", DISC, "grabaciones"])):
        log = os.path.join(L, f"{nombre}__{modo}.log")
        with open(log, "w", encoding="utf-8") as lf:
            c = subprocess.run(["cargo", "run", "--release", "-p", "replay", "--"] + args,
                               cwd=mut.W, env=mut.ENV, stdout=lf, stderr=subprocess.STDOUT)
        r.write(f"{nombre} {modo} {c.returncode}\n"); r.flush()
    subprocess.run(["git", "checkout", "--", "."], cwd=mut.W)
st = subprocess.run(["git", "status", "--short"], cwd=mut.W, capture_output=True, text=True).stdout
r.write(f"status: {st!r}\nFIN\n")
