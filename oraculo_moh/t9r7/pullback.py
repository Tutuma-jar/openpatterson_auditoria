# pullback.py (T9R 7.ª): en todos los Projectile_Create de jugador de oraculo_moh, por (desde, modelHash, tipo),
# cuántos retroceden (vuelve.pos != vuelve.prevPos tras la llamada) y la escala del proyectil (*vuelve.scale.z).
import os, re, sys, collections
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
cnt = collections.Counter(); ej = {}
for root, ds, fs in os.walk(B):
    if 'worktrees' in root or 'target' in root.split(os.sep)[-1] or '\\target' in root: 
        ds[:] = []; continue
    if 'Projectile_Create.txt' in fs and root.endswith('vectores'):
        txt = open(os.path.join(root, 'Projectile_Create.txt'), encoding='utf-8', errors='replace').read()
        if 'level2p' not in txt.split('\n',1)[0]: continue
        for bloque in txt.split('\nllamada ')[1:]:
            d = {}
            for l in bloque.splitlines():
                l = l.strip()
                if l.startswith('desde '): d['desde'] = l[6:]
                m = re.match(r'(?:arg |\*|despues \*)?([\w\.\[\]]+)(?::[\w\.]+)?=(-?\w+)', l)
                if m:
                    k = m.group(1)
                    if l.startswith('despues'): k = 'D.' + k
                    d.setdefault(k, m.group(2))
            if int(d.get('shooter.flags', '0')) & 0x1000 == 0 and int(d.get('shooter.flags','0')) & 1 == 0:
                pass
            pos = tuple(d.get('D.vuelve.pos.' + c, d.get('vuelve.pos.' + c)) for c in 'xyz')
            prev = tuple(d.get('D.vuelve.prevPos.' + c, d.get('vuelve.prevPos.' + c)) for c in 'xyz')
            k = (d.get('desde'), d.get('modelHash'), d.get('type'), d.get('vuelve.scale.z', d.get('D.vuelve.scale.z')), pos != prev)
            cnt[k] += 1; ej.setdefault(k, root)
for k, v in sorted(cnt.items(), key=str):
    print(v, k, ej[k][len(B)+1:])
