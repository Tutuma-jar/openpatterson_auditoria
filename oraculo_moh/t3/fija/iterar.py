import subprocess, sys, os, re
T = r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t3\fija'
DISC = r'C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
OR = r'C:\Users\Pablo\Documents\Proyectos\openpatterson_rust\target\release\oraculo.exe'
FIJA = os.path.join(T, r'target\release\fija.exe')
BASE = r'C:\Users\Pablo\Documents\Proyectos\openpatterson_rust\grabaciones\oraculo\nivel_9_4.opgrab'
env = dict(os.environ, OPENPATTERSON_DISC=DISC, ORACULO_TARGET=r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target')

def nativo(opgrab, carpeta, vectores=False):
    args = [OR, 'nativo', DISC, opgrab, carpeta]
    if vectores:
        args += ['--vectores', os.path.join(T, 'lista.txt'), '--vectores-repetidas', '1', '--vectores-max', '3000']
    subprocess.run(args, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    nombre = os.path.splitext(os.path.basename(opgrab))[0]
    st = {}
    paso = 0
    for l in open(os.path.join(carpeta, nombre + '.traza.txt'), encoding='utf-8'):
        if l.startswith('@ '):
            paso = int(l[2:])
        elif l.startswith('jugador.'):
            k, _, v = l.rstrip('\n').partition('=')
            st[k] = v
    return paso, st

pref = '-'
fase = 0
x, y, z, yaw = None, None, None, None
it = 0
while fase < 2 and it < 40:
    it += 1
    if pref == '-':
        # Del inicio: la posición del arranque la da el propio tramo con el nativo del paso 0 (se pide 1 paso).
        out = os.path.join(T, 'it_0.opgrab')
        subprocess.run([FIJA, 'tramo', DISC, BASE, '-', out, '0', '0', '0', '0', '0', '30'], check=True, stdout=subprocess.DEVNULL)
        pref = out
    paso, st = nativo(pref, os.path.join(T, 'wi'))
    x, y, z = (int(st['jugador.obj.pos.' + c]) for c in 'xyz')
    yaw = int(st['jugador.ctl.yaw'])
    salud = int(st['jugador.obj.health']) >> 16
    out = os.path.join(T, 'it_%d.opgrab' % it)
    r = subprocess.run([FIJA, 'tramo', DISC, BASE, pref, out, str(x), str(y), str(z), str(yaw), str(fase), '30'], check=True, capture_output=True, text=True)
    m = re.search(r'FASE (\d+) PASOS (\d+)', r.stdout)
    fase = int(m.group(1))
    print(f'it {it}: nativo paso {paso} pos {x>>16},{z>>16} yaw {(yaw>>16)&4095} salud {salud} -> fase {fase}, {m.group(2)} pasos', flush=True)
    pref = out
fin = os.path.join(T, 'fija_9_4.opgrab')
subprocess.run([FIJA, 'final', pref, fin, '1800'], check=True)
paso, st = nativo(fin, os.path.join(T, 'w'), vectores=True)
print('final:', paso, st.get('jugador.ctl.flags'), st.get('jugador.ctl.lastHitBy'), st.get('jugador.obj.health'))
