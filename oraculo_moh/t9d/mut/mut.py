# mut.py: mutaciones del tercer REHAZ de T9 (t9d) en worktrees/T9D_mut (HEAD). Como las de
# la T9R 2.ª (t9r2/mut.py): aplica el cambio, corre enteros los archivos de prueba de los que depende, apunta si alguno
# falla y lo deshace. Uso: mut.py [id...]
import os, subprocess, sys
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
W = os.environ.get('MUT_W', B + r'\worktrees\T9D_mut')
OUT = B + r'\t9d\mut'
SOLO = set(sys.argv[1:])
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\t9c\target_mut'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; M = 'crates/sim/src/mundo.rs'; P = 'crates/sim/src/proyectil.rs'
PA = 'crates/sim/src/partida.rs'; GP = 'crates/game/src/partida.rs'; G = 'crates/sim/src/guion.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
MUT = [
 ('e1a', 'A5: girando sin el modo 1', J,
  'modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA',
  'modo::APUNTAR_TIRO | modo::TIRO | modo::AUTOMATICA', [L2]),
 ('l3y', 'L3: con la mira móvil se lee la guiñada', J, 'let g = if libre && m < modo::APUNTAR_PRECISION {',
  'let g = if false {', [JU, L2]),
 ('rga', 'Recogibles de entidad (game): sin ángulos', GP,
  '[d.rot[0], d.rot[1], d.rot[2]].map(|r| Angulo::de_unidades(i32::from(r))),\n                        crate::escenario::reaparece(s),',
  '[Angulo(0); 3],\n                        crate::escenario::reaparece(s),', [L2, RE]),
 ('rgb', 'Recogibles de entidad (guion): sin ángulos', G,
  'self.poner_recogible_entidad(esc, clase, d.pos, rot, reaparece)',
  'self.poner_recogible_entidad(esc, clase, d.pos, [crate::fijo::Angulo(0); 3], reaparece)', [L2, RE]),
 ('hfu', 'Golpe fuerte: umbral 0x6FFFF', P, 'pub(crate) const HERIDA_FUERTE: i32 = 0x5_FFFF;',
  'pub(crate) const HERIDA_FUERTE: i32 = 0x6_FFFF;', [PT]),
 ('hha', 'Fin de Player_Update: herida a 0 en vez de la mitad', PA, 'self.herida >>= 1;', 'self.herida = 0;', [PT]),
 ('dde', 'StartDeath: derribado solo a más de 150', J, '            if out[1] > 0 {', '            if out[1] > 150 {', [PT]),
 ('dwa', 'UpdateDead: sin la pared', J, '} else if c.pared && (k == banim::LANZADO_ATRAS',
  '} else if false && c.pared && (k == banim::LANZADO_ATRAS', [PT]),
 ('dso', 'UpdateDead: suena MUERE_1 en 0x30', J, 'banim::MUERE_1 if !c.sono && c.visto >= 0x31',
  'banim::MUERE_1 if !c.sono && c.visto >= 0x30', [PT]),
 ('msk', 'Vuelta antes: la máscara de antes (L3 sí, L2 y R2 no)', J,
  '            | accion::AGACHARSE\n            | accion::APUNTAR;', '            | accion::APUNTAR_LIBRE;', [PT, L2, 'sim']),
 ('raz', 'E1: el cuerpo no suma la raíz de sus fotogramas', J, '        if !nueva {\n            let raices',
  '        if false {\n            let raices', [PT]),
 ('rzv', 'E1: la raíz sin dar la vuelta al acabar', J, '                if frame > c.ultimo {\n                    frame = 0;\n                }',
  '', [PT]),
 ('ini', 'La espera de 300 desde la muerte y no desde Player_StartDeath', J,
  'Some(c) => self.muerte.saturating_sub(c.inicio),', 'Some(_) => self.muerte - 1,', [PT]),
 ('org', 'La vuelta antes con el comando de los mandos cambiados', M, 'j.reaparece_antes(&original)',
  'j.reaparece_antes(&c)', [PT, L2]),
 ('pup', 'Powerup_Update: la vida baja de 2 en 2', 'crates/sim/src/recogible.rs', '                *c = c.saturating_sub(1);',
  '                *c = c.saturating_sub(2);', [RE]),
 ('pu0', 'Powerup_Update: al llegar a 0 no lo coge', 'crates/sim/src/recogible.rs', '                *c = c.saturating_sub(1);',
  '                *c = c.saturating_sub(1).max(1);', [RE]),
 ('e1c', 'A5: girando sin el modo 1, en Jugador (no en gira_con_la_mira)', J, '        if !gira_con_la_mira(m) {',
  '        if !gira_con_la_mira(m) || m == modo::APUNTAR_AUTOMATICA {', [L2]),
 ('e1m', 'A5: el giro no cuenta lo que se mueve la mira', J, 'let mira = objetivo(self, m).wrapping_sub(antes);',
  'let mira = 0;', [L2]),
 ('hgd', 'Herida: no guarda de dónde venía el golpe', PA, '        self.golpe_desde = desde;\n', '', [PT]),
 ('hgp', 'Herida: el golpe del proyectil viene de su pos y no de prevPos', P, '        previo: p.previo,\n        pos: p.pos,',
  '        previo: p.pos,\n        pos: p.pos,', [PT]),
 ('hgx', 'Herida: el golpe de la explosión viene del origen', P, '        previo: ex.pos,', '        previo: Vec3Fx::CERO,', [PT]),
 ('blk', 'InitBlink: dura 0x4B0 y no 0x708', PA, '            Poder::Rebote | Poder::Transporte => 0x708,',
  '            Poder::Rebote => 0x708,', [RE, L2]),
 ('ach', 'InitAchilles: dura 0x708 y no 0x4B0', PA, '            Poder::Rebote | Poder::Transporte => 0x708,',
  '            Poder::Rebote | Poder::Transporte | Poder::Aquiles => 0x708,', [RE, L2]),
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
