# De las trazas del nativo (t7/w_<g>/<g>.traza.txt) saca el estado de los jugadores (las líneas «jugador*.obj.» y
# «jugador*.ctl.») al final de cada paso a vectores_t8/<g>/jugador.txt: «jugador paso=N quien=jugador campo=valor ...».
import glob, os, re
T7 = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8b'
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8'
CAMPOS = ['ctl.pitch', 'ctl.flags', 'ctl.weapon', 'obj.height', 'obj.pos.x', 'obj.pos.y', 'obj.pos.z', 'obj.rot.y', 'obj.state']
for d in sorted(glob.glob(os.path.join(T7, 'w_*'))):
    g = os.path.basename(d)[2:]
    est = {}; paso = None; filas = []
    def vuelca():
        for q in sorted(est):
            e = est[q]
            filas.append('jugador paso=%d quien=%s %s' % (paso, q, ' '.join('%s=%s' % (c, e[c]) for c in CAMPOS if c in e)))
    for line in open(os.path.join(d, g + '.traza.txt'), encoding='utf-8'):
        if line.startswith('@ '):
            if paso is not None: vuelca()
            paso = int(line[2:]); continue
        m = re.match(r'(jugador\d*)\.((?:obj|ctl)\..*?)=(.*)', line.rstrip('\n'))
        if m:
            q, c, v = m.groups()
            est.setdefault(q, {})[c] = v
    if paso is not None: vuelca()
    open(os.path.join(V, g, 'jugador.txt'), 'w').write('\n'.join(filas) + '\n')
    print(g, len(filas))
