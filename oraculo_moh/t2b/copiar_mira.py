# Copia a vectores_t2/<nivel>/mira/ los vectores de la mira (t2b/w_<nivel>/vectores), solo con lo que usa
# la prueba t2_m02::mira_del_jugador: las llamadas desde Player_UpdateAim (y las de Player_UpdateAim), y de
# ellas los argumentos, los bytes, la vuelta y los campos de ctl y del objeto que hacen falta.
import os, re, glob
T2B = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2b'
DST = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2'
CAMPOS_OBJ = re.compile(r'^  (despues )?\*obj\.(handle|type|flags|flags2|pos\.[xyz]|rot\.[xyz]|scale\.[xyz]|bound\.v[xyz]|boundRadius|numPlanes|box(Lo|Hi)\.v[xyz])=')
CAMPOS_CTL = re.compile(r'^  (despues )?\*ctl\.(flags|zoom|aim\.[xyz])=')
def filtra(src, dst, quien):
    out = []
    bloque = None
    with open(src, encoding='utf-8') as f:
        for l in f:
            if l.startswith('#'):
                out.append(l); continue
            if l.startswith('llamada '):
                if bloque and bloque[1]: out.extend(bloque[0])
                bloque = [[l], quien is None]
                continue
            if bloque is None: continue
            if l.startswith('  desde '):
                if quien is not None and l.strip() == 'desde ' + quien: bloque[1] = True
                bloque[0].append(l); continue
            if l.startswith('  arg ') or l.startswith('  vuelve') or re.match(r'^  (despues )?\*[a-zA-Z0-9]+\[0\.\.32\]=', l) or CAMPOS_OBJ.match(l) or CAMPOS_CTL.match(l):
                bloque[0].append(l)
    if bloque and bloque[1]: out.extend(bloque[0])
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').writelines(out)
for w in sorted(glob.glob(T2B + '/w_*')):
    n = os.path.basename(w)[2:]
    v = w + '/vectores'
    if not os.path.isfile(v + '/Player_UpdateAim.txt') or not os.path.isfile(v + '/World_TraceLine.txt'):
        continue
    for fn, quien in [('Player_UpdateAim', None), ('World_TraceLine', 'Player_UpdateAim'), ('Obj_TraceSphere', 'Player_UpdateAim'), ('Obj_TraceLine', 'Player_UpdateAim')]:
        if os.path.isfile(f'{v}/{fn}.txt'):
            filtra(f'{v}/{fn}.txt', f'{DST}/{n}/mira/{fn}.txt', quien)
    print(n)
