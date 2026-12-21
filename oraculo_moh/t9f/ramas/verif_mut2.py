"""Comprueba que cada OLD de mut2.MUT aparece exactamente una vez en su archivo en HEAD del port. Solo lectura."""
import os, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mut2 import MUT
REPO = r"C:\Proyectos\Open Patterson\openpatterson_rust"
cache = {}
def head(p):
    if p not in cache:
        cache[p] = subprocess.run(["git", "-C", REPO, "show", f"HEAD:{p}"], capture_output=True, check=True).stdout.decode("utf-8")
    return cache[p]
mal = 0
ids = collections.Counter(m[0] for m in MUT)
for (i, d, p, old, new, t) in MUT:
    n = head(p).count(old)
    ok = n == 1 and old != new and ids[i] == 1 and all(x in ("t9_level2p","t9_jugador","t9_recogibles","t9_partida","sim") for x in t)
    if not ok:
        mal += 1
    print(f"{'OK ' if ok else 'MAL'} {i:6s} {n} {p}")
print(f"{len(MUT)} mutaciones, {mal} mal")
