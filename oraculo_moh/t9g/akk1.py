# akk1.py (t9g): las llamadas a Player_AddKills en todos los vectores de oraculo_moh (una vez cada archivo igual):
# cuántas con una baja positiva sobre kills 0 que la dejan en 0: la espera (killsBlockUntil), la rama de akk1. Los
# vectores no traen g_TickCount: la rama se ve por su efecto.
import os, re, hashlib
vistos = set(); n = esp = neg = pos0 = 0
for r, ds, fs in os.walk('.'):
    ds[:] = [d for d in ds if not d.startswith(('worktrees', 'target'))]
    if 'Player_AddKills.txt' not in fs: continue
    b = open(os.path.join(r, 'Player_AddKills.txt'), 'rb').read(); h = hashlib.md5(b).hexdigest()
    if h in vistos: continue
    vistos.add(h)
    for blq in b.decode('utf-8', 'replace').split('\nllamada ')[1:]:
        n += 1
        k = re.search(r'arg kills:\S*=(-?\d+)', blq); kl = re.search(r'^  \*obj\.ctl\.kills=(-?\d+)', blq, re.M)
        d = re.search(r'^  despues \*obj\.ctl\.kills=(-?\d+)', blq, re.M)
        m = re.search(r'mem \S*ctl\.kills: (-?\d+) -> (-?\d+)', blq)
        despues_ = int(d[1]) if d else (int(m[2]) if m else (int(kl[1]) if kl else None))
        if k and int(k[1]) < 0: neg += 1
        if k and kl and int(k[1]) > 0 and int(kl[1]) == 0:
            pos0 += 1
            if despues_ == 0: esp += 1
print(len(vistos), 'archivos;', n, 'llamadas;', neg, 'con una baja negativa;', pos0, 'positivas sobre 0;', esp, 'que no cuentan (la espera)')
