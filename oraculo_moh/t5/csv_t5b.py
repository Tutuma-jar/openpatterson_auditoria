# REHAZ T5: rellena las 90 filas de la tanda (ejecucion, resultado, prueba, commit, excepcion) y, en las filas que
# cambian respecto al CSV de antes, deja vacíos revisada_por y revision_excepcion. Uso: python csv_t5b.py <t5.log> [csv]
import csv, json, re, sys
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5/'
P = sys.argv[2] if len(sys.argv) > 2 else 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
cmp = {m.group(1): int(m.group(2)) for m in re.finditer(r'(\w+): (\d+) llamadas comparadas', log)}
sal = {m.group(1): m.group(2) for m in re.finditer(r'(\w+): \d+ llamadas comparadas; saltadas (\{.*\})', log)}
cov = json.load(open(B + 'cobertura_t5.json'))
ad = json.load(open(B + 'antes_de_diferir.json'))
primera, llam = ad['primera'], ad['llamadas']
T5 = 'tools/oraculo/tests/t5_m03.rs::'
NIV = 22


def ejecucion(fn):
    d = {k: v for k, v in cov.get(fn, {}).items() if v[0] > 0}
    if not d:
        return 'ninguna llamada en los 22 niveles ni en las 6 grabaciones de más'
    niv = {k: v for k, v in d.items() if k.startswith('nivel_')}
    otras = {k: v for k, v in d.items() if not k.startswith('nivel_')}
    partes = []
    if niv:
        k, v = max(niv.items(), key=lambda kv: kv[1][0])
        tot = sum(x[0] for x in niv.values())
        partes.append(f'{k}: {v[0]} llamadas, primera en el paso {v[1]} ({tot} en {len(niv)} niveles)')
    if otras:
        partes.append(', '.join(f'{k}: {v[0]}' for k, v in sorted(otras.items())))
    return '; '.join(partes)


def antes(fn):
    d = llam.get(fn, {})
    return sum(v[1] for v in d.values()), sum(1 for v in d.values() if v[1] > 0)


def replay(fn, que):
    n, g = antes(fn)
    return (f'replay oraculo (grabaciones/oraculo, 28 grabaciones): {que}; {n} llamadas del nativo antes de la '
            f'primera diferencia de un soldado, un perro o el jugador en su grabación ({g} grabaciones)')


def despues(fn):
    d = {k: v for k, v in cov.get(fn, {}).items() if v[0] > 0}
    xs = sorted(d.items(), key=lambda kv: -kv[1][0])[:4]
    t = '; '.join(f'{k}: {v[0]} desde el paso {v[1]}, soldado distinto desde el {primera.get(k)}' for k, v in xs)
    return (f'solo corre en las grabaciones después de la primera diferencia del soldado o del jugador ({t}): sin '
            'comparación válida en replay oraculo')


SIN = 'sin ejecutar: ninguna llamada en las 28 corridas del nativo (22 niveles y 6 grabaciones de más)'


def prueba(t, fn, extra=''):
    s = f'{T5}{t} ({cmp[fn]} llamadas comparadas)'
    return s + (f' ({extra})' if extra else '')


V = 'de3c003, 75124a2'          # funciones a la vista y primeras pruebas
DAN = '16f3853, 1889a0f'        # golpe cuerpo a cuerpo y pruebas de daño, disparo y acoples
CTL = '1c07b42'                 # vectores con el ctl
MAT = '40d6664'                 # cuadrante, sonda y toque con la matriz
C = {}
# --- V con prueba ---
C['Obj_QuadrantOf'] = ('igual', prueba('obj_quadrant_of', 'Obj_QuadrantOf',
    'EntornoDelPersonaje con el cuerpo del nativo; el lado con la matriz obj->m (40d6664: en las 59 llamadas obj->rot '
    'y obj->m dan el mismo giro, ningún dato del nativo distingue el cambio)'), V + ', ' + MAT, '')
C['Angle_Wrap'] = ('igual', prueba('angle_wrap', 'Angle_Wrap', 'enemigo::envolver') + '; además ' +
                   replay('Angle_Wrap', 'rot de soldados'), V, '')
C['Abs'] = ('igual', prueba('abs', 'Abs', 'a través de enemigo::aprox, que es su única llamadora'), V, '')
C['Vec_ApproxLen'] = ('igual', prueba('vec_approx_len', 'Vec_ApproxLen', 'enemigo::aprox'), V, '')
C['Ai_SetScenePoint'] = ('igual', prueba('ai_set_scene_point', 'Ai_SetScenePoint',
    'EntornoDelPersonaje::fijar_punto: aproximación, destino y punto ocupado'), V, '')
