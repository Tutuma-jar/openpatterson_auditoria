# Rellena las filas T8 de funciones.csv: ejecucion (de ejecucion.json), resultado, prueba, commit y excepcion, y pone al
# día equivalente_port en HEAD (la línea de la definición de cada nombre; con varias, la primera desde la línea vieja) y
# le añade las funciones nuevas del port. Copia de antes en funciones_antes_t8.csv.
import csv, io, json, os, re
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
B = os.path.dirname(os.path.abspath(__file__))
ej = json.load(open(os.path.join(B, 'ejecucion.json'), encoding='utf-8'))
rec = json.load(open(os.path.join(B, 'recuento.json'), encoding='utf-8'))


def total(f):
    return sum(v[0] for v in rec[f].values())


def t(*ns):
    return '; '.join('tools/oraculo/tests/t8_m07.rs::' + n for n in ns)


def d(*ns):
    return '; '.join('crates/game/tests/disco.rs::' + n for n in ns)


SIN = 'sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohete_7_1)'
OT = ('P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos pedidos '
      '(informes/N3.md); no pide sonidos')
DIV_OT = 'divergencia declarada «Profundidad por píxel en vez de tablas de ordenación» (docs/divergencias.md)'
DIV_NIVEL = 'divergencia declarada «Se dibuja el nivel entero» (docs/divergencias.md): el port no recorta por nodos ni por el volumen de vista'
CULL = OT + '; decide qué nodos del TSP se dibujan con el volumen de vista; ' + DIV_NIVEL
SKIN = OT + '; dibujo de las mallas de los modelos con su propia OT; ' + DIV_OT + ' y «Recorte por el plano cercano»; la malla que se dibuja (Skin_TransformBones) la compara tools/oraculo/tests/t1_m13.rs'
MODELO = OT + '; ' + DIV_OT + '; los vértices, UV y colores de los modelos los lee el port del BSD (T1)'
PRIMERA = ('la rama de primera persona (CAM_FIRST_PERSON, 42511 pasos de camara.txt) la monta app::camara desde el jugador '
           'del port en f32, sin el paso de retraso del nativo: divergencia declarada «Cámara sin retraso»; se compara la '
           'rama de la cámara de la muerte (CAM_ANIM)')

ASM_TXT = json.load(open(os.path.join(B, 'recuento_asm.json'), encoding='utf-8'))


def asm(f, sufijo=''):
    r = ASM_TXT[f]
    return ('la corre el nativo como asm_%s%s (el asm traducido instrucción a instrucción, tools/nativo/build/traductor.rs): '
            '%d llamadas en %d de las 30 corridas' % (f, sufijo, sum(v[0] for v in r.values()), len(r)))


# Commit de esta ronda con A6, A7 y A8 (la cámara de la muerte).
CAM = open(os.path.join(B, 'commit_cam.txt')).read().strip()

