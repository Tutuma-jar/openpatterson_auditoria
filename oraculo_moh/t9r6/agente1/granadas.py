# Player_ThrowGrenade que crea la granada: la y de la granada al salir de Grenade_Create (Projectile_Create del mismo
# paso), el suelo del jugador (obj.floorY), y la posición final (pos) y prevPos que escribe la llamada. Rama ajm4:
# granada bajo el suelo (floorY < pos.y al crearse). Rama ajm5: un objeto en el tramo (pos final == prevPos).
import glob, os, re
R = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9'
def bloques(f):
    cur = None; ls = []
    for l in open(f, encoding='utf-8', errors='replace'):
        if l.startswith('llamada '):
            if cur: yield cur, ls
            cur = l.strip(); ls = []
        else: ls.append(l.rstrip('\n'))
    if cur: yield cur, ls
for f in sorted(glob.glob(R + '/*/vectores/Player_ThrowGrenade.txt')):
    g = f.replace('\\', '/').split('/')[-3]
    pcs = {}
    pf = os.path.join(os.path.dirname(f), 'Projectile_Create.txt')
    if os.path.exists(pf):
        for h, ls in bloques(pf):
            if not any('desde Grenade_Create' in l for l in ls): continue
            paso = int(re.search(r'paso=(\d+)', h)[1])
            kv = dict(re.match(r'  (\*vuelve\.pos\.[xyz])=(-?\d+)', l).groups() for l in ls if re.match(r'  \*vuelve\.pos\.[xyz]=', l))
            pcs[paso] = kv
    for h, ls in bloques(f):
        mem = {}
        for l in ls:
            m = re.match(r'  mem (obj\[[0-9A-F]+\])\.(pos|prevPos)\.([xyz]): (-?\d+) -> (-?\d+)', l)
            if m: mem.setdefault(m[1], {})[m[2] + '.' + m[3]] = int(m[5])
        gr = [o for o, d in mem.items() if 'prevPos.x' in d]
        if not gr: continue
        paso = int(re.search(r'paso=(\d+)', h)[1])
        fy = [int(l.split('=')[1]) for l in ls if l.startswith('  *obj.floorY=')]
        d = mem[gr[0]]
        ini = pcs.get(paso, {})
        y0 = int(ini.get('*vuelve.pos.y', 'nan')) if ini else None
        bajo = (y0 is not None and fy and fy[0] < y0)
        atras = all(d.get('pos.' + c) == d.get('prevPos.' + c) for c in 'xyz') and 'pos.x' in d
        print(g, h, 'floorY', fy[:1], 'y al crear', y0, 'pos final', [d.get('pos.' + c) for c in 'xyz'],
              'prevPos', [d.get('prevPos.' + c) for c in 'xyz'], '| bajo el suelo' if bajo else '', '| vuelve atrás (objeto)' if atras else '')
