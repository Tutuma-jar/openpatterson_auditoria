# mut.py: mutaciones propias de la 4.ª T9R en worktrees/T9R4_mut (2d14da7). Cada una: aplica el cambio, corre enteros
# los archivos de prueba de los que debería depender y apunta si alguno falla; luego lo deshace.
import os, subprocess, sys
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
W = B + r'\worktrees\T9R4_mut'
OUT = B + r'\t9r4\mut'
SOLO = set(sys.argv[1:])
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\target_revision_mut'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; R = 'crates/sim/src/recogible.rs'; M = 'crates/sim/src/mundo.rs'
PA = 'crates/sim/src/partida.rs'; GE = 'crates/game/src/escenario.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
PY = 'crates/sim/src/proyectil.rs'
MUT = [
 # E1: Powerup_Update
 ('pup', 'E1: la vida baja de 2 en 2 (de T9R3)', R, '                *c = c.saturating_sub(1);', '                *c = c.saturating_sub(2);', [RE]),
 ('pe1', 'E1: lo coge al llegar a 1 en vez de a 0', R, '                if *c == 0 && !self.tomar(k) {', '                if *c <= 1 && !self.tomar(k) {', [RE]),
 ('pbo', 'E1: al llegar a 0 lo borra siempre (sin mirar si reaparece)', R,
  '                if *c == 0 && !self.tomar(k) {\n                    continue;\n                }',
  '                if *c == 0 {\n                    self.recogibles.remove(k);\n                    continue;\n                }', [RE]),
 # E2: Aquiles y Blink
 ('aqm', 'E2: Aquiles va al rival (malo)', PA, '            Poder::MenosDano\n                | Poder::Parado\n', '            Poder::MenosDano\n                | Poder::Aquiles\n                | Poder::Parado\n', [RE]),
 ('trm', 'E2: Blink (Transporte) va al rival (malo)', PA, '                | Poder::Lento\n                | Poder::Reves', '                | Poder::Lento\n                | Poder::Transporte\n                | Poder::Reves', [RE]),
 # E3: hitFrom
 ('hgd', 'E3: sumar_herida no guarda golpe_desde (de T9R3)', PA, '        self.golpe_desde = desde;\n', '', [PT]),
 ('hgj', 'E3: danar_jugador pasa g.pos y no g.previo', PY, 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.previo);', 'j.partida.sumar_herida(antes.wrapping_sub(j.vida), g.pos);', [PT]),
 ('hgm', 'E3: entre jugadores, previo = pos de ahora y no la del principio del paso', PY, '                previo: antes.get(a).copied().unwrap_or(pos_a),', '                previo: pos_a,', [PT]),
 # E4 y 63ee0eb
 ('e1c', 'E4: girando sin el modo 1, en Jugador (de T9R3)', J, '        if !gira_con_la_mira(m) {', '        if !gira_con_la_mira(m) || m == modo::APUNTAR_AUTOMATICA {', [L2]),
 ('e0m', '63ee0eb: el desvío de la mira solo en el modo 1 (no en el 0)', J, '            if matches!(m, modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA) {', '            if matches!(m, modo::APUNTAR_AUTOMATICA) {', [L2, JU]),
 ('e1p', '63ee0eb: el antes con el modo de ahora y no el previo', J, '        let antes = objetivo(self, self.modo_previo);', '        let antes = objetivo(self, m);', [L2, JU]),
 ('e1o', '63ee0eb: o en vez de suma (sin que se anulen)', J, '        self.girando = g.wrapping_add(c.guinada).wrapping_add(mira) != 0;', '        self.girando = g != 0 || c.guinada != 0 || mira != 0;', [L2, JU]),
 ('e1g', '63ee0eb: sin el giro de la vista', J, '        self.girando = g.wrapping_add(c.guinada).wrapping_add(mira) != 0;', '        self.girando = c.guinada.wrapping_add(mira) != 0;', [L2, JU]),
 # Muestra: Powerups_Update e inl_SetupPlayer
 ('pwt', 'Muestra: Powerups_Update sin flag (no quita todos)', PA, '                if todos || p.tiempo == 0 {', '                if p.tiempo == 0 {', [RE, L2, PT, JU, 'sim']),
 ('pwd', 'Muestra: Powerups_Update descuenta 2', PA, '            if p.tiempo >= 0 {\n                p.tiempo -= 1;', '            if p.tiempo >= 0 {\n                p.tiempo -= 2;', [RE, L2, PT, JU, 'sim']),
 ('pwr', 'Muestra: Powerups_Update con remove (sin el último al hueco)', PA, '                    self.jugadores[i].partida.potenciadores.swap_remove(k);', '                    self.jugadores[i].partida.potenciadores.remove(k);', [RE, L2, PT, JU, 'sim']),
 ('rsp', 'Muestra: inl_SetupPlayer sin el margen de la mira de 2P (mundo.rs)', M, '                j.rango_mira = crate::jugador::RANGO_MIRA_2P;\n', '', [PT, L2, JU]),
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
