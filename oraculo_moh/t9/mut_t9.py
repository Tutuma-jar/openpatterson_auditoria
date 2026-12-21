# Pruebas de T9 que fallan sin su arreglo (F*) y mutaciones (m*): cada entrada saca el worktree worktrees/t9 en un
# commit (HEAD de openpatterson_rust si no dice otro), copia archivos de otro commit si hace falta, cambia el código del
# juego y corre las pruebas que la deben detectar. Sale mut/<id>.log y una línea por entrada en mut/resumen.txt.
# Uso: mut_t9.py [ids...]
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t9'
T9 = os.path.dirname(os.path.abspath(__file__))
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9\target_w',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
J = 'crates/sim/src/jugador.rs'
P = 'crates/sim/src/proyectil.rs'
A = 'crates/sim/src/armas.rs'
G = 'crates/game/src/escenario.rs'
S = 'crates/sim/src/partida.rs'
O = 'crates/sim/src/objetos.rs'
T = 't9_level2p'
TEST9 = 'tools/oraculo/tests/t9_level2p.rs'
PD = ['partida_dos_jugadores']
LIMITES_VIEJO = ('    c[1] = c[1].wrapping_add(j.centro_limites);',
                 '    if j.altura != crate::jugador::ALTURA_AGACHADO {\n        c[1] = c[1].wrapping_add(CENTRO_DE_PIE as i16);\n    }')