D = {
 'Camera_SetEyeExtra': ('', '', '', 'su único efecto no llega a nada: %d llamadas en las 30 corridas, todas desde Camera_Init y, en las 73 de las 29 grabaciones (con vector), con (0, 0, 0); '
    'solo la lee la persecución (CAM_CHASE, camera.c:629 y 669), que no se pone nunca (ctl.mode en camara.txt: 0x80 en 42511 pasos, '
    '0x400 en 7192, 0x800 en 1591); el port no guarda el desplazamiento extra' % total('Camera_SetEyeExtra')),
 'Camera_Shake': ('igual', t('camera_shake') + ' (484 sacudidas, 3629 pasos; la de Player_OnDamage es sim::proyectil::SACUDIDA)', '', ''),
 'Camera_StepOffsets': ('igual', t('camera_step_offsets', 'camera_update_muerte') + ' (2047 pasos de la cámara de la muerte; en camera_update_muerte, con el resto del paso del juego)', '', ''),
 'Camera_PoseModel': ('igual', t('camera_pose_model', 'camera_update_muerte') + ' (camera_pose_model: la pose que posa cada dibujo, seguida con las '
    'entradas de Camera_PoseModel: sel[0] o la de antes si no hay animación o no cambia el fotograma; en 2035 llamadas la articulación del port '
    '(ModeloCamara::junta) en esa pose es la del nativo; 13 se saltan, antes de la primera pose, con pose NULL. camera_update_muerte: en los 2047 '
    'pasos la pose que deja CamaraMuerte::paso es la que posa el dibujo siguiente del nativo). Con la pose mezclada (render.blend) no se compara: '
    'divergencia declarada «La simulación coloca con la pose sin mezclar» (8 llamadas en agachado_5_3 entera, t8b/entera_5_3; ninguna en vectores_t8)', '', ''),
 'Camera_FromAnim': ('igual', t('camera_from_anim', 'camera_update_muerte') + ' (camera_from_anim: 2048 llamadas, las metas del ojo, la mirada y el '
    'punto de al lado con metas desde la articulación del nativo; camera_update_muerte: en 2034 pasos, las metas de CamaraMuerte::paso, con la '
    'pose del último dibujo, que sigue de una muerte a la siguiente; los 13 primeros pasos de cada primera muerte, sin pose, siguen con las del nativo)', '', ''),
 'Camera_Update': ('arreglado', t('camera_update_muerte', 'camera_update_primer_paso', 'camera_vista_animada', 'camera_shake') + '; '
    + d('la_camara_de_la_muerte'), '28d0de1; ' + CAM,
    'del paso solo se compara la rama de la cámara de la muerte (CAM_ANIM): camera_update_muerte juega con CamaraMuerte::paso las 17 muertes del '
    'nativo (4 agachado) desde el estado de Player_Die y compara en cada paso pose, metas, desplazamientos, vista, sitio y giro (2047 pasos); '
    'camera_update_primer_paso, que el primer paso animado es el siguiente al de Player_Die (en el nativo y en el juego); ' + PRIMERA),
 'Camera_OnDelete': ('', '', '', SIN + '; solo al borrar el objeto cámara, que vive todo el nivel'),
 'Camera_ResetOffsets': ('igual', t('camera_reset_offsets') + ' (86 llamadas, y los desplazamientos con que empieza cada una de las 17 muertes, '
    '4 agachado: los de Camera_ResetOffsets con el ojo y la mirada a la altura del ojo que deja Player_Update); ' + d('la_camara_de_la_muerte_agachado')
    + '. El port ya lo hacía así; ab63586 lo cambió y 0977014 lo deshace', '', ''),
 'Obj_Touches': ('', '', '', SIN),
 'Obj_StopOnHit': ('', '', '', '%d llamadas en 8 niveles (209 en las 33 carpetas de vectores_t8, con las agachado), todas al posarse la cámara de la '
    'muerte con hitFlags 2; en el port va dentro de CamaraMuerte::mover (rapidez 0 y ST_TOPA). Su efecto no se ve en los datos: en las 209 la '
    'cámara llega con speed 0 (poner 0 no cambia nada) y ni el vector ni la traza dan state con ST_BUMPED (0x8000 antes y al final del paso). '
    % total('Obj_StopOnHit') + t('camera_update_muerte') + ' juega esos 209 pasos con CamaraMuerte::paso y el sitio y el giro son los del nativo, pero quitar la rapidez 0 '
    '(mutación n06) no lo cambia'),
 'Camera_Init': ('igual', t('camera_init') + ' (86 llamadas: la distancia de visión, app::distancia_vision); los suavizados (3) son los de '
    + t('camera_step_offsets'), '', ''),
 'Camera_Create': ('', '', 'af9d699; ' + CAM, 'arreglado sin prueba del nativo: Camera_Create va una vez por nivel (32 llamadas en las 30 corridas, una por cámara al empezar, '
    'aunque hay 11 vidas nuevas en 9 corridas) y el port recreaba la animación de la cámara en cada vida; ahora sigue (game::partida::vida_nueva, '
    + d('la_camara_de_la_muerte') + '). Para compararlo con el nativo hay que llegar con el port a la segunda muerte de nivel_9_2 o nivel_5_3, y el port se '
    'separa antes (en nivel_9_2 muere en el paso 610; el nativo, en el 316). ' + CAM + ' hace seguir también la pose que posó (Jugador::pose_camara; '
    + d('la_camara_de_la_muerte') + ' mira que vida_nueva la guarda). Que con la animación y la pose que siguen la muerte siguiente va como en el '
    'nativo lo compara ' + t('camera_update_muerte') + ' en las segundas muertes de nivel_9_2, nivel_5_3 y agachado_9_2, partiendo de la cámara '
    'de la muerte anterior de la prueba, no de vida_nueva'),
 'inl_YawDiff': ('', '', '', SIN + '; solo la persecución (CAM_CHASE), que no se pone nunca'),
 'Camera_UpdateLookAt': ('igual', t('camera_vista_animada') + ' (2047 pasos en CAM_ANIM, con la matriz del objeto cámara del nativo)', '', PRIMERA),
 'Camera_Follow': ('igual', t('camera_vista_animada') + ' (2047 pasos en CAM_ANIM: el ojo no baja de 0x55 sobre el suelo)', '', PRIMERA),
 'Camera_SetTarget': ('', '', '', 'sin efecto que comparar: %d llamadas, una por cámara al empezar cada corrida; las 31 de las grabaciones, desde '
    'CreateCameraAndPlayer(s), con look NULL y el jugador de objetivo; el port no tiene objeto cámara en primera persona: la cámara es la del jugador (app::camara)' % total('Camera_SetTarget')),
 'Camera_BuildMatrix': ('arreglado', t('camera_build_matrix') + ' (58126 matrices iguales, 2064 de la cámara de la muerte); ' + t('camara_de_la_muerte') + ' (2064 pasos, 10320 puntos en pantalla y la matriz del oyente)',
    '0d78df7', ''),
 'Camera_UpdateView': ('', '', '', 'P: el ojo, la mirada y la matriz los comparan ' + t('camera_build_matrix', 'camara_de_la_muerte')
    + '; el volumen de vista (View_BuildFrustum) no tiene equivalente: ' + DIV_NIVEL),
 'DrawCtx_SetViewSize': ('', '', '', 'P: %d llamadas, todas desde InitDisplay, con el área de 0x21C × 0xF0 de LEVEL2P; solo la usa el recorte '
    'de la OT (inl_TriOnScreen) y el port recorta con la GPU' % total('DrawCtx_SetViewSize')),
 'DrawCtx_SetEnvs': ('', '', '', 'P: entornos de dibujo y de pantalla del doble búfer de la PS1 (una llamada por corrida, desde InitDisplay); el port '
    'dibuja con wgpu y no tiene VRAM de pantalla'),
 'InitDisplay': ('', '', '', 'P: %d llamadas, una por corrida (en las grabaciones, 27 de level_entry con 512 × 240 y 2 de level2p_entry con 512 × 120, '
    'todas con proyección 400); '
    'la proyección es la de render::TAN_HALF_FOV_Y, y ' % total('InitDisplay') + t('moon_draw', 'camara_de_la_muerte')
    + ' comparan los píxeles del port con los de la GTE del nativo con esa H; los búferes de la PS1 no tienen equivalente'),
 'DrawFrame': ('', '', '', OT + '; el orden del fotograma (cielo, textos, objetos, HUD) lo hace app con pasadas de wgpu'),
 'inl_StripVisible': ('', '', '', SIN + '; solo Compartment_DrawWire, con el truco CHEAT_WIREFRAME (main_loop.c:982), que el port no tiene '
    '(divergencia declarada «Pantallas de la shell que faltan»: sin trucos ni dibujo en alambre)'),
 'Compartment_DrawWire': ('', '', '', SIN + '; dibujo en alambre de g_TspDebugDraw, que solo pone el truco CHEAT_WIREFRAME (main_loop.c:982 y '
    'level2p/main_loop.c:946); el port no tiene trucos (divergencia declarada «Pantallas de la shell que faltan»)'),
 'Flash_Trigger': ('', '', '', 'P: su único efecto es frames = 1, que solo lee Flash_Draw; %d llamadas (en los vectores de las 29 grabaciones, 426 desde Player_Fire y 703 desde '
    'Enemy_Fire; las 2 de cohete_7_1 no tienen vector); en el port, el fogonazo del disparo (sim::armas, sim::enemigo) dura el paso del disparo, como '
    'frames 1 que Flash_Draw gasta en el fotograma siguiente' % total('Flash_Trigger')),
 'Flash_Init': ('igual', t('flash_init') + ' (48 llamadas de Player_SelectWeapon; las 6 de LEVEL2P se saltan porque la traza solo trae al primer '
    'jugador)', '', 'las 79 de Enemy_Create y las 4 de FixedGun_Create no se comparan: el punto es la boca del arma del soldado '
    '(g_EnemyWeapons[slot].barrelTip, game::escenario::armas_enemigo) y el vértice 0x38 de la ametralladora, y el vector no dice qué arma lleva'),
 'Flash_Draw': ('', '', '', OT + '; dibuja la imagen del fogonazo (Sprite_Draw) con gris 0x60 y el ángulo del paso; ' + str(total('Flash_Draw')) + ' llamadas (de las 8700 que guardan los '
    'vectores, 5238 desde Player_Draw, 3103 desde Enemy_Draw y 359 desde FixedGun_Draw); de dónde sale en el arma del jugador lo compara '
    + t('flash_init')),
 'inl_RenderOwner': ('', '', '', OT + '; ' + DIV_OT),
 'inl_OwnerRender': ('', '', '', SIN + '; ' + OT),
 'RenderObj_CalcDepth': ('', '', '', OT + '; calcula la casilla de la OT del modelo; ' + DIV_OT),
 'inl_RootModel': ('', '', '', MODELO),
 'inl_LoadTri': ('', '', '', MODELO),
 'inl_Copy3': ('', '', '', MODELO),
 'inl_AddTri': ('', '', '', MODELO),
 'inl_InitScratch': ('', '', '', MODELO),
 'inl_OwnOtZ': ('', '', '', SIN + '; ' + OT),
 'RenderObj_DrawTris': ('', '', '', MODELO + '; las caras que se descartan por la GTE (plano cercano, fuera de pantalla): «Recorte por el plano cercano»'),
 'RenderObj_DrawSkinMesh': ('', '', '', SKIN),
 'RenderObj_DrawSkinMeshAlpha': ('', '', '', SIN + '; ' + SKIN),
 'inl_InitScratchPart': ('', '', '', MODELO),
 'RenderObj_DrawPartTris': ('', '', '', MODELO),
 'inl_MaxS16': ('', '', '', MODELO),
 'inl_OtClamp': ('', '', '', SIN + '; ' + OT),
 'inl_OtMax': ('', '', '', OT + '; ' + DIV_OT),
 'inl_Or': ('', '', '', MODELO),
 'RenderObj_Draw': ('', '', '', MODELO + '; qué modelos se dibujan (distancia de visión) lo decide Obj_BoundsInView, de otra tanda'),
 'RenderObj_DrawSkinned': ('', '', '', SKIN),
 'RenderObj_DrawSkinnedTwoPass': ('', '', '', SKIN),
 'Moon_InitPrims': ('igual', t('moon_draw') + ' (los tres primeros vértices de la luna, de su altura y su distancia, en el píxel del nativo)', '', ''),
 'Moon_Draw': ('arreglado', t('moon_draw') + ' (en todas las llamadas: en las 4815 en que el nativo la enlaza en la OT, ots[][510], la luna en '
    'su píxel; en las 15915 en que no, moon_mesh da None; 1 a menos del 1 % del borde del alcance de la GTE no se exige)', 'ff92751; 3efafdd', ''),
 'Sky_DrawStars': ('', '', '', OT + '; las estrellas que dibuja las compara ' + t('stars_init')
    + '; su brillo al azar va con otro generador: divergencia declarada «Dos generadores aleatorios»'),
 'Stars_Init': ('igual', t('stars_init') + ' (49 llamadas, 24989 palabras de g_StarPos y la semilla después)', '', ''),
 'InitMoon': ('', '', '', 'P: %d llamadas (las 40 con vector, desde InitNewLife); prepara las primitivas de Moon_InitPrims con la altura y la distancia de la escena, '
    'que compara ' % total('InitMoon') + t('moon_draw')),
 'Sky_InitGradient': ('', '', '', 'P: %d llamadas (las 40 con vector, desde InitNewLife); prepara las primitivas del degradado (su geometría está en cielo.wgsl, sin '
    'equivalente en Rust); los colores que les pone Sky_FillGradient los compara ' % total('Sky_InitGradient') + t('sky_fill_gradient')),
 'Sky_FillGradient': ('igual', t('sky_fill_gradient') + ' (22544 llamadas, 2424 palabras de color de g_SkyBands)', '', ''),
 'Sky_FillGradientAlt': ('igual', t('sky_fill_gradient_alt') + ' (1799 llamadas, 6788 palabras, 133 relámpagos y 19 truenos)', '', ''),
 'Sky_DrawGradient': ('', '', '', OT + '; enlaza las bandas en la OT; sus colores los compara ' + t('sky_fill_gradient', 'sky_fill_gradient_alt')),
 'Fatal_ShowCode': ('', '', '', SIN + '; pantalla de error fatal'),
 'inl_NodeInView': ('', '', '', CULL),
 'inl_CullNode': ('', '', '', SIN + '; ' + CULL),
 'inl_CullNodeMask': ('', '', '', CULL),
 'inl_InitCullView': ('', '', '', CULL),
 'Compartment_CullTree': ('', '', '', CULL),
 'Compartment_Draw': ('', '', '', OT + '; ' + DIV_NIVEL),
 'Decal_InitPrim': ('igual', t('decal_init_prim') + ' (592 primitivas: código, gris, UV, CLUT y página, app::primitiva_marca)', '', ''),
 'inl_TriDepth': ('', '', '', OT + '; la casilla de la OT de las marcas; divergencia declarada «Las marcas de bala»'),
 'inl_TriVisible': ('', '', '', OT + '; si se ve la marca (NCLIP, profundidad, en pantalla): el port deja la cara y la pantalla a la GPU; '
    'divergencias declaradas «Las marcas de bala» y «Recorte por el plano cercano»'),
 'Decals_Draw': ('', '', '', OT + '; proyecta las marcas y las adelanta 0x23 en la OT: divergencia declarada «Las marcas de bala»; la primitiva la compara '
    + t('decal_init_prim')),
 'ObjDef_InitFromTSP': ('igual', t('objdef_init_from_tsp') + ' (196 llamadas: vértices, zonas, nodos, índices, triángulos y normales de 132 zonas)', '', ''),
 'StartCompartmentStream': ('', '', '', SIN + '; carga en segundo plano de compartimentos; ' + DIV_NIVEL),
 'FinishCompartmentLoad': ('', '', '', SIN + '; ' + DIV_NIVEL),
 'Compartment_LoadNow': ('igual', t('objdef_init_from_tsp') + ' (los 12 compartimentos de cada nivel, en su orden, con el TSP que lee el port)', '', ''),
 'DeleteTSPFile': ('', '', '', SIN + '; ' + DIV_NIVEL),
 'VisNode_Contains': ('', '', '', CULL),
 'VisNode_Find': ('', '', '', CULL),
 'VisTree_FindAt': ('', '', '', CULL),
 'Compartment_VisAtCamera': ('', '', '', CULL),
 'Scene_VisAtCamera': ('', '', '', CULL),
 'Vec_Normalize': ('', '', '', 'P: normaliza los planos del volumen de vista; ' + DIV_NIVEL),
 'Plane_Init': ('', '', '', 'P: 6 planos del volumen de vista por nivel (desde View_Init); ' + DIV_NIVEL),
 'Plane_Delete': ('', '', '', SIN + '; ' + DIV_NIVEL),
 'Plane_FromPoints': ('', '', '', 'P: los planos del volumen de vista; ' + DIV_NIVEL),
 'View_Init': ('', '', '', 'P: crea la vista de recorte del objeto cámara (una por cámara); ' + DIV_NIVEL),
 'View_Delete': ('', '', '', SIN + '; ' + DIV_NIVEL),
 'View_BuildFrustum': ('', '', '', 'P: el volumen de vista; ' + DIV_NIVEL),
 'Plane_CalcD': ('', '', '', 'P: los planos del volumen de vista; ' + DIV_NIVEL),
 'Tri_Subdivide': ('', '', '', asm('Tri_Subdivide') + '; parte los triángulos cercanos del compartimento; ' + OT + '; divergencia declarada «Recorte por el plano cercano»'),
 'Tri_SubdivideMulti': ('', '', '', asm('Tri_SubdivideMulti', '_caso') + '; ' + OT + '; divergencia declarada «Recorte por el plano cercano»'),
 'Tri_Emit': ('', '', '', asm('Tri_Emit') + '; escribe y enlaza en la OT los subtriángulos; ' + OT + '; ' + DIV_OT),
 'Compartment_DrawPolys': ('', '', '', OT + '; ' + DIV_OT + ', «La niebla» y «Se dibuja el nivel entero»; la geometría la lee el port del TSP ('
    + t('objdef_init_from_tsp') + ')'),
 'CompTri_Project': ('', '', '', asm('CompTri_Project') + '; proyecta y descarta los triángulos del compartimento para la OT; ' + OT + '; ' + DIV_OT + ' y «Se dibuja el nivel entero»'),
 'CompTri_Shade': ('', '', '', asm('CompTri_Shade') + ', solo con una luz dinámica encendida; ' + OT + '; divergencia declarada «La luz dinámica no quema»'),
 'Comp_BoxOverlap': ('', '', '', asm('Comp_BoxOverlap') + ', solo con una luz dinámica encendida (caja del nodo contra la de la luz, para CompTri_Shade); ' + OT + '; divergencia declarada «La luz dinámica no quema»'),
 'Compartment_CullTreeAsm': ('', '', '', CULL),
 'Skin_TransformBones': ('', '', '', 'asm con argumentos en registros: %d llamadas, y %d de su cuerpo de asm traducido (asm_Skin_TransformBones, '
    'tools/nativo/build/traductor.rs) en %d corridas; el vector no trae la pose, la matriz del padre (en la pila de x86) ni el modelo, y de '
    'g_SkinScratch solo da las palabras que cambian; solo pone los vértices de las mallas que se dibujan (P: fase de imagen); su gemela en C '
    '(inl_SkinTransform) la compara con pose::skin tools/oraculo/tests/t1_m13.rs' % (total('Skin_TransformBones'),
    sum(v[0] for v in ASM_TXT['Skin_TransformBones'].values()), len(ASM_TXT['Skin_TransformBones']))),
 'Quat_ToMatrix': ('', '', '', asm('Quat_ToMatrix') + ', siempre desde el asm de Skin_TransformBones (skin_asm.h:32, su única llamada), con los argumentos en '
    'registros, que el registro de vectores no recoge; Skin_TransformBones solo pone los vértices de las mallas que se dibujan (P: fase de imagen). '
    'Las matrices de cuaternión que llegan a la simulación (articulación de la cámara, acoples, la vista de los soldados) las hace en C '
    'inl_QuatToMatrix (camera.c:105, enemy_attach.c:105, ai_sight.c), y esa es la que compara con pose::quat_matrix, la única del port, '
    'tools/oraculo/tests/t1_m13.rs; que el asm dé las mismas matrices que inl_QuatToMatrix no se compara: solo cambiaría el dibujo'),
 'Ot_Splice': ('', '', '', OT + '; empalma la OT de un modelo en la del fotograma; ' + DIV_OT),
 'Ot_CheckLoop': ('', '', '', SIN + '; depuración de la OT; ' + OT),
}

