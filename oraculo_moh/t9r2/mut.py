# mut.py: mutaciones propias de la 2.ª T9R en worktrees/T9R2_mut (3800f0a). Cada una: aplica el cambio, corre las
# pruebas de las que debería depender (enteras, no una sola función) y apunta si alguna falla; luego deshace.
import os, subprocess, sys
B = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
W = B + r'\worktrees\T9R2_mut'
OUT = B + r'\t9r2\mut'
SOLO = set(sys.argv[1:])
env = dict(os.environ)
env['CARGO_TARGET_DIR'] = B + r'\target_revision_mut'
env['OPENPATTERSON_DISC'] = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
env['ORACULO_VECTORES'] = B + r'\vectores_t9'
J = 'crates/sim/src/jugador.rs'; R = 'crates/sim/src/recogible.rs'; M = 'crates/sim/src/mundo.rs'
H = 'crates/app/src/hud.rs'; P = 'crates/sim/src/proyectil.rs'; PA = 'crates/sim/src/partida.rs'
GP = 'crates/game/src/partida.rs'; G = 'crates/sim/src/guion.rs'
L2, JU, RE, PT = 't9_level2p', 't9_jugador', 't9_recogibles', 't9_partida'
MUT = [
 ('e1a', 'A5: girando sin el modo 1 (APUNTAR_AUTOMATICA)', J,
  'modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA',
  'modo::APUNTAR_TIRO | modo::TIRO | modo::AUTOMATICA', [L2]),
 ('e1b', 'A5: girando sin el modo 0 (APUNTAR_TIRO)', J,
  'modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA',
  'modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA', [L2]),
 ('rad', 'Radar: quedan con vida_max+1', H, '* 32 / (vida_max >> 16).max(1)) as usize;',
  '* 32 / ((vida_max >> 16) + 1)) as usize;', [L2]),
 ('gcm', 'GetCtlMode: el Garand apuntando, a APUNTAR_AUTOMATICA', J,
  '(true, Some(PISTOLA | ESCOPETA | COLT | SILENCIADA | GARAND)) => modo::APUNTAR_TIRO,',
  '(true, Some(PISTOLA | ESCOPETA | COLT | SILENCIADA)) => modo::APUNTAR_TIRO,\n            (true, Some(GARAND)) => modo::APUNTAR_AUTOMATICA,', [L2]),
 ('l3y', 'L3: con la mira móvil se lee la guiñada', J, 'let g = if libre && m < modo::APUNTAR_PRECISION {',
  'let g = if false {', [JU, L2]),
 ('l3p', 'L3: en los modos fijos se lee el cabeceo', J, 'let mut p = if libre {\n',
  'let mut p = if libre && m < modo::APUNTAR_PRECISION {\n', [JU, L2]),
 ('kdn', 'Trucos: el de daño sigue en la partida', M,
  '                j.truco_dano |= c.acciones & accion::TRUCO_DANO != 0;\n            }\n',
  '            }\n            j.truco_dano |= c.acciones & accion::TRUCO_DANO != 0;\n', [JU, 'sim']),
 ('rga', 'Recogibles de entidad (game): sin ángulos', GP,
  '[d.pos[0], d.pos[1], d.pos[2]],\n                        [d.rot[0], d.rot[1], d.rot[2]].map(|r| Angulo::de_unidades(i32::from(r))),',
  '[d.pos[0], d.pos[1], d.pos[2]],\n                        [Angulo(0); 3],', [RE, L2]),
 ('rgb', 'Recogibles de entidad (guion): sin ángulos', G,
  'self.poner_recogible_entidad(esc, clase, d.pos, rot, reaparece)',
  'self.poner_recogible_entidad(esc, clase, d.pos, [crate::fijo::Angulo(0); 3], reaparece)', [RE, L2]),
 ('rps', 'Recogibles de entidad: se quedan a 6 del suelo (sin Obj_PlaceAtEntity)', R,
  '        r.pos = Vec3Fx::de_unidades(pos);\n', '', [RE, L2]),
 ('azl', 'Azar: los botones del cabeceo según su stick', PA,
  'botones: [cruceta(andar), de_lado, cruceta(andar), cruceta(giro)],',
  'botones: [cruceta(andar), de_lado, cruceta(cabeceo), cruceta(giro)],', [RE, 'sim']),
 ('az1', 'Azar: de lado con el stick 1, la cruceta', PA, '            _ => [boton::L1, boton::R1],',
  '            0 => [boton::L1, boton::R1],\n            _ => [boton::ARRIBA, boton::ABAJO],', [RE, 'sim']),
 ('azo', 'Azar: inv antes que flip', PA,
  'let flip = rand.rand() & 1 != 0;\n        let inv = rand.rand() & 1 != 0;',
  'let inv = rand.rand() & 1 != 0;\n        let flip = rand.rand() & 1 != 0;', [RE, 'sim']),
 ('xsh', 'Explosión: mitad cada 64', P, 'let d = crate::jugador::distancia_xz(pos, centro) >> 7;',
  'let d = crate::jugador::distancia_xz(pos, centro) >> 6;', [PT]),
 ('xbj', 'Explosión: baja 0x100000', P, 'const BAJA_EXPLOSION_2P: i32 = 0x10_9555;',
  'const BAJA_EXPLOSION_2P: i32 = 0x10_0000;', [PT]),
 ('gr2', 'Granada 2P: 0x8000', P, 'pub const DANO_GRANADA_2P: i32 = 0x4000;', 'pub const DANO_GRANADA_2P: i32 = 0x8000;', [PT]),
 ('co2', 'Cohete 2P: 0x80000', P, 'pub const DANO_COHETE_2P: i32 = 0x4_0000;', 'pub const DANO_COHETE_2P: i32 = 0x8_0000;', [PT]),
 ('hfu', 'Golpe fuerte: umbral 0x6FFFF', P, 'const HERIDA_FUERTE: i32 = 0x5_FFFF;', 'const HERIDA_FUERTE: i32 = 0x6_FFFF;', [PT]),
 ('dfr', 'StartDeath: delante al revés', J, 'let delante = out[2] > 0;', 'let delante = out[2] < 0;', [PT]),
 ('dde', 'StartDeath: derribado solo a más de 150', J, '            if out[1] > 0 {', '            if out[1] > 150 {', [PT]),
 ('dim', 'StartDeath: impulso 800', J, 'let d = 1000 - distancia_v(out).min(1000);', 'let d = 800 - distancia_v(out).min(800);', [PT]),
 ('dwa', 'UpdateDead: sin la pared', J, '} else if c.pared && (k == banim::LANZADO_ATRAS', '} else if false && c.pared && (k == banim::LANZADO_ATRAS', [PT]),
 ('dso', 'UpdateDead: suena MUERE_1 en 0x30', J, 'banim::MUERE_1 if !c.sono && c.visto >= 0x31', 'banim::MUERE_1 if !c.sono && c.visto >= 0x30', [PT]),
 ('hha', 'Fin de Player_Update: herida a 0 en vez de la mitad', M, 'j.partida.herida >>= 1;', 'j.partida.herida = 0;', [PT]),
 ('msk', 'Vuelta antes: la máscara 0xF0FF del C (L2 y R2 sí, L3 no)', J,
  '            | accion::USAR\n            | accion::APUNTAR_LIBRE;',
  '            | accion::USAR\n            | accion::AGACHARSE\n            | accion::APUNTAR;', [PT, L2]),
('o01', 'E2/s01: tope de OnTouchHealth una unidad por debajo de vida_max', R,
  'j.vida = j.vida.saturating_add(s).min(j.vida_max);', 'j.vida = j.vida.saturating_add(s).min(j.vida_max - 0x1_0000);', [RE]),
 ('o02', 'E2/s02: al reaparecer, el culatazo una unidad más', J,
  '        self.armas.culatazo = culatazo;\n', '        self.armas.culatazo = culatazo + 0x1_0000;\n', [L2]),
 ('o03', 'E2/s03: al reaparecer, la altura del arma más 1', J,
  '            && let Some(h) = alto\n        {\n            self.altura = h;', '            && let Some(h) = alto\n        {\n            self.altura = h + 1;', [L2]),
 ('o05', 'E2/s05: agachado, al cambiar de arma, la altura agachado más 1', J,
  'esc.altura_agachado\n            } else {\n                h\n            };', 'esc.altura_agachado + 1\n            } else {\n                h\n            };', [L2]),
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
