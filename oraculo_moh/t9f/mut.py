# mut.py (t9f, quinto REHAZ de T9): mutaciones en worktrees/T9F_mut (HEAD de main), perfil `pruebas`, vectores_t9.
# Cada una: aplica el cambio, corre las pruebas indicadas en orden hasta la primera que falla (con TODAS=1, todas) y
# apunta el resultado; luego lo deshace. Las de E1-E3 de la 5.ª T9R, más las del barrido de ramas (ramas/mut1.py y
# ramas/mut2.py). Uso: python mut.py [id...]
import os, subprocess, sys, runpy
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
SUF = os.environ.get('SUF', '')
W = B + r'\worktrees\T9F_mut' + SUF
OUT = B + r'\t9f\mut' + SUF
os.makedirs(OUT, exist_ok=True)
SOLO = set(sys.argv[1:])
TODAS = os.environ.get('TODAS') == '1'
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\target_t9f_mut' + SUF
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; PA = 'crates/sim/src/partida.rs'; PY = 'crates/sim/src/proyectil.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
TODO_POT = [RE, PT, L2, JU, 'sim']
MUT = [
 # E2 (de la 4.ª revisión)
 ('hgj', 'E2: danar_jugador pasa g.pos y no g.previo', PY, 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.previo);', 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.pos);', [PT]),
 ('hgm', 'E2: entre jugadores, previo = pos de ahora del atacante', PY, '                previo: antes.get(a).copied().unwrap_or(pos_a),', '                previo: pos_a,', [PT]),
 # E2, propias
 ('hgv', 'E2 propia: entre jugadores, previo = dónde estaba la víctima al empezar el paso', PY, '                previo: antes.get(a).copied().unwrap_or(pos_a),', '                previo: antes.get(v).copied().unwrap_or(pos_a),', [PT]),
 ('hge', 'E2 propia: con explosión, danar_jugador no llama a sumar_herida', PY, '        if esc.partida.activa {\n            j.partida.sumar_herida(', '        if esc.partida.activa && g.explosion.is_none() {\n            j.partida.sumar_herida(', [PT]),
 # E1 (de la 4.ª revisión)
 ('pwt', 'E1: Powerups_Update sin flag', PA, '                if todos || p.tiempo == 0 {', '                if p.tiempo == 0 {', TODO_POT),
 ('pwd', 'E1: Powerups_Update descuenta 2', PA, '            if p.tiempo >= 0 {\n                p.tiempo -= 1;', '            if p.tiempo >= 0 {\n                p.tiempo -= 2;', TODO_POT),
 ('pwr', 'E1: Powerups_Update con remove', PA, '                    self.jugadores[i].partida.potenciadores.swap_remove(k);', '                    self.jugadores[i].partida.potenciadores.remove(k);', TODO_POT),
 # E1, propias
 ('pwk', 'E1 propia: el que pasa al hueco no se mira en la misma vuelta (sin i--)', PA, '                    self.acabar_potenciador(i, poder);\n                    continue;', '                    self.acabar_potenciador(i, poder);\n                    k += 1;\n                    continue;', TODO_POT),
 ('pwp', 'E1 propia: con flag también descuenta y quita los pausados', PA, '            if p.tiempo >= 0 {\n                p.tiempo -= 1;', '            if p.tiempo >= 0 || todos {\n                p.tiempo -= 1;', TODO_POT),
 ('pwz', 'E1 propia: se acaba al llegar a 1', PA, '                if todos || p.tiempo == 0 {', '                if todos || p.tiempo <= 1 {', TODO_POT),
 ('pwe', 'E1 propia: Powerups_Update no llama a Powerup_Expire', PA, '                    self.acabar_potenciador(i, poder);\n                    continue;', '                    let _ = poder;\n                    continue;', TODO_POT),
 # 63ee0eb, modo 0
 ('e0m', '63ee0eb: el desvío solo en el modo 1', J, '            if matches!(m, modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA) {', '            if matches!(m, modo::APUNTAR_AUTOMATICA) {', [L2, JU]),
 ('e0p', 'propia: en el modo 0 el desvío del cabeceo y no el de la guiñada', J,
  '            if matches!(m, modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA) {\n                j.desvio[0].wrapping_mul(8)',
  '            if m == modo::APUNTAR_TIRO {\n                j.desvio[1].wrapping_mul(8)\n            } else if m == modo::APUNTAR_AUTOMATICA {\n                j.desvio[0].wrapping_mul(8)', [L2, JU]),
 ('e0g', 'propia: en el modo 0 sin el giro de la vista', J, '        self.girando = g.wrapping_add(c.guinada).wrapping_add(mira) != 0;', '        self.girando = if m == modo::APUNTAR_TIRO { mira != 0 } else { g.wrapping_add(c.guinada).wrapping_add(mira) != 0 };', [L2, JU]),
 ('e1c', 'E4 de T9R3: girando sin el modo 1', J, '        if !gira_con_la_mira(m) {', '        if !gira_con_la_mira(m) || m == modo::APUNTAR_AUTOMATICA {', [L2]),
 # Muestra: Powerups_Pause
 ('pps', 'Muestra: Powerups_Pause pone el tiempo a 0 en vez de negarlo', PA, '            if x.tiempo > 0 {\n                x.tiempo = -x.tiempo;', '            if x.tiempo > 0 {\n                x.tiempo = 0;', TODO_POT),
 ('ppn', 'Muestra: Powerups_Pause no hace nada', PA, '            if x.tiempo > 0 {\n                x.tiempo = -x.tiempo;', '            if x.tiempo > 0 && false {\n                x.tiempo = -x.tiempo;', TODO_POT),
]