C['Obj_ProbeMove'] = ('igual', prueba('obj_probe_move', 'Obj_ProbeMove',
    'EntornoDelPersonaje::probar; la sonda gira con obj->m desde 40d6664, sin dato del nativo que lo distinga'),
    V + ', ' + MAT, '')
C['DustPuffs_Update'] = ('igual', prueba('dust_puffs_update', 'DustPuffs_Update', 'Cuerpo::paso_polvo'), V, '')
C['Obj_DistXZ'] = ('arreglado', prueba('obj_dist_xz', 'Obj_DistXZ',
    'enemigo::distancia_xz, jugador::distancia_xz y proyectil::distancia_a_explosion según quién llama') +
    '. Player_OnDamage (player.c:1334) resta las posiciones en 16.16 antes de desplazar (enemy_attach.c:13-24); el '
    'port restaba en unidades y daba uno más: sin el arreglo falla en 9 llamadas (4_3 llamada 7, paso 632: port 496, '
    'nativo 495), worktree oraculo_moh/worktrees/t5_distxz', 'dbb4070, 75124a2', '')
C['Attachment_Place'] = ('igual', prueba('attachment_place', 'Attachment_Place',
    'Acople::colocar con la pose dibujada del nativo; las 120 de Player_Draw de LEVEL2P, del arma del jugador, aparte'),
    V, '')
C['Enemy_PlaceAttachment'] = ('igual', prueba('enemy_place_attachment', 'Enemy_PlaceAttachment', 'Acople::colocar'), V, '')
C['Attachment_Fall'] = ('igual', prueba('attachment_fall', 'Attachment_Fall', 'Acople::caer con el escenario'), V, '')
C['inl_RandSigned'] = ('igual', prueba('inl_rand_signed', 'inl_RandSigned', 'Rand::con_signo'), V, '')
C['Attachment_Launch'] = ('igual', prueba('attachment_launch', 'Attachment_Launch',
    'Acople::lanzar con el frente del jugador'), V, '')
C['Matrix_ToAngles'] = ('igual', prueba('matrix_to_angles', 'Matrix_ToAngles', 'Acople::angulos_de_la_matriz'), V, '')
C['Bullet_PullBack'] = ('igual', prueba('bullet_pull_back', 'Bullet_PullBack',
    'enemigo::retroceso, que usa retroceder; también la dirección de la bala'), V, '')
C['inl_Jitter'] = ('igual', prueba('inl_jitter', 'inl_Jitter', 'Rand::con_signo sumado al ángulo'), V, '')
C['inl_EnemyWeapon'] = ('igual', prueba('inl_enemy_weapon', 'inl_EnemyWeapon',
    'Escenario::armas_enemigo, cada campo que usa Enemy_Fire'), V, '')
C['HealthPickup_Init'] = ('igual', prueba('health_pickup_init', 'HealthPickup_Init', 'recogible::SALUD'), V, '')
C['Pickup_FindKind'] = ('igual', prueba('pickup_find_kind', 'Pickup_FindKind', 'recogible::clase_recogible') +
                        '; además ' + replay('Pickup_FindKind', 'pos y salud de los recogibles creados'), V, '')
C['inl_JitterHalf'] = ('', '', '', SIN + '; solo la llama Enemy_Fire con el jugador agachado y un tiro único, que no '
                       'se da en las grabaciones')
for f in ('V2_EmitSmoke', 'V2_EmitBlast', 'V2_UpdateEmitter'):
    C[f] = ('', '', '', SIN + '; solo corren en el picado del V2 (V2_StartDive, también sin llamadas)')
# --- T con prueba ---
SET_RES = 'igual'
SET_TXT = ('. Con ATTC_THROW_FWD el port normaliza el vector al jugador con VectorNormalSS antes de ratan2, como el C '
           '(enemy_attach.c:676-693), desde 162b340; las 5 llamadas con esa orden (4_2 396 y 931, 4_3 403, 5_3 234, '
           '9_2 1186) salen iguales con y sin normalizar, así que ningún dato del nativo lo distingue; con el rumbo '
           'estropeado en una unidad fallan esas 5 (worktree oraculo_moh/worktrees/t5_rehaz)')
TONO = ('se compara todo lo demás y solo se aparta el azar: el tono de Sound_StartVoice (sound.c:269) lo pone la '
        'aplicación, divergencia declarada «Dos generadores aleatorios»')
