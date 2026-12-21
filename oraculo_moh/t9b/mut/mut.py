# mut.py WORKTREE SALIDA [id ...]: cada mutación del REHAZ de T9 en el worktree (un checkout del commit final), con
# su prueba; apunta si la prueba falla (lo que tiene que pasar) y deshace el cambio. Registros en SALIDA/<id>.log y
# el resumen en SALIDA/resumen.txt. Los vectores y el disco salen del entorno (t9b/env.sh); el target, t9b/target_mut.
import os, subprocess, sys

W, OUT = sys.argv[1], sys.argv[2]
SOLO = set(sys.argv[3:])
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
os.makedirs(OUT, exist_ok=True)
T9 = V + r'\vectores_t9'

J = 'crates/sim/src/jugador.rs'
R = 'crates/sim/src/recogible.rs'
M = 'crates/sim/src/mundo.rs'
H = 'crates/app/src/hud.rs'
P = 'crates/sim/src/proyectil.rs'


def t9(prueba):
    return (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_level2p', prueba], T9)


# (id, qué es, archivo, texto, cambio, prueba)
MUT = [
    ('s01', 'A1: tope de OnTouchHealth con VIDA_MAX de LEVEL', R,
     'j.vida = j.vida.saturating_add(s).min(j.vida_max);',
     'j.vida = j.vida.saturating_add(s).min(crate::armas::VIDA_MAX);',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_recogibles', 'powerup_on_touch_health'], T9)),
    ('s01b', 'A1: OnTouchHealth recoge también con la salud llena', R,
     'if j.vida == j.vida_max {', 'if false {',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_recogibles', 'powerup_on_touch_health'], T9)),
    ('s02', 'A1: al reaparecer, el culatazo de LEVEL', J,
     '        self.armas.culatazo = culatazo;\n', '',
     t9('player_restart')),
    ('s03', 'A4: al reaparecer no toma la altura del arma', J,
     '            && let Some(h) = alto\n        {\n            self.altura = h;',
     '            && let Some(h) = alto\n        {\n            let _ = h;',
     t9('player_restart')),
    ('s05', 'A4: agachado también toma la altura del modelo', J,
     'self.altura = if self.agachado {\n                esc.altura_agachado\n            } else {\n                h\n            };',
     'self.altura = h;',
     t9('player_select_weapon')),
    ('s14', 'GetCtlMode: la BAR apuntando, a APUNTAR_TIRO', J,
     '(true, Some(SUBFUSIL | THOMPSON | BAR)) => modo::APUNTAR_AUTOMATICA,',
     '(true, Some(SUBFUSIL | THOMPSON)) => modo::APUNTAR_AUTOMATICA,\n            (true, Some(BAR)) => modo::APUNTAR_TIRO,',
     t9('player_get_ctl_mode')),
    ('m23', 'GetCtlMode: granada apuntando, a PESADA', J,
     '(true, Some(GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::APUNTAR_LANZAR,',
     '(true, Some(GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::PESADA,',
     t9('player_get_ctl_mode')),
    ('m24', 'GetCtlMode: bazuca apuntando, a APUNTAR_LANZAR', J,
     '(true, Some(BAZOOKA)) => modo::APUNTAR_COHETE,',
     '(true, Some(BAZOOKA)) => modo::APUNTAR_LANZAR,',
     t9('player_get_ctl_mode')),
    ('m26', 'GetCtlMode: bazuca sin apuntar, a TIRO', J,
     '(false, Some(BAZOOKA | GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::PESADA,',
     '(false, Some(GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::PESADA,',
     t9('player_get_ctl_mode')),
    ('s16', 'A5: girando solo en los modos 7 y 8 (como T9)', J,
     'modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA',
     'modo::TIRO | modo::AUTOMATICA',
     t9('partida_dos_jugadores')),
    ('r01', 'Radar: el anillo con la salud llena de LEVEL (128)', H,
     '* 32 / (vida_max >> 16).max(1)) as usize;', '* 32 / 128) as usize;',
     t9('radar_draw')),
    ('r02', 'Radar: sin segmentos oscuros', H,
     '*c = if i < 32usize.saturating_sub(quedan) {', '*c = if i > 32 {',
     t9('radar_draw')),
    ('p01', 'PlayerPitchCenter: sin el redondeo', J,
     '        (p * 3 + 1) >> 2\n    } else {\n        (p * 7 + 1) >> 3', '        (p * 3) >> 2\n    } else {\n        (p * 7 + 1) >> 3',
     t9('player_pitch_center')),
    ('k01', 'Trucos de LEVEL también en la partida', M,
     'if !self.partida.activa {\n                j.truco_salto', 'if true {\n                j.truco_salto',
     (['cargo', 'test', '--release', '-p', 'sim', '--lib', 'en_la_partida_no_hay_trucos'], T9)),
    ('f01', 'L3 mantenido: se vuelven a leer la guiñada y el cabeceo', J,
     'let libre = c.tiene(accion::APUNTAR_LIBRE);', 'let libre = c.tiene(accion::APUNTAR_LIBRE) && false;',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_jugador', 'player_axis_with_flag'], T9)),
    ('c01', 'Recogibles del paso 0: buscan el suelo como los demás', R,
     'let suelo = if self.paso == 0 {', 'let suelo = if false {',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_recogibles', 'pickup_create'], T9)),
    ('x01', 'Explosión de la partida sin partir por la distancia', P,
     'dano >>= (d & 31) as u32;', 'let _ = d;',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'player_on_damage_explosion'], T9)),
    ('x02', 'Granada de la partida con el daño de LEVEL', P,
     'pub const DANO_GRANADA_2P: i32 = 0x4000;', 'pub const DANO_GRANADA_2P: i32 = 0xA_0000;',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'projectile_create'], T9)),
    ('x03', 'Volver antes: la cruceta no cuenta', J,
     '(acciones & BOTONES != 0 || cruceta);', '(acciones & BOTONES != 0 || cruceta && false);',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'player_update_dead'], T9)),
    ('x03b', 'Volver antes sin esperar a que acabe la animación del cuerpo', J,
     'return self.muerte > 1 && k.acabada_antes && (', 'return self.muerte > 1 && (',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'player_update_dead'], T9)),
    ('x04b', 'Muerte de pie sin gastar el rand (siempre MUERE_1)', J,
     'match rand.rand() & 0x1F {', 'match 0u32 & 0x1F {',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'player_start_death'], T9)),
    ('x04', 'Muerte de pie: otra caída por el azar', J,
     '                0..=9 | 30 => banim::MUERE_1,', '                0..=9 | 30 => banim::MUERE_2,',
     (['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't9_partida', 'player_start_death'], T9)),
]

env = dict(os.environ)
env['CARGO_TARGET_DIR'] = V + r'\t9b\target_mut'
res = []
for (i, que, f, a, b, (cmd, vec)) in MUT:
    if SOLO and i not in SOLO:
        continue
    p = os.path.join(W, f)
    s = open(p, encoding='utf-8', newline='').read()
    a2, b2 = a, b
    if '\r\n' in s:
        a2, b2 = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    n = s.count(a2)
    if n != 1:
        res.append(f'{i} NO SE APLICA ({n} veces): {que}')
        continue
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    try:
        env['ORACULO_VECTORES'] = vec
        r = subprocess.run(cmd, cwd=W, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
        open(os.path.join(OUT, i + '.log'), 'w', encoding='utf-8').write(r.stdout + r.stderr)
        compila = 'error[' not in r.stderr and 'could not compile' not in r.stderr
        estado = ('FALLA (bien)' if r.returncode != 0 and compila else
                  'NO COMPILA' if not compila else 'PASA (mal)')
        res.append(f'{i} {estado}: {que} — {" ".join(cmd[2:])}')
    finally:
        open(p, 'w', encoding='utf-8', newline='').write(s)
    print(res[-1], flush=True)
open(os.path.join(OUT, 'resumen.txt'), 'w', encoding='utf-8').write('\n'.join(res) + '\n')
