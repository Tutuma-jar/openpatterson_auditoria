# act.py: pone al día las filas de T9 de funciones.csv tras el rehaz (resultado, prueba, commit, excepcion).
# No toca revisada_por ni revision_excepcion. Saca la lista de pruebas de los archivos de tools/oraculo/tests.
import csv, io, re, collections, sys
RV = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
T = 'C:/Proyectos/Open Patterson/openpatterson_rust/tools/oraculo/tests/'
ARCH = ['t9_level2p', 't9_jugador', 't9_recogibles', 't9_partida']

pruebas = collections.defaultdict(list)
for f in ARCH:
    s = open(T + f + '.rs', encoding='utf-8').read()
    for m in re.finditer(r'#\[test\]\s*fn (\w+)\(\)\s*\{(.*?)\n\}\n', s, re.S):
        for n in set(re.findall(r'llamadas\(\s*&?g,\s*"(\w+)"\)', m.group(2))):
            pruebas[n].append(f'tools/oraculo/tests/{f}.rs::{m.group(1)}')
    for m in re.finditer(r'on_touch!\(\s*(\w+),\s*"(\w+)"', s):
        pruebas[m.group(2)].append(f'tools/oraculo/tests/{f}.rs::{m.group(1)}')
# Llamadas que la prueba lee con otra función auxiliar: a mano.
EXTRA = {
    'Player_GetCtlMode': ['tools/oraculo/tests/t9_level2p.rs::player_get_ctl_mode'],
    'Player_Restart': ['tools/oraculo/tests/t9_level2p.rs::player_restart'],
    'Radar_Draw': ['tools/oraculo/tests/t9_level2p.rs::radar_draw'],
    'PlayerPitchCenter': ['tools/oraculo/tests/t9_level2p.rs::player_pitch_center'],
    'Player_SelectWeapon': ['tools/oraculo/tests/t9_level2p.rs::player_select_weapon'],
    'PlayerApplyOptions': ['tools/oraculo/tests/t9_jugador.rs::player_apply_options'],
    'PlayerBody_StartDeath': ['tools/oraculo/tests/t9_partida.rs::player_start_death'],
    'PlayerBody_UpdateDead': ['tools/oraculo/tests/t9_partida.rs::player_update_dead'],
    'Pose_Blend': ['tools/oraculo/tests/t9_jugador.rs::pose_blend'],
    'Pose_SlerpQuarter': ['tools/oraculo/tests/t9_jugador.rs::pose_slerp_quarter'],
    'PlayerAxis': ['tools/oraculo/tests/t9_jugador.rs::player_axis'],
    'PlayerAxisWith': ['tools/oraculo/tests/t9_jugador.rs::player_axis_with'],
    'PlayerAxisWithFlag': ['tools/oraculo/tests/t9_jugador.rs::player_axis_with_flag'],
}
for k, v in EXTRA.items():
    for p in v:
        if p not in pruebas[k]:
            pruebas[k].append(p)