C['Enemy_OnDamage'] = ('arreglado', prueba('enemy_on_damage', 'Enemy_OnDamage',
    'Enemigo::danar con balas y explosiones, y el golpe cuerpo a cuerpo del jugador con proyectil::tocado_con_pieza y '
    'herida_con_pieza: estado, salud, OBJ_DEAD, variables, azar y acoples, también en los culatazos (el casco que salta, '
    'con la velocidad del nativo, que sale hacia el jugador, y su posición corregida con ella, que Attachment_Fall ya '
    'sumó); 4 con el azar del tono del casco o del culatazo: ' + TONO) +
    '. Arreglo 741aadd: el culatazo del jugador marcaba ST_HIT_ABOVE o ST_HIT_BELOW por la altura; el C los mira con la '
    'pieza del causante después de Obj_DisarmParts (obj_collide.c:736-766) y el jugador lleva siempre OBJ2_DISARMS '
    '(player.c:1112-1114), así que no marca ninguno. Sin el arreglo falla 4_3 llamada 114 (paso 1500): state port '
    '16704, nativo 16448 (worktree oraculo_moh/worktrees/t5_rehaz). El lado del golpe (Obj_FacesAlong) mira obj->m '
    'desde 24a472f, sin dato del nativo que lo distinga', DAN + ', ' + CTL + ', 24a472f, 741aadd, d84623b', '')
C['Dog_OnDamage'] = ('igual', prueba('dog_on_damage', 'Dog_OnDamage',
    'Enemigo::danar y proyectil::tocado_con_pieza: estado, salud, variables y la pieza del jugador; el lado del golpe '
    'con obj->m desde 24a472f, sin dato del nativo que lo distinga'), DAN + ', 24a472f, 741aadd, d84623b', '')
C['Enemy_SetRangeVars'] = ('igual', prueba('enemy_set_range_vars', 'Enemy_SetRangeVars',
    'EntornoDelPersonaje::alcances con g_EnemyNearRange de la corrida; ninguna con el jugador agachado') + '; además ' +
    replay('Enemy_SetRangeVars', 'pos y rot de los soldados'), DAN, '')
C['Enemy_Fire'] = ('igual', prueba('enemy_fire', 'Enemy_Fire',
    'EntornoDelPersonaje::disparar con el EnemyCtl del nativo: fireState, esperas, ráfaga, pausa, REQ_BURST_END, azar, '
    'fogonazo y tiros; 167 con el azar del tono del arma (los tiros de ráfaga): ' + TONO + '; el sitio y la dirección '
    'de cada tiro, con bullet_pull_back e inl_jitter'), DAN + ', ' + CTL + ', d84623b', '')
C['Enemy_SetAttachments'] = (SET_RES, prueba('enemy_set_attachments', 'Enemy_SetAttachments',
    'EntornoDelPersonaje::ordenar_acoples con el EnemyCtl del nativo y, en 4_2, 4_3, 5_3 y 9_2, el jugador '
    '(--vectores-jugador): cada acople, con la velocidad de lo que suelta hacia el jugador, la velocidad de cada '
    'granada frente al rumbo y la rapidez de la del nativo, y el azar') + SET_TXT +
    '. La suelta sin articulación (att->joint 0) sale de inl_ObjPart(obj, joint)->pos (enemy_attach.c:706-709) desde '
    '2a48700; ninguna llamada de los vectores la usa', DAN + ', ' + CTL + ', 2a48700, 09ea2af, 162b340, d84623b', '')
C['Enemy_UpdateAttachments'] = ('igual', prueba('enemy_update_attachments', 'Enemy_UpdateAttachments',
    'EntornoDelPersonaje::paso_acoples con el EnemyCtl del nativo; 7 con el azar del tono del bote: ' + TONO + '; 4 que '
    'acaban de enderezar una suelta aparte (dropKind de la entidad, que los vectores no traen)') +
    '; además ' + replay('Enemy_UpdateAttachments', 'pos y rot de los soldados'), DAN + ', ' + CTL + ', d84623b', '')
C['DustPuff_Add'] = ('igual', prueba('dust_puff_add', 'DustPuff_Add',
    'Cuerpo::nube: vida, sitio y tamaño; el ángulo y el giro salen del generador cosmético (divergencia declarada '
    '«Dos generadores aleatorios»); 2 con la primera nube ocupada aparte'), V, '')
