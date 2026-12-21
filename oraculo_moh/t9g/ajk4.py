# ajk4.py (t9g): las llamadas a Player_OnTouch entre jugadores con uno muerto (OBJ_DEAD), en todas las carpetas de
# vectores de oraculo_moh (sin worktrees ni targets; una vez cada archivo igual): la distancia en planta entre los dos.
import os, re, hashlib, math
vistos = set(); res = []
for r, ds, fs in os.walk('.'):
    ds[:] = [d for d in ds if not d.startswith(('worktrees', 'target'))]
    if 'Player_OnTouch.txt' not in fs: continue
    p = os.path.join(r, 'Player_OnTouch.txt'); b = open(p, 'rb').read(); h = hashlib.md5(b).hexdigest()
    if h in vistos: continue
    vistos.add(h)
    for blq in b.decode('utf-8', 'replace').split('\nllamada ')[1:]:
        d = dict(re.findall(r'^  \*(\S+)=(-?\d+)', blq, re.M))
        if d.get('other.type') != '1': continue
        dead = [o for o in ('obj', 'other') if int(d.get(o + '.flags', 0)) & 0x20000000]
        if not dead: continue
        dx = (int(d['obj.pos.x']) - int(d['other.pos.x'])) / 65536; dz = (int(d['obj.pos.z']) - int(d['other.pos.z'])) / 65536
        paso = re.match(r'\d+ paso=(\d+)', blq)
        res.append((round(math.hypot(dx, dz)), r, paso[1] if paso else '?', dead))
res.sort()
print(len(res), 'llamadas con un muerto; las más cercanas:', res[:8])
