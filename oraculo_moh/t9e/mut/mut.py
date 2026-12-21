# mut.py: mutaciones del cuarto REHAZ de T9 (t9e) en worktrees/T9E_mut (el HEAD que se le ponga). Como las de t9d:
# aplica el cambio, corre enteros los archivos de prueba de los que depende, apunta si alguno falla y lo deshace.
# Uso: mut.py [id...]
import os, subprocess, sys
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
W = os.environ.get('MUT_W', B + r'\worktrees\T9E_mut')
OUT = B + r'\t9e\mut'
SOLO = set(sys.argv[1:])
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\t9c\target_mut'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; P = 'crates/sim/src/proyectil.rs'; PA = 'crates/sim/src/partida.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
MUT = [
 # E2 de la T9R 4.ª: el hitFrom por el camino del juego (las de la revisión, con su mismo texto)
 ('hgj', 'E2: danar_jugador pasa g.pos y no g.previo', P, 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.previo);', 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.pos);', [PT]),
 ('hgm', 'E2: entre jugadores, previo = pos de ahora', P, '                previo: antes.get(a).copied().unwrap_or(pos_a),', '                previo: pos_a,', [PT]),
 ('hgd', 'sumar_herida no guarda golpe_desde', PA, '        self.golpe_desde = desde;\n', '', [PT]),
 ('hgp', 'el golpe del proyectil viene de su pos', P, '        previo: p.previo,\n        pos: p.pos,', '        previo: p.pos,\n        pos: p.pos,', [PT]),
 ('hgx', 'el golpe de la explosión viene del origen', P, '        previo: ex.pos,', '        previo: Vec3Fx::CERO,', [PT]),
 # E1 de la T9R 4.ª: Powerups_Update (las de la revisión, con su mismo texto)
 ('pwt', 'E1: Powerups_Update sin flag', PA, '                if todos || p.tiempo == 0 {', '                if p.tiempo == 0 {', [RE, L2, PT, JU, 'sim']),
 ('pwd', 'E1: Powerups_Update descuenta 2', PA, '            if p.tiempo >= 0 {\n                p.tiempo -= 1;', '            if p.tiempo >= 0 {\n                p.tiempo -= 2;', [RE, L2, PT, JU, 'sim']),
 ('pwr', 'E1: Powerups_Update con remove', PA, '                    self.jugadores[i].partida.potenciadores.swap_remove(k);', '                    self.jugadores[i].partida.potenciadores.remove(k);', [RE, L2, PT, JU, 'sim']),
 # El modo 0 de 63ee0eb (observación de la T9R 4.ª) y las del modo 1
 ('e0m', '63ee0eb solo en el modo 1', J, '            if matches!(m, modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA) {', '            if matches!(m, modo::APUNTAR_AUTOMATICA) {', [L2, JU]),
 ('e1c', 'girando sin el modo 1', J, '        if !gira_con_la_mira(m) {', '        if !gira_con_la_mira(m) || m == modo::APUNTAR_AUTOMATICA {', [L2]),
 ('e1g', '63ee0eb sin el giro de la vista', J, '        self.girando = g.wrapping_add(c.guinada).wrapping_add(mira) != 0;', '        self.girando = c.guinada.wrapping_add(mira) != 0;', [L2, JU]),
]
def run(tests, log):
    rc_total = []
    for t in tests:
        if t == 'sim':
            cmd = ['cargo', 'test', '--release', '-p', 'sim', '--lib', '--no-fail-fast']
        else:
            cmd = ['cargo', 'test', '--release', '-p', 'oraculo', '--test', t, '--no-fail-fast']
        r = subprocess.run(cmd, cwd=W, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        txt = r.stdout.decode('utf-8', 'replace')
        log.write('$ ' + ' '.join(cmd) + '\n' + txt + '\n')
        fallan = [l.split()[1] for l in txt.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        rc_total.append((t, r.returncode, fallan))
    return rc_total
res = open(os.path.join(OUT, 'resumen.txt'), 'a', encoding='utf-8')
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
    falla = any(rc != 0 for _, rc, _ in r)
    det = '; '.join(f'{t} rc {rc} {",".join(fl)}' for t, rc, fl in r)
    res.write(f'{mid} {"FALLA" if falla else "PASA"}: {que} [{det}]\n'); res.flush()
res.write('fin\n')
