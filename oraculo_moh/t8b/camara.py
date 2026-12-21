# De las trazas del nativo (t7/w_<g>/<g>.traza.txt, sin cambios en tools/nativo desde entonces) saca el estado del
# objeto cámara (onUpdate = &Camera_Update) al final de cada paso, con todos los campos de CAMPOS, a
# vectores_t8/<g>/camara.txt: una línea «camara paso=N handle=H campo=valor ...» por paso y cámara.
import glob, os, re
T7 = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8b'
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8'
X = ['x', 'y', 'z']
CAMPOS = ['ctl.mode', 'ctl.shakeAmp', 'ctl.shakeFrames', 'ctl.eyeHeight', 'ctl.lookHeight', 'ctl.offShift', 'ctl.lookYaw',
          'ctl.hTarget', 'ctl.viewDist']
CAMPOS += ['ctl.xform.eye[%d]' % i for i in range(3)] + ['ctl.xform.look[%d]' % i for i in range(3)]
CAMPOS += ['ctl.xform.m.m[%d][%d]' % (i, j) for i in range(3) for j in range(3)] + ['ctl.xform.m.t[%d]' % i for i in range(3)]
for v in ['look', 'side', 'animEye', 'eyeOff', 'lookOff', 'sideOff', 'eyeGoal', 'lookGoal', 'sideGoal']:
    CAMPOS += ['ctl.%s.%s' % (v, c) for c in X]
CAMPOS += ['pos.' + c for c in X] + ['rot.' + c for c in X] + ['vel.' + c for c in X] + ['move.' + c for c in X]
CAMPOS += ['m.m[%d][%d]' % (i, j) for i in range(3) for j in range(3)] + ['m.t[%d]' % i for i in range(3)]
CAMPOS += ['floorY', 'speed', 'state', 'vars[2]', 'onGround', 'flags']
for d in sorted(glob.glob(os.path.join(T7, 'w_*'))):
    g = os.path.basename(d)[2:]
    cams = set(); est = {}; paso = None; filas = []
    def vuelca():
        for h in sorted(cams):
            e = est.get(h, {})
            filas.append('camara paso=%d handle=%s %s' % (paso, h, ' '.join('%s=%s' % (c, e[c]) for c in CAMPOS if c in e)))
    for line in open(os.path.join(d, g + '.traza.txt'), encoding='utf-8'):
        if line.startswith('@ '):
            if paso is not None: vuelca()
            paso = int(line[2:]); continue
        m = re.match(r'obj\[([0-9A-F]+)\]\.(.*?)=(.*)', line.rstrip('\n'))
        if m:
            h, c, v = m.groups()
            if c == 'onUpdate':
                if v == '&Camera_Update': cams.add(h)
                else: cams.discard(h)
            est.setdefault(h, {})[c] = v
        elif line.startswith('- obj['):
            h = line[6:14]; cams.discard(h); est.pop(h, None)
    if paso is not None: vuelca()
    os.makedirs(os.path.join(V, g), exist_ok=True)
    open(os.path.join(V, g, 'camara.txt'), 'w').write('\n'.join(filas) + '\n')
    print(g, len(filas))
