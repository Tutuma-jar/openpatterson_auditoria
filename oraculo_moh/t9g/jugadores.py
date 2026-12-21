# t9g: como t9b/jugadores.py con el zum y su meta (ctl.zoom, ctl.zoomGoal). Como t9/jugadores.py (los dos jugadores al final de cada paso, de la traza del nativo de LEVEL2P), y además el ojo de
# cada uno: «ojo=» es CameraCtl.eyeHeight de su cámara (la de PlayerCtl.hCamera) y «ctl.ctlMode=» el modo de control.
# Uso: jugadores.py TRAZA SALIDA
import sys
CAMPOS_OBJ = ['pos.x', 'pos.y', 'pos.z', 'rot.y', 'health', 'maxHealth', 'height', 'flags']
CAMPOS_CTL = ['yaw', 'pitch', 'kills', 'slot', 'powerFlags', 'numPowerups', 'flags', 'zoom', 'zoomGoal', 'ctlMode']
st = {}; p2 = None; paso = None
out = open(sys.argv[2], 'w')
def volcar():
    for k, pre in ((0, 'jugador.'), (1, (p2 or '?') + '.')):
        v = ['paso=%d' % paso, 'k=%d' % k]
        for c in CAMPOS_OBJ:
            x = st.get(pre + ('obj.' if k == 0 else '') + c)
            if x is not None: v.append('%s=%s' % (c, x))
        for c in CAMPOS_CTL:
            if c == 'ctlMode': continue
            x = st.get(pre + 'ctl.' + c)
            if x is not None: v.append('ctl.%s=%s' % (c, x))
        h = st.get(pre + 'ctl.hCamera')
        if h is not None:
            x = st.get('obj[%08X].ctl.eyeHeight' % int(h))
            if x is not None: v.append('ojo=%s' % x)
        x = st.get(pre + 'ctl.ctlMode')
        if x is not None: v.append('ctl.ctlMode=%s' % x)
        out.write('jugador ' + ' '.join(v) + '\n')
for l in open(sys.argv[1], encoding='utf-8', errors='replace'):
    if l.startswith('@ '):
        if paso is not None: volcar()
        paso = int(l[2:]); continue
    if l.startswith('g.g_pPlayerObj2='):
        p2 = l.strip().split('=')[1]
    k, s, v = l.strip().partition('=')
    if s and (k.startswith('jugador.') or (p2 and k.startswith(p2 + '.')) or k.endswith('.ctl.eyeHeight')):
        st[k] = v
if paso is not None: volcar()