# (id, función o arreglo, commit, [(archivo, de qué commit)], [(archivo, viejo, nuevo)], prueba, filtros)
M = [
 # Sin el arreglo: A1 en el commit de antes (b44f8b0) con la prueba de 0204125; los de 3e79537, quitándolos de HEAD.
 ('F1', 'A1 salud 32 (antes: b44f8b0)', 'b44f8b0', [(TEST9, '0204125')], [], T, ['player_init', 'powerup_init_health']),
 ('F2', 'A2 agachado a 150', None, [], [(G, '            sim::jugador::ALTURA_AGACHADO_PARTIDA\n', '            sim::jugador::ALTURA_AGACHADO\n'),
                                        (G, 'if nivel.id == "5_4" || nivel.partida {', 'if nivel.id == "5_4" {')], T, ['player_set_crouching']),
 ('F3', 'A4 altura del modelo del arma', None, [], [(J, '        if let Some(h) = self.armas.alto_nuevo.take() {\n            self.altura = if', '        if let Some(h) = self.armas.alto_nuevo.take().filter(|_| false) {\n            self.altura = if'),
                                                    (J, '            if std::mem::take(&mut self.reaparecido)\n                && let Some(h) = alto', '            if std::mem::take(&mut self.reaparecido)\n                && let Some(h) = alto.filter(|_| false)')], T, ['player_select_weapon'] + PD),
 ('F4', 'A4 boundLocal aparte de la altura', None, [], [(O,) + LIMITES_VIEJO], T, ['player_set_crouching']),
 ('F5', 'A5 spin.y solo en tiro', None, [], [(J, '        if !matches!(m, modo::TIRO | modo::AUTOMATICA) {\n            self.girando = false;', '        if false {\n            self.girando = false;')], T, PD),
 ('F6', 'A6 recta de la mira', None, [], [(P, ') * 8 / 5;', ') * 64 / 25;'), (P, '        cabeceo_camara(cabeceo) + ratan2(alto, zoom),', '        cabeceo.unidades() + ratan2(alto, zoom),'),
                                         (P, '((i64::from(c) * i64::from(zoom) * 16) << 4) as i32', '((i64::from(c) * i64::from(zoom) * 8) << 4) as i32')], T, PD),
 ('F7', 'A7 ctlMode antes del cambio de arma', None, [], [(J, '        self.controlar(e, c, escalera, modo);', '        self.controlar(e, c, escalera, self.modo(esc));')], T, PD),
 ('F8', 'A1 culatazo 8', None, [], [(A, '            p.dano = self.culatazo;\n            p.dano_base = self.culatazo;', '            p.dano = DANO_CULATAZO;\n            p.dano_base = DANO_CULATAZO;')], T, ['player_select_weapon']),
 # Mutaciones.
 ('m01', 'Player_Init', None, [], [(A, 'pub const VIDA_PARTIDA: i32 = 0x20_0000;', 'pub const VIDA_PARTIDA: i32 = 0x21_0000;')], T, ['player_init']),
 ('m02', 'Powerup_InitHealth', None, [], [(G, 'Efecto::Salud(sim::armas::VIDA_PARTIDA >> (8 - u32::from(k.param.min(8))))', 'Efecto::Salud(sim::armas::VIDA_PARTIDA >> (9 - u32::from(k.param.min(8))))')], T, ['powerup_init_health']),
 ('m03', 'Player_SetCrouching', None, [], [('crates/sim/src/jugador.rs', 'pub const ALTURA_AGACHADO_PARTIDA: i32 = 150;', 'pub const ALTURA_AGACHADO_PARTIDA: i32 = 151;')], T, ['player_set_crouching']),
 ('m04', 'Player_SetCrouching', None, [], [(G, 'if nivel.id == "5_4" || nivel.partida {', 'if nivel.id == "5_4" {')], T, ['player_set_crouching']),
 ('m05', 'Player_SetStanding', None, [], [(J, '        self.centro_limites = crate::objetos::CENTRO_DE_PIE as i16;', '        self.centro_limites = crate::objetos::CENTRO_DE_PIE as i16 + 1;')], T, ['player_set_standing']),
 ('m06', 'Player_SelectWeapon', None, [], [(A, '        self.alto_nuevo = Some(d.alto);', '        self.alto_nuevo = Some(d.alto + 1);')], T, ['player_select_weapon']),
 ('m07', 'Obj_UpdateBounds', None, [], [(O, '    c[1] = c[1].wrapping_add(j.centro_limites);', '    c[1] = c[1].wrapping_add(j.centro_limites + 1);')], T, ['player_set_crouching']),
 ('m08', 'Player_Control', None, [], [(J, '        if !matches!(m, modo::TIRO | modo::AUTOMATICA) {\n            self.girando = false;', '        if !matches!(m, modo::TIRO) {\n            self.girando = false;')], T, PD),
 ('m09', 'Player_UpdateAim', None, [], [(P, ') * 8 / 5;', ') * 7 / 5;')], T, PD),
 ('m10', 'Player_UpdateAim', None, [], [(P, '    let abajo = -(200 * rsin(a)) / rcos(a) + 2;', '    let abajo = -(200 * rsin(a)) / rcos(a) + 3;')], T, PD),
 ('m11', 'Player_UpdateAim', None, [], [(P, '((i64::from(c) * i64::from(zoom) * 16) << 4) as i32', '((i64::from(c) * i64::from(zoom) * 12) << 4) as i32')], T, PD),
 ('m12', 'Player_Update', None, [], [(J, 'let modo = self.modo_con(esc, self.en_suelo && mandos.apuntar);', 'let modo = self.modo_con(esc, self.armas.apuntando);')], T, PD),
 ('m13', 'Player_NextSlot', None, [], [(A, '            .find(|&i| self.municion[i] != -1)', '            .find(|&i| self.municion[i] > 0)')], T, ['player_next_slot']),
 ('m14', 'Obj_ApproxDistXZ', None, [], [(S, '    dx.wrapping_add(dz).wrapping_sub(dx.min(dz) >> 1)', '    dx.wrapping_add(dz).wrapping_sub(dx.min(dz) >> 2)')], T, ['obj_approx_dist_xz']),
 ('m15', 'Pickup_FindKind', None, [], [('crates/sim/src/recogible.rs', '            .position(|c| c.tipo == tipo)', '            .rposition(|c| c.tipo == tipo || c.modelo.is_none())')], T, ['pickup_find_kind']),
 ('m16', 'Match_ReadLimits', None, [], [(S, 'esc.partida.limites_tiempo[k]),', 'esc.partida.limites_tiempo[(k + 1) % 8]),')], T, ['match_read_limits']),
 ('m17', 'inl_Rival', None, [], [(S, '            .filter(|&k| k != i)\n            .min_by_key', '            .filter(|&k| k != i || k == 0)\n            .min_by_key')], T, ['inl_rival']),
 ('m18', 'Powerup_InitFreeze/Reverse/Random', None, [], [(S, '            Poder::Parado | Poder::Reves | Poder::Azar => 0x258,', '            Poder::Parado | Poder::Reves | Poder::Azar => 0x259,')], T, ['powerup_init_potenciadores']),
 ('m19', 'Powerup_InitFireRate/DamageUp/Slow/Force', None, [], [(S, '            _ => 0x4B0,', '            _ => 0x4B1,')], T, ['powerup_init_potenciadores']),
 ('m20', 'Powerup_InitRicochet', None, [], [(S, '            Poder::Rebote | Poder::Transporte => 0x708,', '            Poder::Rebote | Poder::Transporte => 0x709,')], T, ['powerup_init_potenciadores']),
 ('m21', 'Powerup_InitSwapAmmo', None, [], [(S, '            Poder::CambioMunicion => 0,', '            Poder::CambioMunicion => 1,')], T, ['powerup_init_potenciadores']),
 ('m23', 'Player_GetCtlMode', None, [], [(J, '            (false, Some(SUBFUSIL | THOMPSON | BAR)) => modo::AUTOMATICA,', '            (false, Some(SUBFUSIL | THOMPSON)) => modo::AUTOMATICA,')], T, PD),
 ('m24', 'Player_GetCtlMode', None, [], [(J, '            (false, Some(BAZOOKA | GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::PESADA,', '            (false, Some(BAZOOKA | SALUDO | GRANADA_ALEMANA)) => modo::PESADA,')], T, PD),
 ('m25', 'Player_SelectWeapon', None, [], [(A, 'pub const DANO_CULATAZO_PARTIDA: i32 = 0x8_0000;', 'pub const DANO_CULATAZO_PARTIDA: i32 = 0x9_0000;')], T, ['player_select_weapon']),
 ('m26', 'Player_GetCtlMode', None, [], [(J, '            (false, Some(SUBFUSIL | THOMPSON | BAR)) => modo::AUTOMATICA,', '            (false, Some(BAR)) => modo::AUTOMATICA,')], T, PD),
 ('m27', 'Player_UpdateAim', None, [], [(P, '    let abajo = -(200 * rsin(a)) / rcos(a) + 2;', '    let abajo = -(200 * rsin(a)) / rcos(a);')], T, PD),
 ('m28', 'Player_UpdateAim', None, [], [(P, '((i64::from(c) * i64::from(zoom) * 16) << 4) as i32', '((i64::from(c) * i64::from(zoom) * 8) << 4) as i32')], T, PD),
 ('m29', 'Player_GetCtlMode', None, [], [(J, '            (true, Some(PISTOLA | ESCOPETA | COLT | SILENCIADA | GARAND)) => modo::APUNTAR_TIRO,', '            (true, Some(PISTOLA | ESCOPETA | COLT | SILENCIADA | GARAND)) => modo::APUNTAR_AUTOMATICA,')], T, PD),
 ('m22', 'Powerup_Init* (parámetro)', None, [], [(G, '                    Some(p) => Efecto::Potenciador(p, k.param as u8),', '                    Some(p) => Efecto::Potenciador(p, k.param as u8 + 1),')], T, ['powerup_init_potenciadores']),
]
solo = set(sys.argv[1:])
os.makedirs(os.path.join(T9, 'mut'), exist_ok=True)
res = open(os.path.join(T9, 'mut', 'resumen.txt'), 'a', encoding='utf-8')
head = subprocess.run(['git', '-C', REPO, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
if not os.path.exists(W):
    subprocess.run(['git', '-C', REPO, 'worktree', 'add', '--detach', W, head, '-q'], check=True)
for mid, fun, commit, copias, cambios, prueba, filtros in M:
    if solo and mid not in solo:
        continue
    c = commit or head
    subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', c, '-q'], check=True)
    for f, de in copias:
        datos = subprocess.run(['git', '-C', REPO, 'show', de + ':' + f], capture_output=True).stdout
        open(os.path.join(W, f), 'wb').write(datos)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8', newline='').read()
        a2 = a if a in s else a.replace('\n', '\r\n')
        b2 = b if a in s else b.replace('\n', '\r\n')
        assert s.count(a2) == 1, (mid, f, s.count(a2))
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    r = subprocess.run(['cargo', 'test', '--release', '-j', '4', '-p', 'oraculo', '--test', prueba, '--'] + filtros,
                       cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = r.stdout + r.stderr
    open(os.path.join(T9, 'mut', mid + '.log'), 'w', encoding='utf-8').write(out)
    compila = 'error[' not in out
    panico = [l for l in out.splitlines() if 'panicked at' in l or l.strip().startswith('assertion') or 'left:' in l or 'right:' in l]
    estado = 'detectada' if (r.returncode != 0 and compila) else ('NO COMPILA' if not compila else 'NO DETECTADA')
    linea = '%s %s (%s) %s: %s' % (mid, fun, c, estado, ' / '.join(panico[:4])[:400])
    print(linea, flush=True)
    res.write(linea + '\n'); res.flush()
subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', head, '-q'], check=True)
