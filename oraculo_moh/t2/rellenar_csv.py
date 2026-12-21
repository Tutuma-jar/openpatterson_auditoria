# Rellena las filas T2 de revision/funciones.csv (solo ejecucion, resultado, prueba, commit, excepcion).
import csv, glob, os

REV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
COB = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2/w_*/*.cobertura.txt'

cov = {}
for f in glob.glob(COB):
    lvl = os.path.basename(f).split('.')[0].replace('nivel_', '')
    for l in open(f, encoding='utf-8'):
        if l.startswith('#'):
            continue
        p = l.rstrip('\n').split('\t')
        if len(p) < 3:
            continue
        if int(p[1]) > 0:
            cov.setdefault(p[0], {})[lvl] = (int(p[1]), int(p[2]))

T = 'tools/oraculo/tests/t2_m02.rs::'
C_SUELO = 'd6a5b85'
C_PAREDES = 'b6b17fc'
C_MARCAS = '8a2f735'
C_OBJ = '97679e9'
C_BALA = '053eeb1'
C_MIRA = '914c1a2'
C_HERIR = '9e44011'
C_V = '315e527'
C_MIRA2 = 'f943748'
C_MIRA3 = 'a1f1c32'
C_MIRA3P = '5432d23'
# Quinta entrega (T2R4): el momento en que la mira ve al otro jugador y Vec_AnglesTo en 16 bits.
C_ORDEN = 'cdd22f6'
C_ANG = '1a808ad'
C_ANGN = 'b3d6eb0'
C_P5 = '0ff0aad'
C_P5B = '9862824'
P = 'crates/sim/src/proyectil.rs::'
ORACULO = 'tools/replay oraculo::grabaciones/oraculo/*.estado'

# función: (commit, prueba)
IGUAL = {
    # collide.c
    'Coll_PointInTri': (C_SUELO, 'coll_point_in_tri'), 'Coll_HeightAt': (C_SUELO, 'coll_height_at'),
    'Coll_FindPoly': (C_SUELO, 'coll_find_poly'), 'Coll_FindFloor': (C_SUELO, 'coll_find_floor_'),
    'Coll_FindFloorCopy': (C_SUELO, 'coll_find_floor_copy'), 'inl_SubSV': (C_SUELO, 'inl_sub_sv'),
    'inl_MinMaxY': (C_SUELO, 'inl_min_max_y'), 'inl_RayDots': (C_SUELO, 'inl_ray_dots'),
    'Coll_RayTris': (C_SUELO, 'coll_ray_tris'), 'inl_Lerp': (C_SUELO, 'inl_lerp'),
    'Coll_TraceTree': (C_SUELO, 'coll_trace_tree'), 'Coll_FloorAt': (C_SUELO, 'coll_floor_at'),
    'Coll_TraceZone': (C_SUELO, 'coll_trace_zone'), 'Zone_Init': (C_SUELO, 'zone_init'),
    'Zone_Contains': (C_SUELO, 'zone_contains'),
    'Zone_TouchesSegment': (C_SUELO, 'zone_touches_segment'), 'Coll_WorldFloorAt': (C_SUELO, 'coll_world_floor_at'),
    'World_TraceLine': (C_SUELO, 'world_trace_line'), 'Zone_Register': (C_SUELO, 'zone_register'),
    # floor.c
    'Floor_ZoneAt': (C_SUELO, 'floor_zone_at'),
    'Floor_PointInTri': (C_SUELO, 'floor_point_in_tri'), 'Floor_HeightAt': (C_SUELO, 'floor_height_at'),
    'Floor_FindPoly': (C_SUELO, 'floor_find_poly'), 'Zone_FindFloor': (C_SUELO, 'zone_find_floor'),
    'Zone_FloorAt': (C_SUELO, 'zone_floor_at'),
    # walls.c
    'Wall_TriNear': (C_PAREDES, 'wall_tri_near'),
    'inl_Mac0': (C_PAREDES, 'wall_test_tri'), 'inl_OutsideXZ': (C_PAREDES, 'inl_outside_xz'),
    'Wall_TestTri': (C_PAREDES, 'wall_test_tri'), 'inl_DotRow0': (C_PAREDES, 'inl_dot_row0'),
    'Wall_BoxTouchesPlane': (C_PAREDES, 'wall_box_touches_plane'), 'Walls_CollectTris': (C_PAREDES, 'walls_collect_tris'),
    'Walls_CollectInZone': (C_PAREDES, 'walls_collect_in_zone'), 'Walls_ZoneAt': (C_SUELO, 'walls_zone_at'),
    'Walls_ZoneNear': (C_PAREDES, 'walls_zone_near'), 'Wall_PlaneDist': (C_PAREDES, 'wall_plane_dist'),
    'Wall_PushOut': (C_PAREDES, 'wall_push_out'), 'Wall_PickPlane': (C_PAREDES, 'wall_pick_plane'),
    'Walls_Collect': (C_PAREDES, 'walls_collect'),
    # decal.c
    'Decal_FitOnY': (C_MARCAS, 'decal_fit_on_y'), 'Decal_FitOnX': (C_MARCAS, 'decal_fit_on_x'),
    'Decal_FitOnZ': (C_MARCAS, 'decal_fit_on_z'), 'Decal_SetQuad': (C_MARCAS, 'decal_set_quad'),
    'Decal_Add': (C_MARCAS, 'decal_add'),
    # projectile.c
    'Vec_DirToAngles': (C_MARCAS, 'vec_dir_to_angles'), 'Vec_AnglesTo': (C_MARCAS, 'vec_angles_to'),
    'Projectile_AimAngles': (C_MARCAS, 'projectile_aim_angles'), 'FormatNumber': (C_MARCAS, 'format_number'),
    # obj_collide.c
    'Obj_SetBoxFromPoints': (C_OBJ, 'obj_set_box_from_points'), 'Obj_PointsToLocal': (C_OBJ, 'obj_points_to_local'),
    'Obj_DirToLocal': (C_OBJ, 'obj_dir_to_local'), 
    'inl_DotRows': (C_MIRA, 'obj_trace_line'), 'inl_StMac1': (C_MIRA, 'obj_trace_line'),
    'inl_StMac3': (C_MIRA, 'obj_trace_line'), 'inl_ScaleSV': (C_MIRA, 'obj_trace_line'),
    'Obj_Collide': (C_OBJ, 'obj_collide'),
    'inl_DotPlane': (C_OBJ, 'obj_collide'), 'inl_ScaleDamage': (C_OBJ, 'inl_scale_damage'),
    'Obj_SetPartKinds': (C_V, 'obj_set_part_kinds'), 'Obj_RayParts': (C_OBJ, 'obj_ray_parts'),
    'Obj_RayPartsFromPrev': (C_OBJ, 'obj_ray_parts_from_prev'), 'Obj_BoundsTouch': (C_OBJ, 'obj_bounds_touch'),
    'Projectile_SetTracer': (C_V, 'projectile_set_tracer; ' + P + 'la_bala_retrasada_nace_con_el_previo_en_su_sitio'),
}

ARREGLADO = {
    'Projectile_Create': (C_BALA, T + 'la_bala_del_jugador_no_se_mueve_al_nacer_si_es_el_ultimo; ' + ORACULO),
    # La mira del jugador (Player_UpdateAim, player.c:2077-2160) no miraba los objetos: ahora la acerca al que
    # tapa el blanco con Obj_TraceSphere (rayo::esfera) y, en las cajas, Obj_TraceLine (Caja::segmento).
    # f943748: como Player_UpdateAim (sin OBJ2_NO_AIM, d en 32 bits, (eye - pos) >> 16, el otro jugador);
    # mira_del_jugador la compara con las 12984 llamadas del nativo que miran los objetos.
    # a1f1c32: los candidatos de la mira como el C: la TYPE_BOX2 y el boundRadius del otro jugador.
    # cdd22f6: el radio y la esfera del otro jugador en el momento del original (el 1 ve al 0 de antes de su
    # paso, el 0 ve al 1 de después); 0ff0aad compara lo que usa la mira del juego, en los dos sentidos.
    'Obj_TraceSphere': (C_MIRA + ', ' + C_MIRA2 + ', ' + C_MIRA3 + ', ' + C_MIRA3P + ', ' + C_ORDEN + ', ' + C_P5 + ', ' + C_P5B, T + 'mira_del_jugador; ' + T + 'radio_del_otro_jugador_en_la_mira; ' + T + 'objetos_que_ve_la_mira; ' + P + 'la_mira_no_ve_el_v2; ' + P + 'la_mira_ve_al_otro_jugador; ' + P + 'la_mira_usa_el_radio_del_otro_jugador; ' + P + 'la_mira_ve_la_caja2; ' + T + 'obj_trace_sphere'),
    'Obj_TraceLine': (C_MIRA + ', ' + C_MIRA2 + ', ' + C_MIRA3 + ', ' + C_MIRA3P, T + 'mira_del_jugador; ' + T + 'objetos_que_ve_la_mira; ' + P + 'la_mira_se_acerca_al_objeto_que_tapa_el_blanco; ' + P + 'la_mira_ve_la_caja2; ' + T + 'obj_trace_line'),
    'Obj_Hurt': (C_HERIR + ', ' + C_V, P + 'el_jugador_invulnerable_no_pierde_salud; ' + T + 'obj_hurt'),
    # 1a808ad: la diferencia da la vuelta en 16 bits (resta en 16.16 de 32 bits y >> 16), también la de ratan2;
    # vec_angles_to_al_azar: 20000 llamadas al C del nativo (b3d6eb0, --angulos-prueba).
    'Vec_AnglesTo': (C_ANG + ', ' + C_ANGN + ', ' + C_P5, T + 'vec_angles_to_al_azar; ' + T + 'vec_angles_to; crates/sim/src/arma_fija.rs::la_diferencia_da_la_vuelta_en_16_bits'),
}

ANTES = ('diferencias anteriores ajenas a M02 tapan su efecto en el oráculo (la semilla desde el paso 1, '
         'divergencia «Dos generadores aleatorios»; el giro del jugador desde el paso 39 de 1_1, y la IA de los '
         'soldados desde el paso 33)')
DIBUJO = ('solo dibujo: monta primitivas en la tabla de ordenación (OT y GPU de la PSX); el port dibuja con wgpu y el '
          'comparador P solo compara Sound_Play')
P_ANTES = 'pendiente: ' + ANTES
EXC = {
    'World_FloorAt': ('divergencia declarada «El suelo con varias zonas» (docs/divergencias.md): de 1270 llamadas, las '
                      '1194 con una zona con suelo dan lo mismo y 60 de las 76 con varias zonas dan otra altura '
                      f'({T}world_floor_at)'),
    'Obj_FindFloor': ('divergencia declarada «El suelo con varias zonas»: 1202 llamadas iguales y 78 de las 118 con '
                      f'varias zonas con suelo distintas ({T}obj_find_floor)'),
    'Obj_FloorHeight': ('divergencia declarada «El suelo con varias zonas»: 1202 llamadas iguales y 78 de las 118 con '
                        f'varias zonas con suelo distintas ({T}obj_floor_height)'),
    'Obj_SlideOnWalls': ('divergencia declarada «Las paredes de los soldados con dos zonas» (docs/divergencias.md): '
                         'en la rama AI_WALLS el original prueba el plano i con g_WallHits[i] (walls.c:923-924), que '
                         'Walls_CollectTris llena con el índice dentro de cada zona (walls.c:523-526), así que con dos '
                         'zonas cerca prueba el triángulo de otra zona o uno de una recogida anterior; el port prueba '
                         'el de cada plano (paredes::deslizar_ia). Las 723 llamadas sin IA dan lo mismo '
                         f'({T}obj_slide_on_walls); las 597 con IA leen y escriben el AiBlock, que el nativo no vuelca'),
    'Obj_TraceFromPrev': ('divergencia declarada «Las balas contra soldados y jugadores» (docs/divergencias.md): en '
                          'Obj_CollideAll (objects.c:1204, 1412) el original filtra con la esfera de límites desde '
                          'prevPos y toca por orden de su distancia aproximada (OBJ2_FIRST_HIT); el port no mira la '
                          'esfera y elige la pieza más cercana (proyectil::trazar). La cuenta de rayo::esfera, que el '
                          'port usa en la mira, da lo mismo con sus vectores '
                          f'({T}obj_trace_from_prev), pero no es el camino de las balas del port'),
    'inl_ToSV16': ('divergencia declarada «Los objetos del escenario»: su único llamador es Obj_TraceMove '
                   '(obj_collide.c:411-412), que el port no hace (ver Obj_TraceMove); objetos::unidades da lo mismo '
                   f'en las 279 llamadas ({T}obj_trace_move), pero no es código que el juego use ahí'),
    'Floor_ListZones': ('divergencia declarada «Se dibuja el nivel entero» (docs/divergencias.md): el port mira el '
                        'suelo en todas las zonas del nivel y no hace la lista de las activas; '
                        f'{T}floor_list_zones solo comprueba que el escenario de las pruebas es el del nativo'),
    'Zones_Collect': ('divergencia declarada «Se dibuja el nivel entero»: el port no recoge las zonas activas, mira '
                      f'todas; {T}zones_collect solo comprueba que el escenario de las pruebas es el del nativo'),
    'Walls_ListZones': ('divergencia declarada «Se dibuja el nivel entero»: el port mira las paredes de todas las '
                        f'zonas; {T}walls_list_zones solo comprueba que el escenario de las pruebas es el del nativo'),
    'Obj_TraceMove': ('divergencia declarada «Los objetos del escenario» (docs/divergencias.md): el port para las balas '
                      'en la caja con Caja::corte_cara (corte por losas, en 1/65536) y no con Obj_TraceLine; '
                      'inl_ToSV16 + Caja::segmento da lo mismo que el nativo en las 279 llamadas '
                      f'({T}obj_trace_move), pero en ninguna corta: sin una bala que dé en una caja no hay dato del '
                      'nativo con el que probar el cambio'),
    'Obj_ClearPartsTouched': ('estado interno que el port no lleva: ObjPart.touched solo lo lee Player_OnDamage con '
                              'las piezas PART_HIT5 que tocan al jugador (player.c:1317), y el port decide ese golpe '
                              'en cuerpo_a_cuerpo sin marcas; no entra en el volcado'),
    'Obj_CalcPartsBox': ('sin efecto observable: partsMin y partsMax solo se escriben (obj_collide.c:1052, 1214-1219, '
                         '1257-1258, 1302-1303); nadie los lee en el decomp'),
    'Obj_DisarmParts': ('pendiente: el port lo hace dentro de tocado_por_jugador (las piezas que golpean del jugador '
                        'pasan a PART_SPENT) y la clase de las piezas no entra en el volcado; las 76 llamadas son '
                        'culatazos de niveles que ya difieren antes'),
    'Obj_DefaultOnDamage': P_ANTES + '; en 1_1 sus 6 llamadas son balas de soldado que dan al jugador desde el paso '
                           '254, con la IA ya distinta desde el 33; su daño, Obj_Hurt, se compara con los vectores '
                           f'({T}obj_hurt)',
    'Obj_FacesAlong': ('pendiente: el port lo calcula dentro de tocado_por_jugador y de Prop_OnTouch, sin función '
                       'aparte a la que pasar el vector; ' + ANTES),
    'Obj_PartsTouch': ('pendiente: el port lo calcula en cuerpo_a_cuerpo y paso_explosiones, sin función aparte; '
                       'touched y partHitDepth no entran en el volcado'),
    'Obj_CalcHitPoints': ('pendiente de herramienta: la posición de las piezas (ObjPart.pos) no entra en el volcado '
                          'del nativo ni en el del port; las pruebas de Obj_RayParts y Obj_TraceSphere usan las del '
                          'nativo'),
    'Obj_UpdateBounds': ('pendiente de herramienta: bound y boundRadius de soldados y jugador no entran en el '
                         'volcado; las cajas del escenario sí se comparan (Caja::new frente a other.bound en '
                         f'{T}obj_collide)'),
    'Projectile_OnCollide': P_ANTES + '; el rumbo tras el rebote de la granada sale de la velocidad reflejada y no '
                            'del eje del objeto reflejado en planta (projectile.c:244-248): divergencia declarada «El '
                            'rebote de la granada en una pendiente» (mismo rumbo en paredes verticales y suelo llano); las balas que dan en el escenario dejan la marca igual que el nativo '
                            f'({T}decal_add), y las esquirlas no gastan el azar de la partida (docs/divergencias.md, «Provisional»: «Los efectos de los disparos», Debris_Create)',
    'Projectile_OnTouch': ('divergencia declarada «Los objetos del escenario»: el port para la bala en la caja con '
                           'Caja::corte_cara, la más cercana del tramo, y no por el orden de la lista con '
                           'Obj_TraceMove (ver Obj_TraceMove); además está pendiente: ' + ANTES),
    'Projectile_OnDamage': P_ANTES,
    'Projectile_Update': ('pendiente: tras 053eeb1 las balas nacen donde el nativo salvo por el giro del jugador '
                          '(1_1, paso 150: x −668336128 frente a −665976832), que difiere desde el paso 39 por '
                          'causas ajenas a M02'),
    'Projectile_OnDelete': P_ANTES,
    'Projectile_AimFromCamera': ('pendiente: el origen (aimFrom) y el blanco (aim) salen de la mira del jugador. La '
                                 'mira no miraba los objetos y ya lo hace (' + C_MIRA + ', ' + C_MIRA2 + '), pero 1_1 no cambia con eso: '
                                 'en el paso 150 el jugador gira 73302016 en el nativo y 76873728 en el port (4,8°, '
                                 'distinto desde el paso 39, ajeno a M02), y en los dos la bala nace a unas 700 '
                                 'unidades del jugador (x −10162 en el nativo, −10198 en el port); la distancia de 36, '
                                 '43 y 131 unidades no la he podido atribuir entera al giro sin el volcado de la '
                                 f'cámara. Vec_AnglesTo con sus vectores da lo mismo ({T}vec_angles_to)'),
    'Projectile_Aim': ('pendiente: ' + ANTES + '; sus piezas, Vec_AnglesTo y Projectile_AimAngles, dan lo mismo con '
                       f'los vectores ({T}vec_angles_to, {T}projectile_aim_angles)'),
    'Bullet_Create': P_ANTES,
    'Obj_GetRot': ('pendiente: solo con granadas (13 llamadas en 6 niveles), que se lanzan tras diferencias '
                   'anteriores; ' + ANTES),
    'Grenade_Create': ('pendiente: 13 llamadas en 6 niveles, todas tras diferencias anteriores; ' + ANTES),
    'Grenade_OnDamage': ('falta escenario: 0 llamadas en los 22 niveles; hace falta disparar a una granada en el aire '
                         '(onDamage de la granada, projectile.c:1182)'),
    'Obj_GetPos': ('falta escenario: 0 llamadas; solo con la mira del francotirador (PL_SCOPE_MASK, '
                   'projectile.c:905-915), que no usa ninguna grabación del oráculo'),
    'Projectile_AnglesToTarget': ('falta escenario: 0 llamadas; solo con la mira del francotirador (projectile.c:914)'),
    'Rocket_Create': ('falta escenario: 0 llamadas; hace falta el bazuca del jugador (player.c:1734) o un soldado con '
                      'cohetes (enemy_attach.c:384)'),
    'Pellet_Create': ('falta escenario: 0 llamadas; hace falta la escopeta del jugador (player.c:1740-1748)'),
    'Projectile_DrawSmoke': DIBUJO + '; además 0 llamadas (solo la estela del cohete)',
    'Projectile_DrawTracer': DIBUJO,
    'Projectile_Draw': DIBUJO,
    'Explosion_PlaySound': ('pendiente: 13 llamadas (granadas) en niveles que ya difieren; la muestra sale de '
                            'inl_Rand(2) y la semilla difiere desde el paso 1 (divergencia «Dos generadores '
                            'aleatorios»)'),
    'Projectile_Sparks': ('pendiente: el sonido de rebote es SND0_RICOCHET + rand·7 y la semilla difiere desde el '
                          'paso 1 (divergencia «Dos generadores aleatorios»); las chispas son cosméticas '
                          '(Sparks_Create, objetos TYPE_PARTICLES) y las esquirlas de Debris_Create (projectile.c:134 y 351) son los '
                          'objetos de tipo 0x31 (TYPE_EXPLOSION, debris.c:258) que el nativo tiene de más tras cada impacto: '
                          'el port las lleva fuera de la lista de objetos y sin gastar el azar de la partida '
                          '(docs/divergencias.md, «Provisional»: «Los efectos de los disparos»)'),
}

EXC_ARREGLO = {
    'Obj_TraceSphere': ('la TYPE_BOX2 (0x177A) en la mira (' + C_MIRA3 + ') no tiene prueba con datos del nativo que falle antes: en ninguna corrida hay una; la única en un mapa es la de 4_1 y en su corrida BoxProp_Create no se llama ni una vez (oraculo_moh/t2c/w_4_1). La prueban la sintética ' + P + 'la_mira_ve_la_caja2 y, para la regla de se_apunta con los otros 9 tipos de objeto del escenario de las trazas del nativo (el V2 incluido), ' + T + 'objetos_que_ve_la_mira'),
    'Obj_TraceLine': ('la TYPE_BOX2 (0x177A) en la mira (' + C_MIRA3 + ') no tiene prueba con datos del nativo que falle antes: en ninguna corrida hay una; la única en un mapa es la de 4_1 y en su corrida BoxProp_Create no se llama ni una vez (oraculo_moh/t2c/w_4_1). La prueban la sintética ' + P + 'la_mira_ve_la_caja2 y, para la regla de se_apunta con los otros 9 tipos de objeto del escenario de las trazas del nativo (el V2 incluido), ' + T + 'objetos_que_ve_la_mira'),
    'Obj_Hurt': ('el arreglo ' + C_HERIR + ' (no hiere con invulnFrames > 0) no tiene prueba con datos del nativo: '
                 'invulnFrames solo lo pone AnimCmd_SetOnObj con QRY_INVULN (anim_cmd.c:697) y ningún programa de '
                 'animación de los 24 niveles de LEVEL lo usa (solo hay consultas 0x1F de tipo 1, 3 y 19); en las '
                 '339 llamadas de Obj_Hurt de las 23 corridas invulnFrames es siempre 0. Lo prueba la sintética '
                 + P + 'el_jugador_invulnerable_no_pierde_salud'),
}

NOTAS = {
    'Vec_AnglesTo': ('crates/sim/src/arma_fija.rs:132 (angulos); crates/sim/src/proyectil.rs:754 (angulos_hacia); crates/app/src/lib.rs:508 (rumbo)',
                     'Ninguna grabación llega a una diferencia de 0x8000 o más (889 llamadas en las 23 corridas, la mayor 3320 en level2p_12_1; V2_StartDive, que podría, no se llama en ninguna): vec_angles_to_al_azar usa 20000 llamadas al Vec_AnglesTo del C en el nativo (nativo_level --semilla 7 --angulos-prueba, oraculo_moh/vectores_t2/azar), 5780 de ellas con una diferencia de 0x8000 o más.'),
    'Obj_TraceSphere': ('crates/sim/src/rayo.rs:277 (esfera); crates/sim/src/proyectil.rs:692 (mira_cerca), :1032 (candidatos_mira), :1017 (esferas_jugadores)',
                        'rayo::esfera es la esfera de la mira del jugador (proyectil::mira_cerca, con los candidatos de Mundo::candidatos_mira); las balas no la usan (divergencia «Las balas contra soldados y jugadores»).'),
    'Obj_TraceLine': ('crates/sim/src/rayo.rs:341 (Caja::segmento); crates/sim/src/proyectil.rs:683 (mira_cerca)',
                      'Caja::segmento es el corte de la mira del jugador con las cajas (proyectil::mira_cerca); los proyectiles usan Caja::corte_cara (crates/sim/src/objetos.rs:276), con otro método (divergencia «Los objetos del escenario»).'),
}


def ejec(n):
    c = cov.get(n, {})
    if not c:
        return ''
    tot = sum(v for v, _ in c.values())
    for k in ('2_1', '1_1'):
        if k in c:
            return f'nivel_{k}: {c[k][0]} llamadas, primera en el paso {c[k][1]} ({tot} en {len(c)} niveles)'
    k = sorted(c)[0]
    return f'nivel_{k}: {c[k][0]} llamadas, primera en el paso {c[k][1]} ({tot} en {len(c)} niveles)'


filas = list(csv.DictReader(open(REV, encoding='utf-8')))
viejas = {f['id']: tuple(f[k] for k in ('ejecucion', 'resultado', 'prueba', 'commit', 'excepcion')) for f in filas}
cambiadas = []
cols = list(filas[0].keys())
cuenta = {'igual': 0, 'arreglado': 0, 'excepcion': 0, 'sin': []}
for f in filas:
    if f['tanda'] != 'T2':
        continue
    n = f['funcion']
    f['ejecucion'] = ejec(n)
    f['resultado'] = f['prueba'] = f['commit'] = f['excepcion'] = ''
    if n in ARREGLADO:
        f['resultado'] = 'arreglado'
        f['commit'], f['prueba'] = ARREGLADO[n]
        cuenta['arreglado'] += 1
    elif n in IGUAL:
        c, p = IGUAL[n]
        f['resultado'] = 'igual'
        f['commit'] = c
        f['prueba'] = T + p
        cuenta['igual'] += 1
    elif n in EXC:
        f['excepcion'] = EXC[n]
        cuenta['excepcion'] += 1
    else:
        cuenta['sin'].append(n)
    if n in EXC_ARREGLO:
        f['excepcion'] = EXC_ARREGLO[n]
    if n in NOTAS:
        f['equivalente_port'], f['notas'] = NOTAS[n]
    if tuple(f[k] for k in ('ejecucion', 'resultado', 'prueba', 'commit', 'excepcion')) != viejas[f['id']]:
        f['revisada_por'] = f['revision_excepcion'] = ''
        cambiadas.append(n)

with open(REV, 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=cols, lineterminator='\n')
    w.writeheader()
    w.writerows(filas)
print(cuenta)
print(len(cambiadas), 'cambiadas:', ' '.join(cambiadas))
