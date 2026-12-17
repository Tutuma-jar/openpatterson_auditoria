# Saca de las corridas va_<grab> del nativo los datos de cada Explosion_Create para t7_m06.rs:
#   explosion paso=S desde=F spread=N h=obj[..] sin_piezas=P   (P: paso en que la traza pone numParts=0)
#   distancia paso=Q dx=.. dz=.. vuelve=D herido=0|1            (inl_DistAbs desde Explosion_Update; herido: Player_OnDamage en ese paso)
#   temblor paso=Q amp=A pasos=K                                (ctl.shakeAmp/shakeFrames de la cámara en la traza)
#   luz paso=Q dueno=obj[..]|0 r=.. g=.. b=.. radio=..          (g_pDynLightObj y g_DynLight al final del paso, si cambian)
# Salida: vectores_t7/<grab>/explosiones.txt
import os, re, struct, sys

T7 = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(os.path.dirname(T7), 'vectores_t7')


def llamadas(path):
    out = []
    if not os.path.exists(path):
        return out
    cur = None
    for l in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'llamada \d+ paso=(\d+)', l)
        if m:
            cur = {'paso': int(m.group(1)), 'lineas': []}
            out.append(cur)
        elif cur is not None:
            cur['lineas'].append(l.rstrip('\n'))
    return out


def campo(c, pref):
    for l in c['lineas']:
        s = l.strip()
        if s.startswith(pref):
            return s[len(pref):]
    return None


for d in sorted(os.listdir(T7)):
    if not d.startswith('va_'):
        continue
    g = d[3:]
    base = os.path.join(T7, d)
    ex = llamadas(os.path.join(base, 'vectores', 'Explosion_Create.txt'))
    dist = llamadas(os.path.join(base, 'vectores', 'inl_DistAbs.txt'))
    traza = os.path.join(base, g + '.traza.txt')
    sin = {}
    temblor = {}
    luz = {}
    estado_luz = {'dueno': '0', 'r': '0', 'g': '0', 'b': '0', 'radius': '0'}
    paso = 0
    for l in open(traza, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            paso = int(l[2:])
            continue
        m = re.match(r'(obj\[[0-9A-F]+\])\.numParts=0$', l.strip())
        if m:
            sin.setdefault(m.group(1), []).append(paso)
        m = re.match(r'g\.g_pDynLightObj=(\S+)$', l.strip())
        if m:
            estado_luz['dueno'] = m.group(1)
            luz[paso] = dict(estado_luz)
        m = re.match(r'g\.g_DynLight\.(r|g|b|radius)=(-?\d+)$', l.strip())
        if m:
            estado_luz[m.group(1)] = m.group(2)
            luz[paso] = dict(estado_luz)
        m = re.match(r'obj\[[0-9A-F]+\]\.ctl\.shake(Amp|Frames)=(-?\d+)$', l.strip())
        if m:
            temblor.setdefault(paso, {})[m.group(1)] = int(m.group(2))
    herido = set()
    for l in open(os.path.join(base, g + '.llamadas.txt'), encoding='utf-8', errors='replace'):
        m = re.match(r'(\d+): ', l)
        if m and re.search(r'\bPlayer_OnDamage=', l):
            herido.add(int(m.group(1)))
    lineas = []
    for c in ex:
        h = campo(c, 'vuelve=')
        s = c['paso']
        p = next((q for q in sin.get(h, []) if q > s), -1)
        lineas.append('explosion paso=%d desde=%s spread=%s h=%s sin_piezas=%d' % (
            s, campo(c, 'desde '), campo(c, 'arg spread:s32='), h, p))
    for c in dist:
        if campo(c, 'desde ') != 'Explosion_Update':
            continue
        b = bytes.fromhex(campo(c, '*d[0..32]=').replace(' ', ''))
        dx, dy, dz = struct.unpack('<hhh', b[:6])
        lineas.append('distancia paso=%d dx=%d dz=%d vuelve=%s herido=%d' % (
            c['paso'], dx, dz, campo(c, 'vuelve='), int(c['paso'] in herido)))
    for q in sorted(temblor):
        t = temblor[q]
        lineas.append('temblor paso=%d amp=%s pasos=%s' % (q, t.get('Amp', '-'), t.get('Frames', '-')))
    for q in sorted(luz):
        t = luz[q]
        lineas.append('luz paso=%d dueno=%s r=%s g=%s b=%s radio=%s' % (q, t['dueno'], t['r'], t['g'], t['b'], t['radius']))
    if ex:
        os.makedirs(os.path.join(SAL, g), exist_ok=True)
        open(os.path.join(SAL, g, 'explosiones.txt'), 'w').write('\n'.join(lineas) + '\n')
        print(g, len(ex), 'explosiones')