# --- T por replay ---
for f, q in [('Path_FindByKey', 'pos y rot de los soldados que siguen la ruta'),
             ('Path_NearestPoint', 'pos y rot de los soldados que siguen la ruta'),
             ('Dog_Update', 'pos, rot, vel y salud del perro'),
             ('Dog_Create', 'el perro al nacer: pos, rot, salud e instancia'),
             ('Enemy_Update', 'pos, rot, vel, velocidad, suelo y salud de los soldados'),
             ('Enemy_OnCollide', 'pos y rot de los soldados'),
             ('Enemy_Create', 'los soldados al nacer: pos, rot, salud e instancia'),
             ('Enemy_InitAttachments', 'los soldados al nacer'),
             ('Enemy_AlertOthers', 'pos y rot de los soldados (la cola de alerta solo cambia su IA)'),
             ('Alarm_Reset', 'pos y rot de los soldados (la alarma y la cola de alerta solo cambian su IA)'),
             ('Enemy_AlertStep', 'pos y rot de los soldados (la alerta solo cambia su IA)'),
             ('Pickup_Create', 'pos y salud de los recogibles creados'),
             ('Pickup_CreateForEntity', 'pos y salud de los recogibles creados'),
             ('Pickup_InitAmount', 'la munición y la salud del jugador al recogerlos'),
             ('Pickup_OnTouch', 'la munición del jugador y el recogible que desaparece'),
             ('V2_Update', 'pos del V2'),
             ('V2_Create', 'pos del V2 al nacer')]:
    C[f] = ('igual', replay(f, q), '', '')
C['Enemy_OnTouch'] = ('igual', replay('Enemy_OnTouch', 'pos y rot de los soldados') + '. Desde 24a472f el lado contra '
    'la caja de AI_WALLS sale de obj->m (enemy_attach.c:752) y la velocidad del paso se gira con obj->m '
    '(obj_collide.c:466-467), como el C; 40d6664 solo rehacía la matriz tras el giro. Ningún dato del nativo lo '
    'distingue: en los vectores (5869 llamadas, 11 corridas) siempre devuelve 0 y obj->rot coincide con obj->m. El caso '
    'en que difieren (un soldado creado por SpawnEntityDef, con la matriz aún sin giro, que toca la caja en ese paso) '
    'lo prueban sim enemigo::pruebas::el_lado_de_la_caja_va_con_la_matriz y la_velocidad_contra_una_caja_va_con_la_matriz, '
    'que fallan sin el arreglo', MAT + ', 24a472f', '')
# --- excepciones ---
C['Ai_HasLineOfSight'] = ('', '', '', SIN + '; divergencia declarada «La consulta 46 no corre en los programas de los '
                          'objetos»: en el disco solo la usa la ametralladora fija, con las consultas 8 y 13')
C['Obj_FindNearestOfType'] = ('', '', '', SIN)
C['Enemy_OnGoalSet'] = ('', '', '', SIN)
C['EnemyUpdate_Stub'] = ('', '', '', SIN + '; además es una función vacía en el original')
C['inl_ObjPart'] = ('', '', '', SIN + '; solo la usa Enemy_SetAttachments al soltar un acople sin articulación '
    '(att->joint 0): sale de inl_ObjPart(obj, joint)->pos, la pieza cuyo índice es el argumento joint de la orden '
    '(enemy_attach.c:706-709). El port la sigue desde 2a48700 (el centro de esa pieza con la pose, como '
    'Enemy_SpawnHitFx); antes lo ponía en los pies. En las 73 llamadas que sueltan de los vectores (órdenes 0x1 y '
    '0x80000001) todo acople que se suelta tiene articulación')
for f in ('Blood_Add', 'Blood_Land'):
    C[f] = ('', '', '', SIN + '; las grabaciones tienen violencia 0 (g_LevelParams.goreLevel): Enemy_SpawnHitFx '
            '(enemy_attach.c:549-553) pasa todo a polvo y no hay gotas')
C['Blood_Draw'] = ('', '', '', SIN + '; P: dibujo de las gotas, que no hay con violencia 0')
C['Blood_Update'] = ('', '', '', 'corre en vacío: sin gotas (Blood_Add, 0 llamadas; violencia 0) no cambia nada ni '
    'devuelve otra cosa que 0 en las 75847 llamadas; el port no tiene gotas')
C['MsgPickup_Init'] = ('', '', '', SIN + '; además es una función vacía en el original')
C['MsgPickup_OnTouch'] = ('', '', '', SIN)
C['Pickup_DropFromProp'] = ('', '', '', SIN)
C['V2_StartDive'] = ('', '', '', SIN + '; además divergencia declarada «El V2 cae en línea recta»')
C['V2_OnDelete'] = ('', '', '', SIN + '; P: apaga la luz dinámica al borrarse, de dibujo')
C['EnemyMeshPool_FreePtr'] = ('', '', '', SIN)
C['EnemyObjPool_FreePtr'] = ('', '', '', SIN)
POOL = ('el port no tiene las reservas de soldados: divergencia declarada «Sin límite de soldados vivos» '
        '(docs/divergencias.md). Lo que hacen solo se ve en cuántos soldados hay vivos, que el port no limita; en las 24 '
        'llamadas a EnemyMeshPool_Alloc de los vectores ninguna se queda sin hueco')
