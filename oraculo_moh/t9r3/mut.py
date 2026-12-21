# mut.py: mutaciones propias de la 3.ª T9R en worktrees/T9R3_mut (4f79cff). Cada una: aplica el cambio, corre enteros
# los archivos de prueba de los que debería depender y apunta si alguno falla; luego lo deshace.
import os, subprocess, sys
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
W = B + r'\worktrees\T9R3_mut'
OUT = B + r'\t9r3\mut'
SOLO = set(sys.argv[1:])
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\target_revision_mut'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; R = 'crates/sim/src/recogible.rs'; M = 'crates/sim/src/mundo.rs'
PA = 'crates/sim/src/partida.rs'; GE = 'crates/game/src/escenario.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
MUT = [
 # E1: la raíz del cuerpo
 ('ry0', 'E1: la raíz sin su y', J, '                self.mov.y += Fx(i32::from(r[1]) << 11);\n', '', [PT]),
 ('r12', 'E1: la x de la raíz << 12', J, 'self.mov.x += Fx(i32::from(r[0]) << 11);', 'self.mov.x += Fx(i32::from(r[0]) << 12);', [PT]),
 ('rnu', 'E1: también se suma la raíz al cambiar de animación', J, '        if !nueva {\n            let raices', '        if true {\n            let raices', [PT]),
 ('rfr', 'E1: la raíz del fotograma de antes (sin la vuelta)', J,
  '            while frame < c.visto {\n                frame += 1;\n                sumar(frame);\n            }',
  '            while frame < c.visto {\n                sumar(frame);\n                frame += 1;\n            }', [PT]),
 ('rzx', 'E1: la raíz con la x y la z cambiadas', J,
  'self.mov.x += Fx(i32::from(r[0]) << 11);', 'self.mov.x += Fx(i32::from(r[2]) << 11);', [PT]),
 ('rzv', 'E1: la raíz sin dar la vuelta (la de T9; en release el i32 da la vuelta solo)', J,
  '                if frame > c.ultimo {\n                    frame = 0;\n                }\n', '', [PT]),
 ('rzl', 'E1: sin el bucle de la vuelta (no suma nada al volver a empezar)', J, '            while c.visto < frame {', '            while false && c.visto < frame {', [PT]),
 ('rzs', 'E1: al dar la vuelta no suma el fotograma 0', J,
  '                if frame > c.ultimo {\n                    frame = 0;\n                }\n                sumar(frame);',
  '                if frame > c.ultimo {\n                    frame = 0;\n                    continue;\n                }\n                sumar(frame);', [PT]),
 ('org', 'La vuelta antes con el comando de los mandos cambiados (la de T9)', M, 'j.reaparece_antes(&original)', 'j.reaparece_antes(&c)', [PT, L2]),
 ('pup', 'Powerup_Update: la vida baja de 2 en 2', R, '                *c = c.saturating_sub(1);', '                *c = c.saturating_sub(2);', [RE]),
 ('e1c', 'A5: girando sin el modo 1, en Jugador (no en gira_con_la_mira)', J, '        if !gira_con_la_mira(m) {', '        if !gira_con_la_mira(m) || m == modo::APUNTAR_AUTOMATICA {', [L2]),
 # La espera de 300
 ('gt3', 'Espera: más de 300 pasos en vez de 300', J, 'if pasados >= ESPERA_REAPARECER &&', 'if pasados > ESPERA_REAPARECER &&', [PT]),
 ('in1', 'Espera: inicio un paso después', J, '            inicio: self.muerte,\n', '            inicio: self.muerte + 1,\n', [PT]),
 # E2: la máscara
 ('ml2', 'Máscara: sin L2', J, '            | accion::AGACHARSE\n            | accion::APUNTAR;', '            | accion::APUNTAR;', [PT, 'sim']),
 ('mr2', 'Máscara: sin R2', J, '            | accion::AGACHARSE\n            | accion::APUNTAR;', '            | accion::AGACHARSE;', [PT, 'sim']),
 ('ml3', 'Máscara: con L3', J, '            | accion::AGACHARSE\n            | accion::APUNTAR;', '            | accion::AGACHARSE\n            | accion::APUNTAR\n            | accion::APUNTAR_LIBRE;', [PT, 'sim']),
 ('msa', 'Máscara: sin triángulo', J, '            | accion::SALTAR\n            | accion::ENFUNDAR\n            | accion::USAR\n            | accion::AGACHARSE',
  '            | accion::ENFUNDAR\n            | accion::USAR\n            | accion::AGACHARSE', [PT, 'sim']),
 ('x03', 'Vuelta antes: la cruceta no cuenta (de T9_2)', J, '(acciones & BOTONES != 0 || cruceta);', '(acciones & BOTONES != 0 || cruceta && false);', [PT]),
 ('x04', 'Muerte de pie: 0-9 y 30 a MUERE_2 (de T9_2)', J, '                0..=9 | 30 => banim::MUERE_1,', '                0..=9 | 30 => banim::MUERE_2,', [PT]),
 # E3
 ('gir', 'spin.y: también en el modo 2', J, '        modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA\n    )',
  '        modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::APUNTAR_PRECISION | modo::TIRO | modo::AUTOMATICA\n    )', [L2]),
 ('hgd', 'Herida: no guarda de dónde venía el golpe', PA, '        self.golpe_desde = desde;\n', '', [PT]),
 ('grl', 'golpe_relativo: el pecho a 0x64 en vez de 0x96', J, '.wrapping_sub(0x96_0000)', '.wrapping_sub(0x64_0000)', [PT]),
 # E4
 ('sdr', 'Drop: la munición al dueño y no al que lo toca', R, 'self.dar_municion(esc, i, usize::from(ranura), n);', 'self.dar_municion(esc, a, usize::from(ranura), n);', [RE]),
 ('sda', 'Drop: se anuncia al que lo toca y no al dueño', R,
  '                    self.dar_municion(esc, i, usize::from(ranura), n);\n                }\n                self.anunciar(esc, a, clase, false);',
  '                    self.dar_municion(esc, i, usize::from(ranura), n);\n                }\n                self.anunciar(esc, i, clase, false);', [RE]),
 ('swc', 'SwapAmmo: el cargador menor para el que lo coge', R, 'if x.cargador[r] < y.cargador[r] {', 'if x.cargador[r] > y.cargador[r] {', [RE]),
 ('swm', 'SwapAmmo: la reserva sin cambiar', R, '            if x.municion[r] < y.municion[r] {', '            if false && x.municion[r] < y.municion[r] {', [RE]),
 ('swh', 'SwapAmmo: no guarda el arma', R, '                w.guardar(&esc.armas);', '                let _ = &esc.armas;', [RE]),
 ('mpa', 'Freeze: va al dueño y no al rival', PA, '            Poder::MenosDano\n                | Poder::Parado\n', '            Poder::MenosDano\n', [RE]),
 ('mle', 'Slow: va al dueño y no al rival', PA, '                | Poder::Lento\n                | Poder::Reves', '                | Poder::Reves', [RE]),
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
