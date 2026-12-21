# Pasos en que Obj_Hurt corre dentro de Obj_UpdateAll (antes de Obj_CollideAll): muertes en el propio Player_Update
# (caída fuera del mundo) u otras heridas fuera de la pasada de choques. Sobre todos los *.llamadas.txt de LEVEL2P.
import glob, os, re, sys
n = 0; pasos = 0; archivos = 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], '**', '*.llamadas.txt'), recursive=True)):
    archivos += 1
    for line in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'(\d+): (.*)', line)
        if not m: continue
        t = m[2]
        i = t.find('Obj_UpdateAll=')
        if i < 0: continue
        j = t.find('Obj_CollideAll=', i)
        seg = t[i:j if j >= 0 else len(t)]
        pasos += 1
        if 'Obj_Hurt=' in seg:
            n += 1
            print(f"{os.path.basename(f)} paso {m[1]}: {' '.join(w for w in seg.split() if w.split('=')[0] in ('Obj_Hurt','Player_StartDeath','Player_Update','Projectile_Update','Grenade_Explode','Obj_Explode'))}")
print(f'{archivos} archivos, {pasos} pasos, {n} con Obj_Hurt antes de Obj_CollideAll')