# Lo que se añade a equivalente_port (ruta, nombre).
EXTRA = {
 'Camera_StepOffsets': [('crates/sim/src/camara.rs', 'acercar')],
 'Camera_FromAnim': [('crates/sim/src/camara.rs', 'metas')],
 'Camera_ResetOffsets': [('crates/sim/src/camara.rs', 'desplazamientos_iniciales'), ('crates/sim/src/camara.rs', 'desplazamientos_al_morir')],
 'Camera_PoseModel': [('crates/sim/src/escenario.rs', 'junta')],
 'Camera_UpdateLookAt': [('crates/sim/src/camara.rs', 'vista_animada')],
 'Camera_Follow': [('crates/sim/src/camara.rs', 'vista_animada')],
 'Camera_BuildMatrix': [('crates/sim/src/camara.rs', 'matriz_vista'), ('crates/app/src/lib.rs', 'camara_de_puntos')],
 'Camera_UpdateView': [('crates/app/src/lib.rs', 'camara_de_puntos')],
 'Camera_Init': [('crates/app/src/lib.rs', 'distancia_vision')],
 'Camera_Create': [('crates/game/src/partida.rs', 'vida_nueva')],
 'Flash_Init': [('crates/game/src/escenario.rs', 'armas')],
 'Decal_InitPrim': [('crates/app/src/efectos.rs', 'primitiva_marca')],
 'Stars_Init': [('crates/sim/src/cielo.rs', 'estrellas')],
}