for f in ('EnemyPools_Reset', 'EnemyPools_Update', 'EnemyMeshPool_FreeSlot', 'EnemyMeshPool_Release',
          'EnemyMeshPool_Alloc', 'EnemyObjPool_FreeSlot', 'EnemyObjPool_Release', 'EnemyObjPool_Alloc'):
    C[f] = ('', '', '', POOL)
C['EnemyMeshPool_Alloc'] = ('', '', '', 'el port no tiene las reservas de soldados: divergencia declarada «Sin límite '
    'de soldados vivos» (docs/divergencias.md). Lo que hacen solo se ve en cuántos soldados hay vivos, que el port no '
    'limita. Enemy_Create no crea con g_EnemyPoolsUsed >= 4 sobre 5 plazas (enemy.c:498), y las 76 llamadas de las '
    'corridas son las 75 de Enemy_InitAttachments más el perro: todas acabaron en un soldado o un perro creado (los '
    'vectores guardan solo la primera de cada corrida, 24, porque la función no tiene argumentos)')
C['Enemy_FreeAttachments'] = ('', '', '', 'libera los RenderObj de los acoples al borrar el soldado: memoria del '
    'original sin efecto en el estado; además ' + despues('Enemy_FreeAttachments'))
C['inl_ClearOwner'] = ('', '', '', 'solo quita el dueño del RenderObj del casco que salta (estado de dibujo); además '
                       + despues('inl_ClearOwner'))
C['Pickup_Update'] = ('', '', '', 'función vacía en el original: no hay nada que comparar')
for f in ('Ai_InPlayerSights', 'Ai_InSightsOf', 'Obj_FindNearest', 'Dog_OnDelete', 'Dog_OnCollide', 'Enemy_OnDelete',
          'Enemy_SpawnHitFx', 'HealthPickup_OnTouch', 'Pickup_Drop', 'Grenade_HandleRequests'):
    C[f] = ('', '', '', despues(f))
C['Grenade_HandleRequests'] = ('', '', '', despues('Grenade_HandleRequests') + '. En los vectores, 1325 de las 1328 '
    'llegan sin petición; las 3 con petición (despedirla, soltarla, cogerla) dependen del soldado más cercano, que los '
    'vectores no traen')
C['Enemy_SpawnHitFx'] = ('', '', '', despues('Enemy_SpawnHitFx') + '. El polvo que añade lo compara '
                         + T5 + 'dust_puff_add')
# --- P ---
C['DustPuffs_Draw'] = ('', '', '', 'P: dibujo de las nubes de polvo en la OT (fase de imagen); su estado lo comparan '
                       + T5 + 'dust_puffs_update y dust_puff_add')
C['Dog_Draw'] = ('', '', '', 'P: dibujo del perro y su polvo (fase de imagen); no pide sonidos')
C['Enemy_Draw'] = ('', '', '', 'P: dibujo del soldado, sus acoples, el polvo y el fogonazo (fase de imagen); la '
                   'colocación de los acoples la comparan ' + T5 + 'attachment_place y enemy_place_attachment')
C['V2_DrawParticles'] = ('', '', '', 'P: dibujo de las partículas y la luz del V2 (fase de imagen); no pide sonidos')
C['V2_Draw'] = ('', '', '', 'P: dibujo del modelo y las partículas del V2 (fase de imagen)')

rows = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
campos = list(rows[0].keys())
n = 0
falta = []
cambian = []
for r in rows:
    if r['tanda'] != 'T5':
        continue
    f = r['funcion']
    if f not in C:
        falta.append(f)
        continue
    res, pru, com, exc = C[f]
    if res == 'igual' and pru.startswith('replay') and antes(f)[0] == 0:
        raise SystemExit(f'{f}: igual por replay sin llamadas antes de diferir')
    antes_fila = (r['ejecucion'], r['resultado'], r['prueba'], r['commit'], r['excepcion'])
    r['ejecucion'] = ejecucion(f)
    r['resultado'], r['prueba'], r['commit'], r['excepcion'] = res, pru, com, exc
    if (r['ejecucion'], r['resultado'], r['prueba'], r['commit'], r['excepcion']) != antes_fila:
        r['revisada_por'] = ''
        r['revision_excepcion'] = ''
        cambian.append(f)
    n += 1
if falta:
    raise SystemExit(f'sin decidir: {falta}')
with open(P, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=campos, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print('filas', n)
print('cambian', len(cambian), cambian)