ARREGLO = {
    'PlayerAxisWithFlag': '86013c8', 'PlayerApplyOptions': '74d79a2',
    'Pickup_Create': 'ade72af', 'SpawnEntityPickup': 'ade72af', 'Pickup_CreateForEntity': 'ade72af',
    'Powerup_UpdateFalling': 'ade72af',
    'CtlLoadSchemeAltered': 'c5ddc5c', 'CtlAxisSetStick': 'c5ddc5c', 'CtlDigitalSetButtons': 'c5ddc5c',
    'Player_OnDamage': '6f070db', 'Projectile_Create': '6f070db', 'Player_UpdateDead': '6f070db',
    'Player_StartDeath': '6f070db', 'PlayerBody_StartDeath': '6f070db', 'PlayerBody_UpdateDead': '6f070db',
    # de la primera ronda (0204125), ahora con prueba que falla sin el arreglo (E2)
    'Player_Restart': '0204125', 'Powerup_OnTouchHealth': '0204125',
}
SP = 'tools/oraculo/tests/t9_partida.rs (SIN_PRUEBA)'
MOTIVO = {
    'Player_CountHit': 'solo suma PlayerCtl.hits (player.c:3441), que nadie lee en LEVEL2P (level.h:2726); el port no guarda ese contador por jugador y pone las estadísticas a cero con varios jugadores',
    'Player_CountMelee': 'solo suma meleeCount y pone OBJ_HIT_COUNTED (player.c:3450); nadie lee el contador en LEVEL2P; el efecto de la marca en Obj_Hurt se compara en t9_partida.rs::obj_hurt',
    'Level_Respawn': 'solo llama a Player_Respawn con el jugador del bit LVL_RESPAWN_P1/P2 de g_LevelFlags (main_loop.c:577); el bit lo compara t9_partida.rs::player_update_dead y la vida nueva t9_partida.rs::player_respawn',
    'InitNewLife': 'borra los objetos y reinicia los sistemas (main_loop.c:396): una llamada es la RAM entera; lo que deja se compara en t9_partida.rs (decals_reset, reset_level_stats, player_new_life) y en t9_level2p.rs desde el paso 1',
    'inl_PadPressed': 'su única llamada (player.c:1077) mira el flanco de SELECT con g_PadButtons y g_PadPrevButtons, que la llamada no trae; en el port SELECT (el marcador) es de la aplicación',
    'Player_OnCollide': 'el onCollide del choque en Obj_Move (player.c:1372); el port lo hace dentro de Jugador::mover sin llamada propia; posición, velocidad y suelo se comparan paso a paso en t9_level2p.rs::partida_dos_jugadores',
    'Obj_CollideAll': 'la pasada de choques: cada pareja va por su onTouch y onDamage (obj_collide.c); se comparan en t9_partida.rs (player_on_damage, obj_hurt) y t9_jugador.rs::player_on_touch',
    'Ladder_Update': 'el onUpdate de la escalera solo llama a inl_LadderCheck con cada jugador (builtin.c:71), comparado en t9_partida.rs::inl_ladder_check',
    'Player_ClimbLadder': 'su entrada es el eje de andar del mando con su aceleración (player.c:2961), que la llamada no trae; los ejes se comparan en t9_jugador.rs y la subida paso a paso en t9_level2p.rs',
    'CreateCamerasAndPlayers': 'crea los objetos de las cámaras y los jugadores (load_scene.c:449: handles y ctl en el montón); lo que les pone Player_Init se compara en t9_level2p.rs::player_init y inl_SetupPlayer en t9_partida.rs::inl_setup_player',
    'Player_Create': 'crea el objeto del jugador (player.c:1836: handle y ctl en el montón); lo que le pone Player_Init se compara en t9_level2p.rs::player_init',
    'Level_InitSystems': 'arranque del nivel (main_loop.c:93), sin vuelta: una llamada es toda la carga; lo que deja se compara en t9_partida.rs (load_extra_obj_defs, obj_def_init_from_tsp, compartment_load_now) y en t9_level2p.rs paso a paso',
    'InitLevel': 'arranque del nivel (main_loop.c:553), sin vuelta: una llamada es toda la carga; su SetPushDir se compara en t9_jugador.rs::set_push_dir y lo demás en t9_level2p.rs paso a paso',
    'MainLoop': 'el bucle del nivel (main_loop.c:139): una llamada es toda la partida; cada paso se compara en t9_level2p.rs::partida_dos_jugadores',
    'Level_Run': 'el bucle del nivel (main_loop.c:881): una llamada es toda la partida; cada paso se compara en t9_level2p.rs::partida_dos_jugadores',
    'level2p_entry': 'la entrada del overlay (main_loop.c:943): una llamada es toda la partida; cada paso se compara en t9_level2p.rs::partida_dos_jugadores',
    'Pause_Update': 'el menú de pausa (main_loop.c:703): su única llamada guardada lo abre y solo cambia globales del menú; en el port la pausa es de la aplicación',
    'NearestPlayer': 'no tiene llamadores en src/level2p: su única llamada es la de Ai_InPlayerSights (src/level/ai_sight.c:122), que tampoco corre en LEVEL2P (0 llamadas); el nativo es clang -fno-inline, así que no hay llamadas en línea',
}
RESIDUO = {
    'Player_UpdateDead': 'en 5 de 11 vueltas el cuerpo lanzado llega a la pared o al suelo en otro paso que en el nativo y con él cambia cuándo puede volver (contadas como «vuelo» en la prueba; divergencia declarada «Los demás muertos se ven tumbados»)',
    'PlayerBody_UpdateDead': 'el cuerpo lanzado no sigue el mismo camino que en el nativo en 5 de 11 muertes (divergencia declarada «Los demás muertos se ven tumbados»)',
    'Radar_Draw': 'solo se compara el color de cada segmento del aro (oscuros y de salud); el resto del dibujo es P: el port no tiene OT ni pantalla partida',
    'Pose_SlerpQuarter': 'el port no tiene Player_PoseBody; la mezcla de assets::bsd::pose::slerp da el cuaternión opuesto con ±1 en la rama lineal de coseno negativo (divergencia anotada en «Los demás jugadores se ven con el modelo del primer enemigo»)',
    'Pose_Blend': 'como Pose_SlerpQuarter: en la rama lineal de coseno negativo el port da el cuaternión opuesto (la misma rotación) con ±1; la prueba lo cuenta',
    'Player_StartDeath': 'el tono al azar del grito (sound.c:269) no gasta el rand de la simulación (divergencia declarada «Dos generadores aleatorios»); la prueba lo cuenta',
}

