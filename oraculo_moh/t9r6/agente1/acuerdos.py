# Corridas con jugadores.txt: su acuerdo, el primer paso en que baja la salud de alguien antes del acuerdo y el primer
# Player_Respawn / Player_StartDeath de la cobertura.
import os, glob, re
R = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9'
for d in sorted(glob.glob(R + '/*/jugadores.txt')):
    d = os.path.dirname(d); g = os.path.basename(d)
    ac = open(os.path.join(d, 'acuerdo.txt')).read().split()[0] if os.path.exists(os.path.join(d, 'acuerdo.txt')) else 'inf'
    acn = int(ac) if ac != 'inf' else 10**9
    prev = {}; baja = None; pasos = 0; maxp = 0; tc = 0
    for l in open(os.path.join(d, 'jugadores.txt')):
        kv = dict(x.split('=', 1) for x in l.split()[1:] if '=' in x)
        p = int(kv['paso']); k = kv['k']; h = int(kv.get('health', 0)); maxp = max(maxp, p)
        if p < acn:
            pasos += 1
            if k in prev and h < prev[k] and baja is None: baja = (p, k)
            if int(kv.get('ctl.flags', 0)) & 0 : pass
        prev[k] = h
    cob = {}
    cf = os.path.join(d, g + '.cobertura.txt')
    if os.path.exists(cf):
        for l in open(cf, encoding='utf-8', errors='replace'):
            q = l.split('\t')
            if q[0] in ('Player_Respawn', 'Player_StartDeath', 'Player_ThrowGrenade', 'PlayerAxisWith', 'Player_HolsterWeapon'): cob[q[0]] = (q[1], q[2])
    print(g, 'acuerdo', ac, 'ultimo', maxp, 'pasos-jugador<acuerdo', pasos, 'primera bajada de salud', baja, cob)