for extra in os.environ.get('FUENTES', 'mut1.py mut2.py').split():
    p = os.path.join(B, 't9f', 'ramas', extra)
    if os.path.exists(p):
        MUT += runpy.run_path(p)['MUT']

def run(tests, log):
    out = []
    for t in tests:
        if t == 'sim':
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'sim', '--lib', '--no-fail-fast']
        else:
            cmd = ['cargo', 'test', '--profile', 'pruebas', '-p', 'oraculo', '--test', t, '--no-fail-fast', '--', '--nocapture']
        r = subprocess.run(cmd, cwd=W, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        txt = r.stdout.decode('utf-8', 'replace')
        log.write('$ ' + ' '.join(cmd) + '\n' + txt + '\n')
        if 'could not compile' in txt or 'error[E' in txt:
            out.append((t, 'NO COMPILA', []))
            return out
        fallan = [l.split()[1] for l in txt.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        out.append((t, r.returncode, fallan))
        if r.returncode != 0 and not TODAS:
            break
    return out
res = open(os.path.join(OUT, 'resumen.txt'), 'a', encoding='utf-8')
if os.environ.get('SOLO_EXTRA') == '1':
    MUT = MUT[17:]
if os.environ.get('SALTAR'):  # archivo con los ids que ya fallaron en otra pasada: no se repiten
    saltar = set(open(os.environ['SALTAR'], encoding='utf-8').read().split())
    MUT = [m for m in MUT if m[0] not in saltar]
PARTE = os.environ.get('PARTE')  # «i/n»: solo una de cada n
if PARTE:
    pi, pn = map(int, PARTE.split('/'))
    MUT = [m for k, m in enumerate(MUT) if k % pn == pi]
for mid, que, f, a, b, tests in MUT:
    if SOLO and mid not in SOLO:
        continue
    p = os.path.join(W, f)
    s = open(p, encoding='utf-8', newline='').read()
    if '\r\n' in s:
        a = a.replace('\n', '\r\n'); b = b.replace('\n', '\r\n')
    n = s.count(a)
    if n != 1:
        res.write(f'{mid} NO APLICADA ({n} veces): {que}\n'); res.flush(); continue
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
    try:
        with open(os.path.join(OUT, mid + '.log'), 'w', encoding='utf-8') as log:
            r = run(tests, log)
    finally:
        open(p, 'w', encoding='utf-8', newline='').write(s)
    if any(rc == 'NO COMPILA' for _, rc, _ in r):
        estado = 'NO COMPILA'
    else:
        estado = 'FALLA' if any(rc != 0 for _, rc, _ in r) else 'PASA'
    det = '; '.join(f'{t} rc {rc} {",".join(fl)}' for t, rc, fl in r)
    res.write(f'{mid} {estado}: {que} [{det}]\n'); res.flush()
res.write('fin\n')