raw = open(RV, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(raw)))
campos = list(csv.DictReader(io.StringIO(raw)).fieldnames)
cambios = collections.Counter()
sin = []
for x in filas:
    if x['tanda'] != 'T9':
        continue
    fn = x['funcion']
    rech = x['revision_excepcion'].startswith('rechazada')
    toca = rech or fn in ARREGLO or fn in EXTRA
    if not toca:
        continue
    pr = sorted(set(pruebas.get(fn, [])))
    if pr:
        viejas = [p for p in x['prueba'].split('; ') if p and not any(p.startswith(q.split('::')[0] + '::' + q.split('::')[1]) for q in pr)] if x['resultado'] else []
        x['prueba'] = '; '.join(pr + viejas)
        if fn in ARREGLO:
            x['resultado'] = 'arreglado'
            cs = [c for c in x['commit'].split('; ') if c]
            if ARREGLO[fn] not in cs:
                cs.append(ARREGLO[fn])
            x['commit'] = '; '.join(cs)
        elif not x['resultado']:
            x['resultado'] = 'igual'
        x['excepcion'] = RESIDUO.get(fn, '')
        cambios['prueba'] += 1
    elif fn in MOTIVO:
        x['resultado'] = ''
        x['prueba'] = ''
        x['excepcion'] = f'sin prueba por llamada: {MOTIVO[fn]} ({SP})' if fn != 'NearestPlayer' else f'sin ejecutar: {MOTIVO[fn]}'
        cambios['motivo'] += 1
    else:
        sin.append(fn)
# Player_Control: E1 (girando en los modos 0, 1, 7 y 8)
for x in filas:
    if x['tanda'] == 'T9' and x['funcion'] == 'Player_Control':
        x['prueba'] = ('tools/oraculo/tests/t9_level2p.rs::partida_dos_jugadores (spin.y en los modos 0, 1, 7 y 8, '
                       'con el ojo; ojo_12_1 y ojo_12_2 fallan sin 1a0bcbc)')
        if '1a0bcbc' not in x['commit']:
            x['commit'] += '; 1a0bcbc'
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in raw else '\n')
w.writeheader()
w.writerows(filas)
if '--escribe' in sys.argv:
    open(RV, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(dict(cambios), 'sin nada:', sin)
