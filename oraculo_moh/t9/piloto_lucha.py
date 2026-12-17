# Piloto de nativo_level2p con el nativo en el bucle: cada TRAMO pasos corre el nativo desde el principio con la entrada
# hecha hasta ahí, lee de la traza dónde están y hacia dónde miran los dos jugadores, y planea el tramo siguiente: cada
# uno gira hacia el otro, anda hacia él y dispara a pulsos. Si se atasca, va de lado. Muerto, pulsa X para volver.
# Uso: piloto_lucha.py CARPETA ESCENARIO PASOS TRUCOS [LIMITE] [SELECT_DESDE]
import sys, os, math, subprocess, random
car, esc, pasos, trucos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
limite = int(sys.argv[5]) if len(sys.argv) > 5 else 0
N = r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target\i686-pc-windows-msvc\release\nativo_level2p.exe'
D = r'C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
TRAMO = int(os.environ.get('TRAMO', '30'))
ARR, DER, IZQ, X, CIR, L1, R1 = 0x1000, 0x2000, 0x8000, 0x40, 0x20, 0x4, 0x8
os.makedirs(car, exist_ok=True)
r = random.Random(esc * 1000 + trucos)
ent = []  # (a, b)
def correr(n):
    with open(os.path.join(car, 'entrada.txt'), 'w') as f:
        for a, b in ent:
            f.write('%04X 80 80 80 80 | %04X 80 80 80 80\n' % (a, b))
    t = os.path.join(car, 'tramo.traza')
    subprocess.run([N, '--disco', D, '--escenario', str(esc), '--pasos', str(n), '--semilla', '1', '--trucos', str(trucos),
                    '--limite', str(limite), '--entrada', os.path.join(car, 'entrada.txt'), '--traza', t],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    st = {}; p2 = None
    for l in open(t, encoding='utf-8', errors='replace'):
        if l.startswith('g.g_pPlayerObj2='):
            p2 = l.strip().split('=')[1]
        elif l.startswith('jugador.obj.') or l.startswith('obj['):
            k, _, v = l.strip().partition('=')
            try: st[k] = int(v)
            except ValueError: pass
    def j(pre):
        return dict(x=st.get(pre + 'pos.x', 0) >> 16, z=st.get(pre + 'pos.z', 0) >> 16, yaw=(st.get(pre + 'rot.y', 0) >> 16) % 4096,
                    hp=st.get(pre + 'health', 0), flags=st.get(pre + 'flags', 0))
    return j('jugador.obj.'), j(p2 + '.')
atasco = [0, 0]; ult = [None, None]; lado = [0, 0]; anda = [False, False]
def decide(yo, otro, k, i):
    dead = yo['flags'] & 0x20000000 or yo['hp'] <= 0
    if dead:
        return X if (i // 4) % 2 == 0 else 0
    dx, dz = otro['x'] - yo['x'], otro['z'] - yo['z']
    want = math.degrees(math.atan2(dx, dz)) * 4096 / 360
    e = (want - yo['yaw'] + 2048) % 4096 - 2048
    dist = math.hypot(dx, dz)
    b = 0
    if e > 120: b |= DER
    elif e < -120: b |= IZQ
    if abs(e) < 400 and dist > 500: b |= ARR; anda[k] = True
    if lado[k] > 0:
        b |= (L1 if (k + i // 40) % 2 else R1); b &= ~(DER | IZQ)
    if abs(e) < 500 and i % 2 == k % 2: b |= X
    if r.random() < 0.004: b |= CIR
    return b
hecho = 0
yo0, yo1 = None, None
while hecho < pasos:
    if hecho:
        yo0, yo1 = correr(hecho)
    for k, s in enumerate((yo0, yo1)):
        if s is None: continue
        if ult[k] and abs(s['x'] - ult[k][0]) + abs(s['z'] - ult[k][1]) < 20 and lado[k] == 0 and anda[k]:
            atasco[k] += 1
        else:
            atasco[k] = 0
        if atasco[k] >= 2: lado[k] = 2; atasco[k] = 0
        elif lado[k] > 0: lado[k] -= 1
        ult[k] = (s['x'], s['z']); anda[k] = False
    for i in range(hecho, min(hecho + TRAMO, pasos)):
        if yo0 is None:
            a = b = (ARR if i % 3 else 0)
        else:
            a, b = decide(yo0, yo1, 0, i), decide(yo1, yo0, 1, i)
            for s_, bb in ((yo0, a), (yo1, b)):
                if bb & DER: s_['yaw'] = (s_['yaw'] + 50) % 4096
                elif bb & IZQ: s_['yaw'] = (s_['yaw'] - 50) % 4096
        ent.append((a, b))
    hecho = min(hecho + TRAMO, pasos)
    if yo0: print(hecho, 'p0', yo0, 'p1', yo1, flush=True)
correr(pasos)
print('fin')
