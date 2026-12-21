# buscar.py (dso de T9R 2.ª, t9c): variantes de la entrada de mata2_12_2 (nivel 12_2, escenario 1, trucos 1, semilla
# 1) con los botones del jugador 0 cambiados en algunos pasos de los 120 de antes de su muerte (paso 1660), como
# t9c/e4/buscar.py, hasta que la muerte sea de pie con MUERE_1 (bodyAnim 0x20, `rand() & 0x1F` en
# PlayerBody_StartDeath): solo vectores de Player_StartDeath. Deja muere1.entrada.txt.
import os, random, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
N = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_nativo\i686-pc-windows-msvc\release\nativo_level2p.exe'
D = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
ENT = r'..\..\vectores_t9\mata2_12_2\mata2_12_2.entrada.txt'
MUERTE, FIN = 1660, 1760
base = []
for l in open(ENT, encoding='utf-8'):
    l = l.strip()
    if not l or l.startswith('#'):
        continue
    n, r = 1, l
    if '*' in l and '|' not in l.split('*')[0]:
        n, r = l.split('*', 1); n = int(n)
    base += [[s.strip() for s in r.split('|')] for _ in range(n)]
BOT = [0x0040, 0x2040, 0x8040, 0x0040, 0x0000, 0x1000, 0x2000, 0x8000]
open('lista.txt', 'w', newline='\n').write('Player_StartDeath\n')
def variante(k):
    r = random.Random(1000 + k)
    p = [list(x) for x in base[:FIN]]
    for _ in range(r.randint(1, 3)):
        t = r.randint(MUERTE - 120, MUERTE - 2)
        for i in range(t, min(t + r.randint(1, 25), MUERTE - 1)):
            p[i][0] = '%04X 80 80 80 80' % r.choice(BOT)
    return p
def correr(k):
    d = 'p%d' % (k % 2); os.makedirs(d, exist_ok=True)
    p = variante(k)
    with open(d + '/entrada.txt', 'w', newline='\n') as f:
        f.writelines('%s | %s\n' % (a, b) for a, b in p)
    vd = d + '/v'
    subprocess.run([N, '--disco', D, '--escenario', '1', '--pasos', str(FIN), '--semilla', '1', '--trucos', '1',
                    '--limite', '0', '--entrada', d + '/entrada.txt', '--vectores-ctl', '--vectores', 'lista.txt', '--vectores-dir', vd],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        t = open(vd + '/Player_StartDeath.txt', encoding='utf-8').read()
    except OSError:
        return k, p, []
    return k, p, re.findall(r'paso=(\d+)[\s\S]*?despues \*obj\.ctl\.bodyAnim=(\d+)', t)
with ThreadPoolExecutor(2) as ex:
    for lote in range(0, int(sys.argv[1]) if len(sys.argv) > 1 else 200, 2):
        for k, p, ms in ex.map(correr, [lote, lote + 1]):
            print(k, ms, flush=True)
            if any(a == '32' for _, a in ms):
                with open('muere1.entrada.txt', 'w', newline='\n') as f:
                    f.write('# muere1_12_2 (t9c, dso): variante %d de mata2_12_2 (t9c/muere1/buscar.py): muertes %s\n' % (k, ms))
                    f.writelines('%s | %s\n' % (a, b) for a, b in p)
                print('HALLADA', k, flush=True); sys.exit(0)
