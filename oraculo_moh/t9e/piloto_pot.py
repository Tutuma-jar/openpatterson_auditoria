# Piloto de nativo_level2p con el nativo en el bucle (como t9/piloto_lucha.py), para que los jugadores VIVOS cojan lo
# que se suelta al morir (CHEAT_DROPS) y los recogibles de salud. Cada TRAMO pasos corre el nativo desde el principio
# con la entrada hecha hasta ahí, lee de la traza los dos jugadores y los recogibles a la vista (onUpdate
# Powerup_Update o Powerup_UpdateFalling) y planea el tramo siguiente:
#   - si hay un recogible soltado tras empezar (handle nuevo) y el jugador está vivo, va a por él sin disparar;
#   - si está herido (y no es el que se deja), va al recogible a la vista más cercano;
#   - si no, se busca con el otro y le dispara a pulsos (como piloto_lucha), salvo el que «se deja» (alternan por
#     bajas), que se queda quieto para que lo maten pronto.
# Muerto, pulsa X para volver. Si se atasca, va de lado. Solo botones y cruceta (sin sticks).
# Uso: piloto_recoger.py CARPETA ESCENARIO PASOS TRUCOS [SEMILLA_AZAR]
import sys, os, math, subprocess, random
car, esc, pasos, trucos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
sem = int(sys.argv[5]) if len(sys.argv) > 5 else 0
N = os.environ.get('NATIVO', r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_nativo\i686-pc-windows-msvc\release\nativo_level2p.exe')
D = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
TRAMO = int(os.environ.get('TRAMO', '40'))
# t9e: se deja matar el jugador 0 hasta el paso CAMBIO y luego el 1 (así el 1 junta potenciadores y luego muere con
# ellos corriendo).
CAMBIO = int(os.environ.get('CAMBIO', '3600'))
ARR, DER, IZQ, X, L1, R1 = 0x1000, 0x2000, 0x8000, 0x40, 0x4, 0x8
os.makedirs(car, exist_ok=True)
r = random.Random(esc * 1000 + trucos + sem)
ent = []
iniciales = set()


def correr(n):
    with open(os.path.join(car, 'entrada.txt'), 'w') as f:
        for a, b in ent:
            f.write('%04X 80 80 80 80 | %04X 80 80 80 80\n' % (a, b))
    t = os.path.join(car, 'tramo.traza')
    subprocess.run([N, '--disco', D, '--escenario', str(esc), '--pasos', str(n), '--semilla', '1', '--trucos', str(trucos),
                    '--limite', '0', '--entrada', os.path.join(car, 'entrada.txt'), '--traza', t],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    st = {}; p2 = None; vivos = set(); paso = 0
    for l in open(t, encoding='utf-8', errors='replace'):
        if l.startswith('@ '):
            paso = int(l[2:]); continue
        if l.startswith('- obj['):
            vivos.discard(l[2:].strip()); continue
        if l.startswith('+ obj['):
            vivos.add(l[2:].strip()); continue
        if l.startswith('g.g_pPlayerObj2='):
            p2 = l.strip().split('=')[1]
        elif l.startswith('jugador.obj.') or l.startswith('obj['):
            k, _, v = l.strip().partition('=')
            try: st[k] = int(v)
            except ValueError: st[k] = v
    def j(pre):
        return dict(x=st.get(pre + 'pos.x', 0) >> 16, z=st.get(pre + 'pos.z', 0) >> 16,
                    yaw=(st.get(pre + 'rot.y', 0) >> 16) % 4096, hp=st.get(pre + 'health', 0),
                    hpmax=st.get(pre + 'maxHealth', 0), flags=st.get(pre + 'flags', 0))
    rec = []
    for o in vivos:
        u = st.get(o + '.onUpdate')
        if u in ('&Powerup_Update', '&Powerup_UpdateFalling'):
            rec.append(dict(h=o, x=st.get(o + '.pos.x', 0) >> 16, z=st.get(o + '.pos.z', 0) >> 16))
    return j('jugador.obj.'), j((p2 or '?') + '.'), rec


atasco = [0, 0]; ult = [None, None]; lado = [0, 0]; anda = [False, False]
blanco = [None, None]


def hacia(yo, x, z, k, i, tirar):
    dx, dz = x - yo['x'], z - yo['z']
    want = math.degrees(math.atan2(dx, dz)) * 4096 / 360
    e = (want - yo['yaw'] + 2048) % 4096 - 2048
    dist = math.hypot(dx, dz)
    b = 0
    if e > 100: b |= DER
    elif e < -100: b |= IZQ
    if abs(e) < 450 and dist > (500 if tirar else 40): b |= ARR; anda[k] = True
    if lado[k] > 0:
        b |= (L1 if (k + i // 40) % 2 else R1); b &= ~(DER | IZQ)
    if tirar and abs(e) < 500 and i % 2 == k % 2: b |= X
    return b


def decide(yo, otro, rec, k, i, quieto):
    if yo['flags'] & 0x20000000 or yo['hp'] <= 0:
        blanco[k] = None
        return X if (i // 4) % 2 == 0 else 0
    nuevos = [p for p in rec if p['h'] not in iniciales]
    # El que se deja matar no va a curarse: si no, nadie muere y no se suelta nada.
    cand = nuevos or (rec if yo['hp'] < yo['hpmax'] and not quieto else [])
    if cand:
        p = min(cand, key=lambda p: math.hypot(p['x'] - yo['x'], p['z'] - yo['z']))
        blanco[k] = p['h']
        return hacia(yo, p['x'], p['z'], k, i, False)
    blanco[k] = None
    # El que se deja matar también se acerca, pero no dispara.
    return hacia(yo, otro['x'], otro['z'], k, i, not quieto) & ~(X if quieto else 0)


hecho = 0
yo0 = yo1 = None; rec = []
bajas = [0, 0]
while hecho < pasos:
    if hecho:
        yo0, yo1, rec = correr(hecho)
        if not iniciales:
            iniciales.update(p['h'] for p in rec)
            iniciales.add('-')
    for k, s in enumerate((yo0, yo1)):
        if s is None: continue
        if ult[k] and abs(s['x'] - ult[k][0]) + abs(s['z'] - ult[k][1]) < 15 and lado[k] == 0 and anda[k]:
            atasco[k] += 1
        else:
            atasco[k] = 0
        if atasco[k] >= 2: lado[k] = 2; atasco[k] = 0
        elif lado[k] > 0: lado[k] -= 1
        ult[k] = (s['x'], s['z']); anda[k] = False
    # t9e: el que se deja matar es el 0 hasta CAMBIO y luego el 1.
    deja = 0 if hecho < CAMBIO else 1
    for i in range(hecho, min(hecho + TRAMO, pasos)):
        if yo0 is None:
            a = b = 0
        else:
            a = decide(yo0, yo1, rec, 0, i, deja == 0)
            b = decide(yo1, yo0, rec, 1, i, deja == 1)
            for s_, bb in ((yo0, a), (yo1, b)):
                if bb & DER: s_['yaw'] = (s_['yaw'] + 45) % 4096
                elif bb & IZQ: s_['yaw'] = (s_['yaw'] - 45) % 4096
        ent.append((a, b))
    hecho = min(hecho + TRAMO, pasos)
    if yo0:
        print(hecho, 'p0', yo0['hp'] >> 16, 'p1', yo1['hp'] >> 16, 'rec', len(rec),
              'nuevos', len([p for p in rec if p['h'] not in iniciales]), blanco, flush=True)
correr(pasos)
print('fin')
