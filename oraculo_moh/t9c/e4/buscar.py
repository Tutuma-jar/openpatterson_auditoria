# buscar.py (E4 de T9R 2.ª): busca, sobre la entrada de una corrida del nativo, variantes de los últimos pasos antes
# de una muerte para que lo que se suelta (CHEAT_DROPS, rand() & 0x1F en Player_DropPowerup, powerup.c:657) sea de
# una clase dada y que el vivo lo coja (el que mata suele estar encima: lo toca en el paso siguiente).
# rand() solo avanza con algunas animaciones y sonidos; cambiar los botones del que va a morir unos pasos antes cambia
# cuántas veces y con ello la clase.
# Uso: buscar.py ENTRADA ESC TRUCOS MUERTE CARPETA CLASE[,CLASE...] [PRUEBAS] [VENTANA] [JUGADOR]
#   CLASE: Freeze, Slow, Ricochet, SwapAmmo, Drop...  (los nombres de Powerup_Init*/Powerup_OnTouch*).
# Deja en CARPETA/<CLASE>.entrada.txt la primera variante que da cada clase cogida por el vivo.
import sys, os, subprocess, random, re
from concurrent.futures import ThreadPoolExecutor

ent, esc, trucos, muerte, car = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
clases = sys.argv[6].split(',')
pruebas = int(sys.argv[7]) if len(sys.argv) > 7 else 200
ventana = int(sys.argv[8]) if len(sys.argv) > 8 else 120
jugador = int(sys.argv[9]) if len(sys.argv) > 9 else 0
N = os.environ.get('NATIVO', r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_nativo\i686-pc-windows-msvc\release\nativo_level2p.exe')
D = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
os.makedirs(car, exist_ok=True)

base = []
for l in open(ent):
    l = l.strip()
    if not l or l.startswith('#'):
        continue
    n, r = 1, l
    if '*' in l and '|' not in l.split('*')[0]:
        n, r = l.split('*', 1)
        n = int(n)
    base += [[s.strip() for s in r.split('|')]] * n
base = [list(p) for p in base]
FIN = muerte + 40
BOTONES = [int(x, 16) for x in os.environ.get("BOTONES", "0040,2040,8040,0040,0000,1000,2000,8000").split(",")]


def correr(k, pasos):
    d = os.path.join(car, 'p%d' % (k % 2))
    os.makedirs(d, exist_ok=True)
    e = os.path.join(d, 'entrada.txt')
    with open(e, 'w', newline='\n') as f:
        for p in pasos:
            f.write('%s | %s\n' % (p[0], p[1]))
    ll = os.path.join(d, 'llam.txt')
    subprocess.run([N, '--disco', D, '--escenario', str(esc), '--pasos', str(len(pasos)), '--semilla', '1',
                    '--trucos', str(trucos), '--limite', '0', '--entrada', e, '--llamadas', ll],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    # Por paso: las clases que se sueltan y las que alguien coge (OnTouch y, en el mismo paso, Powerup_Taken).
    sueltas, cogidas = [], []
    for l in open(ll):
        m = l.split(' ')
        paso = m[0].rstrip(':')
        fs = dict(x.split('=') for x in m[1:] if '=' in x)
        if 'Player_DropPowerup' in fs:
            for f in fs:
                if f.startswith('Powerup_Init'):
                    sueltas.append((paso, f[len('Powerup_Init'):]))
        if 'Powerup_Taken' in fs:
            for f in fs:
                if f.startswith('Powerup_OnTouch') and f not in ('Powerup_OnTouchHealth', 'Powerup_OnTouchAmmo'):
                    cogidas.append((paso, f[len('Powerup_OnTouch'):]))
    return sueltas, cogidas


def variante(k):
    r = random.Random(k)
    pasos = [list(p) for p in base[:FIN]]
    if k > 0:
        for _ in range(r.randint(1, 3)):
            t = r.randint(muerte - ventana, muerte - 2)
            n = r.randint(1, 25)
            b = r.choice(BOTONES)
            for i in range(t, min(t + n, muerte - 1)):
                pasos[i][jugador] = '%04X 80 80 80 80' % b
    return pasos


halladas = {c for c in clases if os.path.exists(os.path.join(car, c + '.entrada.txt'))}
with ThreadPoolExecutor(2) as ex:
    k = 0
    while k < pruebas and len(halladas) < len(clases):
        lote = list(range(k, min(k + 2, pruebas)))
        vs = {j: variante(j) for j in lote}
        res = list(ex.map(lambda j: (j, correr(j, vs[j])), lote))
        for j, (s, c) in res:
            print(j, 'sueltas', s, 'cogidas', c, flush=True)
            for paso, cl in c:
                if cl in clases and cl not in halladas:
                    halladas.add(cl)
                    with open(os.path.join(car, cl + '.entrada.txt'), 'w', newline='\n') as f:
                        f.write('# %s: variante %d de %s (cogido en el paso %s)\n' % (cl, j, os.path.basename(ent), paso))
                        for p in vs[j]:
                            f.write('%s | %s\n' % (p[0], p[1]))
                    print('HALLADA', cl, j, paso, flush=True)
        k += 2
print('fin', sorted(halladas))