def defs(ruta, nombre):
    L = open(os.path.join(REPO, ruta), encoding='utf-8').read().split('\n')
    defn = re.compile(r'\b(fn|const|struct|enum|static|type|mod)\s+' + re.escape(nombre) + r'\b')
    return [i + 1 for i, l in enumerate(L) if defn.search(l)]


def cita(ruta, linea, nombre):
    ds = defs(ruta, nombre.split('::')[-1])
    assert ds, (ruta, nombre)
    mayores = [x for x in ds if x >= linea]
    return '%s:%d (%s)' % (ruta, (mayores or ds)[0], nombre)


txt = open(R, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
campos = list(filas[0].keys())
n = 0
for f in filas:
    if f['tanda'] != 'T8':
        continue
    fn = f['funcion']
    res, pr, com, exc = D[fn]
    f['ejecucion'] = ej[fn]
    f['resultado'] = res
    f['prueba'] = pr
    f['commit'] = com
    f['excepcion'] = exc
    eq = f['equivalente_port'].strip()
    partes = [] if eq == 'ninguno' else [p.strip() for p in eq.split('; ')]
    nuevas = []
    for p in partes:
        m = re.match(r'([\w/.-]+\.rs):(\d+) \(([\w:]+)\)$', p)
        assert m, (fn, p)
        nuevas.append(cita(m.group(1), int(m.group(2)), m.group(3)))
    for ruta, nombre in EXTRA.get(fn, []):
        c = cita(ruta, 1, nombre)
        if c not in nuevas:
            nuevas.append(c)
    if nuevas:
        f['equivalente_port'] = '; '.join(nuevas)
    n += 1
assert n == 98, n
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in txt else '\n')
w.writeheader()
w.writerows(filas)
open(R, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('filas', n)
