# Las filas de T6 de funciones.csv: ejecucion, resultado, prueba, commit, excepcion. Solo esas columnas y solo
# las filas con tanda T6.
import csv, io, json, re, sys
B = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/'
CSV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
COMP = json.load(open(B + 'comparadas.json'))           # f -> [total, antes del corte de los guiones, corridas]
ANTES = {}
for l in open(B + 'antes_de_diferir.txt', encoding='utf-8'):
    m = re.match(r'(\S+): (\d+) llamadas, (\d+) antes de diferir \((\d+) grabaciones\)', l)
    if m: ANTES[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
COB = {}
for l in open(B + 'cobertura.txt', encoding='utf-8'):
    p = l.split()
    if len(p) >= 3:
        COB[p[0]] = [(x.split(':')[0], int(x.split(':')[1].split('@')[0]), int(x.split('@')[1])) for x in p[3:]]
EXTRA = ['apuntar_1_1', 'apuntar_level2p_12_1', 'apuntar_stick_1_1', 'arma_fija_9_4', 'lanzar_stick_1_1', 'level2p_12_1']

def ejecucion(f):
    v = COB.get(f, [])
    niv = [x for x in v if x[0] not in EXTRA]
    ext = [x for x in v if x[0] in EXTRA]
    if not v:
        return 'ninguna llamada en los 22 niveles ni en las 6 grabaciones de más'
    t = ''
    if niv:
        g, n, p = max(niv, key=lambda x: (x[1], -x[2]))
        t = f'nivel_{g}: {n} llamadas, primera en el paso {p} ({sum(x[1] for x in niv)} en {len(niv)} niveles)'
    else:
        t = 'ninguna en los 22 niveles'
    if ext:
        t += '; ' + ', '.join(f'{g}: {n}' for g, n, _ in ext)
    return t

PROPS = {}
for l in open(B + 'antes_props.txt', encoding='utf-8'):
    m = re.match(r'(\S+): (\d+) llamadas, (\d+) antes de diferir \((\d+) grabaciones: ([^)]*)\)', l)
    if m: PROPS[m.group(1)] = (int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(5))

def antes(f):
    if f in PROPS:
        a = PROPS[f]
        return (f'replay oraculo ({a[1]} llamadas antes de diferir, en {a[2]} grabaciones: {a[3]}; contando como diferencia '
                f'también la primera de cualquier objeto del escenario, t6/antes_props.py)')

    a = ANTES.get(f)
    return f'replay oraculo ({a[1]} llamadas antes de diferir, en {a[2]} grabaciones)' if a else 'replay oraculo'

def guiones(f, extra=''):
    t, d, k = COMP[f]
    a = ANTES.get(f, (0, 0, 0))
    s = (f'tools/oraculo/tests/t6_m05.rs::guiones_eventos y ::guiones_estado: de sus {t} llamadas, {d} (en {k} corridas) '
         f'caen antes del corte de cada corrida, el tramo en que se comparan los sucesos de guion que corre el port '
         f'(mensaje, objeto, entidad, quién lo manda y si es directo) y el estado de los guiones (entidades creadas y '
         f'muertas, objetivos, texto, alarma, nivel ganado) con los del nativo; replay oraculo ({a[1]} antes de diferir)')
    return s + (f'. {extra}' if extra else '')

CERO = 'sin ejecutar: ninguna llamada en las 28 corridas del nativo (22 niveles y 6 grabaciones de más)'
TRAS = ('solo después de la primera diferencia: sus {n} llamadas son de 5_1 en el paso 1360 (el guion de la entidad que '
        'borra un objeto con una explosión), después del corte de 5_1 en los guiones (448: la bala del jugador da en un '
        'soldado en el nativo y en el objeto de la entidad 48 en el port, que le manda un HURT; el jugador va por otro sitio desde el paso 3) y de la primera diferencia de objetos (paso 3)')
GU = '2a0ffa3, 1360cba'
R = {}   # f -> (resultado, prueba, commit, excepcion)
def igual_g(f, extra='', c=GU): R[f] = ('igual', guiones(f, extra), c, '')
def igual_r(f, extra='', c=''): R[f] = ('igual', antes(f) + (f'. {extra}' if extra else ''), c, '')
def exc(f, motivo): R[f] = ('', '', '', motivo)

# --- Guiones y mensajes con llamadas antes del corte.
for f in [ 'Script_FlagAddr', 'Script_FindIndex', 'Obj_SetScriptFlags', 'MsgSys_Init',
          'MsgSys_Shutdown', 'MsgSys_ProcessNextMessage', 'Msg_SendMessageDirectly', 'Msg_Initialize',
          'inl_HandlerRefersTo', 'UnregisterObjectMessages', 'CreateHandlerRegData', 'FreeHandlerRegData',
          'AllocateHandlerRegistration', 'FreeHandlerRegistration', 'RegisterMessage', 'UnregisterMessage',
          'inl_ScriptPeek', 'GetHandlerRec',
          'Func_RegisterMsg', 'Func_UnregisterMsg', 'Func_SendMsg', 'Func_SetScriptFlags', 'Func_Spawn', 'Func_SetLevelState',
          'Func_AddObjective', 'SpawnEntityDef', 'SpawnEntityPickup',
          'Entity_Spawn', 'Scene_InitEntityScripts', 'Scene_ClearSpawned', 'Trigger_SendEnterPlayer', 'Trigger_SendEnterOther',
          'Trigger_OnEnter', 'Trigger_SendLeavePlayer', 'Trigger_OnLeave', 'Obj_UpdateTriggers', 'Obj_FindTriggers',
          'Obj_CheckTriggers', 'Obj_PlaceAtEntity', 'Player_PlaceAtStart', 'inl_SetPrevPos',
          'inl_SetPrevRot', 'FindPlayerStart']:
    igual_g(f)
igual_g('Entity_SpawnOnce', 'La rama de la entidad ya creada (ENT_SPAWNED) no corre: en las 398 llamadas de los vectores la entidad aún no estaba creada, y el port sin esa comprobación pasa igual (t6/mut, crear_siempre)')
igual_g('Level_SetState', 'Solo corren las órdenes 1 (la música, que no se compara) y 2 (los objetivos primarios, g_bPrimaryObjectivesComplete): con la 2 cambiada falla (t6/mut, primarios_mas_1). La 0 (niebla), la 3 (nivel ganado) y la 4 (alarma) no salen en ninguna de las 70 llamadas')
igual_g('Script_Run', 'Ramas que no se distinguen en los tramos comparados: las banderas del guion (SCOPE_SCRIPT_FLAG; con el índice cambiado pasa, t6/mut bandera_guion_otra) y el < entero con los dos iguales (menor_o_igual_entero). Con las banderas del objeto o la entidad cambiadas, o sin correr los mensajes directos, falla')
for _f in ['Msg_Send', 'SendMessage']:
    igual_g(_f, 'Ningún guion atiende MSG_TICK en los tramos comparados (los sucesos de la cola del nativo son los mensajes 3, 120, 27, 92, 21, 20, 153 y 109), así que el reloj de los guiones no se distingue: con él un paso tarde o cada 11 pasos las pruebas pasan (t6/mut, tic_*); lo demás de mandar sí: con el registro nuevo al final de la lista, o sin quitar registros, fallan')
igual_g('QueueMessage', 'La rama del destinatario, el emisor o el otro objeto que muere no corre: Obj_IsDying da 0 en sus 204 llamadas (oraculo_moh/t6d); la cola llena tampoco (195 de 195 devuelven 1). Con el registro nuevo al final de la lista o sin quitar registros, guiones_eventos falla')
igual_g('inl_ScopeObj', 'Los guiones de los tramos comparados solo leen el ámbito propio (scope 0 en las 1657 llamadas guardadas): con el del que manda y el del otro cambiados pasa (t6/mut, ambito_envia_otro); con el propio leyendo el objeto del otro falla (ambito_propio_otro)')
igual_g('inl_ScopeEntity', 'Los guiones de los tramos comparados solo leen el ámbito propio (scope 3, el disparador que atiende, en las 1657 llamadas guardadas): con el propio leyendo la entidad del que manda falla (t6/mut, ambito_entidad_otra)')
R['MsgSys_Shutdown'] = ('igual', guiones('MsgSys_Shutdown', 'La vida nueva no manda MSG_REMOVED: los manejadores de REMOVED del disco solo usan las órdenes 1, 2, 7 y 12, cuyo efecto vacía MsgSys_Shutdown (docs/divergencias.md, 1360cba)'), GU, '')
exc('MsgEvent_HasReceiver', 'solo en vacío: devuelve 1 en todas sus llamadas: las 176 de las 28 corridas, que corren los 176 sucesos de la cola del nativo que compara guiones_eventos, y las 195 de las 29 grabaciones de grabaciones/oraculo en la corrida con todas las llamadas (oraculo_moh/t6d). Con Mundo::atiende cambiado (cualquier registro del mensaje vale, o sin mirar si el objeto sigue, o sin atender el mensaje 0) las pruebas pasan (t6/mut, atiende_*): no hay llamada que lo distinga')
exc('Obj_IsDying', 'solo en vacío: devuelve 0 en todas sus llamadas (las 204 de las 29 grabaciones de grabaciones/oraculo, en la corrida con todas las llamadas, oraculo_moh/t6d): QueueMessage nunca encuentra un destinatario, un emisor ni otro objeto que muera. Con Mundo::mandar sin mirar si el objeto sigue, las pruebas de los guiones pasan (t6/mut, mandar_a_muertos)')
exc('inl_HandleValid', 'solo en vacío: el handle es válido en todas sus llamadas (las 29 de las 29 grabaciones de grabaciones/oraculo, oraculo_moh/t6d, devuelven el objeto). Con Mundo::atiende sin mirar si el objeto sigue, las pruebas de los guiones pasan (t6/mut, atiende_muertos)')
exc('Obj_NotifyTriggers', 'solo en vacío: sus 11 llamadas antes de los cortes de los guiones (level2p_12_1 y apuntar_level2p_12_1, desde el paso 215) no encuentran ningún volumen con acción: Trigger_SendAction no corre en ellas, y el port tampoco manda nada (guiones_eventos). Las 2 de arma_fija_9_4 (paso 240) que sí lo encuentran son después de su corte (135)')
exc('inl_HandlerRefersTo', 'solo en vacío: en el C solo la llama UnregisterObjectMessages (script.c:468 y 502), y en el port es la condición de Guiones::olvidar. Como en UnregisterObjectMessages, un registro que queda de un objeto borrado no se usa nunca en las corridas: con la condición siempre verdadera sin el filtro (refiere_sin_filtro) o siempre falsa (refiere_nunca), guiones_eventos, guiones_estado y replay oraculo pasan (oraculo_moh/t6r/mut, revisión T6R E1)')
exc('inl_SetPrevPos', 'sin equivalente: Player_PlaceAtStart (spawn.c:421) pone prevPos = pos, y Obj_SavePrevPos lo vuelve a poner al empezar el primer Obj_Move del jugador (objects.c:1507), así que el valor solo vive hasta ese primer paso. En el C lo leen anim.c:636 (Ai_FollowPath, del soldado), camera.c:614-628 (la cámara de persecución, que mira cuánto se movió el jugador), player.c:160 y 240 (la cámara de la muerte), obj_collide y los proyectiles (prevPos del propio objeto, tras Obj_SavePrevPos). El port no guarda prevPos del jugador: su movimiento usa la posición de antes del paso en el propio paso, y la cámara va en el ojo sin seguimiento (divergencia declarada «Cámara sin retraso»). No hay código que mutar (revisión T6R E2)')
exc('inl_SetPrevRot', 'sin equivalente: igual que inl_SetPrevPos, con prevRot (spawn.c:422). Lo leen los hijos de un objeto (objects.c:1003, el giro del padre en el paso) y la cámara de la muerte (player.c:161 y 241), siempre tras el Obj_SavePrevPos del primer paso. El port no guarda prevRot del jugador; no hay código que mutar (revisión T6R E2)')
exc('UnregisterObjectMessages', 'solo en vacío: quita los registros que nombran al objeto que se borra (Obj_Delete, después de su MSG_REMOVED); un registro que queda de un objeto borrado no se usa nunca, porque QueueMessage no encola para un destinatario que muere (script.c, tras la cola llena; Mundo::vive en el port), un filtro por quién con el objeto borrado ya no casa (Handle_IsObject) y el handle no se reutiliza. Lo único que se vería es el tope de registros (REGISTROS), que no se alcanza en ninguna de las 28 corridas. Con el port cambiado para no quitar nada (Guiones::olvidar vacío) guiones_eventos y guiones_estado pasan igual (t6/mut, olvidar_nada): no hay prueba que pueda distinguirlo. El port sigue al C: quita los registros del objeto y los que lo tienen de filtro')
R['Trigger_SendAction'] = ('', '', '', 'solo después de la primera diferencia: sus 4 llamadas son de arma_fija_9_4 en el paso 240, después de su corte en los guiones (135, la cola de aparición) y de su primera diferencia de estado; las 11 llamadas de Obj_NotifyTriggers antes de los cortes (level2p_12_1 y apuntar_level2p_12_1) no encuentran volúmenes con acción, y el port tampoco manda nada (guiones_eventos)')
# El jugador corre el guion de su entidad de inicio.
ARR = ('Arreglo 1360cba: el jugador no corría el guion de su entidad de inicio (ETYPE_START con var5 = su número, '
       'que en todos los niveles registra los manejadores 8, 9, 13, 14, 47-50, 102, 108 y 157). Sin el arreglo, '
       'guiones_eventos falla en las 28 corridas: el primer suceso del nativo, el INIT del jugador, no está en el port '
       '(worktree oraculo_moh/worktrees/t6_jugador sobre 2a0ffa3, t6/demo_jugador_antes.log)')
R['CreateCameraAndPlayer'] = ('arreglado', guiones('CreateCameraAndPlayer', ARR), '2a0ffa3, 1360cba, 38e0339', '')
R['SpawnEntity'] = ('arreglado', guiones('SpawnEntity', ARR), '2a0ffa3, 1360cba, 38e0339', '')
# --- Después del corte.
for f in ['Script_DeleteObj', 'SpawnEffect', 'RunQuery', 'Query_IsDead', 'Func_DeleteObj', 'Func_Effect', 'Func_Query']:
    exc(f, TRAS.format(n=COMP[f][0]))
# --- Sin llamadas.
for f in ['ScriptSound_Stop', 'Entity_HasTag', 'Objective_Remove', 'Objective_Complete', 'ScriptTexAnim_Step',
          'ScriptTexAnim_SetFrame', 'Objective_IsDone', 'Query_IsPlayer', 'Obj_SetGoal', 'Tim_UploadCount', 'LoadTexture',
          'ObjDef_RelocVerts', 'SceneFree_Stub', 'CreatePlayer_Stub', 'Alarm_Create', 'Alarm_Update', 'Alarm_OnDelete',
          'Alarm_Start', 'Compartment_Free', 'Scene_OnDelete', 'CompStream_IsLoaded', 'CompStream_NotWanted',
          'CompStream_SetZone', 'DebugPrintf', 'Script_PushVarClass1', 'Script_PushVarClass2', 'Script_PushVarClass3',
          'Script_PushVarClass4', 'Script_PushVarClass5', 'Script_PushVarClass6', 'Script_PushVar', 'MsgSys_PendingCount',
          'MsgSys_ProcessPendingMessages', 'Func_SendMsgTo', 'Func_StopSound', 'Func_RemoveObjective',
          'Func_CompleteObjective', 'Func_IsObjectiveDone', 'Func_StepTexAnim', 'Func_SetTexAnimFrame', 'Func_HasTag',
          'Func_ShareTag', 'Func_SetGoal', 'SpawnQueue_Flush', 'Trigger_InSphere', 'Trigger_SendLeaveOther']:
    exc(f, CERO)
# --- Sonido y texto de guion (P).
SND = ('P: la única llamada (3_2, paso 11) pide la voz banco 0, muestra 50, volumen 0x10000, tono 0x10000 con azar 6553 '
       'sin bucle; el port pide la misma en el paso 11 (sonido_guion), pero el comparador P la ve en el paso 12 en el '
       'nativo, porque el nativo corre ese guion en la espera del VSync (MsgSys_ProcessNextMessage en Frame_IdleStep), '
       'después de volcar el paso 11: es la primera diferencia de sonidos de nivel_3_2.estado. La voz es la misma; el paso '
       'en que el comparador la cuenta, no')
exc('ScriptSound_Play', SND); exc('Func_PlaySound', SND)
TXT = ('P: el texto de guion es de pantalla (la línea y su altura, ShowScriptText): la única llamada (3_2, paso 11) la '
       'dibuja la aplicación (hud.rs); el estado que deja (ScriptTextY) lo compara guiones_estado')
exc('ShowScriptText', TXT); exc('Func_ShowText', TXT)
# --- Pruebas V de T6.
V2 = 'd0f256b'
R['Entity_ShareTag'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::entity_share_tag (11328 llamadas comparadas: sim::guion::comparten_etiqueta con las entidades de los objetos o de la llamada y su filtro)', V2, '')
R['Trigger_Contains'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::trigger_contains (79718 llamadas comparadas: sim::guion::contiene con el punto y la entidad de la llamada; el radio es siempre 0)', V2, '')
R['Trigger_InCylinder'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::trigger_in_cylinder (66022 llamadas comparadas: sim::guion::contiene con un cilindro de ese centro y esas medidas)', V2, '')
R['Trigger_InBox'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::trigger_in_box (13696 llamadas comparadas: sim::guion::contiene con la caja de la entidad). La segunda prueba, la de la caja girada, no decide en ninguna llamada: sin ella, o con el giro al revés, la prueba pasa (t6/mut, caja_sin_giro y caja_giro_al_reves); con la media x a la cuarta parte fallan 3605', V2, '')
R['Objective_Add'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::objective_add (123 llamadas comparadas: Guiones::objetivo con la lista del nativo seguida por sus mem; la lista que queda, ids y textos)', V2, '')
R['Scene_UpdateAnimColors'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::scene_update_anim_colors (47480 llamadas comparadas: ColoresAnimados::paso con las listas del disco y el índice, el color y el contador del nativo seguidos con sus mem)', V2, '')
R['Scene_Update'] = ('igual', 'tools/oraculo/tests/t6_m05.rs::scene_update (28 llamadas comparadas, una por corrida: el resto son de Scene_UpdateAnimColors, que es lo único que hace)', V2, '')
# --- Carga (subagente A, t6_carga.rs).
CG = 'f39eccb'
def carga(f, test, n, que):
    R[f] = ('igual', f'tools/oraculo/tests/t6_carga.rs::{test} ({n} llamadas comparadas: {que}; con el port cambiado falla, t6c/mut)', CG, '')
carga('SceneDef_RelocAnims', 'scene_def_reloc_anims', 34, 'las animaciones de assets::bsd::skel frente a los punteros que deja el nativo, pasados a índices')
carga('SceneDef_RelocAnimKeys', 'scene_def_reloc_anim_keys', 34, 'las claves y sus datos')
carga('SceneDef_RelocBones', 'scene_def_reloc_bones', 34, 'los huesos, hijos y hermanos')
carga('SceneDef_RelocSkinMeshes', 'scene_def_reloc_skin_meshes', 34, 'las mallas con esqueleto y sus polígonos')
carga('SceneDef_RelocSkinVertSets', 'scene_def_reloc_skin_vert_sets', 34, 'los conjuntos de vértices')
carga('SceneDef_RelocSkinVertGroups', 'scene_def_reloc_skin_vert_groups', 34, 'los grupos de vértices')
carga('LoadPropertySets', 'load_property_sets', 28, 'las listas de propiedades')
carga('ObjDef_Relocate', 'obj_def_relocate', 1018, 'las ObjDef: huesos, programas, animaciones, piezas; corners y throwPoint no salen en los vectores')
carga('Entity_RelocBase', 'entity_reloc_base_', 3621, 'la cabecera de cada entidad')
carga('Entity_RelocClass2', 'entity_reloc_class2', 576, 'la extensión de clase 2')
carga('Entity_RelocClass3', 'entity_reloc_class3', 957, 'la extensión de clase 3')
carga('Entity_RelocClass6', 'entity_reloc_class6', 289, 'la extensión de clase 6')
carga('Scene_InitEntities', 'scene_init_entities_', 28, 'la tabla de entidades')
carga('LoadPaths', 'load_paths', 26, 'los caminos')
R['FindPlayerStart'] = ('igual', 'tools/oraculo/tests/t6_carga.rs::find_player_start (30 llamadas comparadas: game::nivel::Nivel::inicio, posición y ángulos) y ' + guiones('FindPlayerStart'), CG + ', ' + GU, '')
carga('Obj_SetBoundsFromBox', 'obj_set_bounds_from_box', 5, 'app::limites_caja; la sexta llamada de BoxProp_Create (1_2, paso 14) se aparta porque monta la caja en la pila con el tamaño de la entidad y el port no tiene esa caja como función')
exc('AlignUp', 'sin equivalente: el port no tiene función propia; usa usize::next_multiple_of de la biblioteca estándar (assets::bsd::guion, sim::guion). tools/oraculo/tests/t6_carga.rs::align_up compara esa expresión con las 35 llamadas (align 2 y 4), pero no hay código del juego que comparar: lo que alinea lo comparan las pruebas de la carga de guiones y entidades')
# --- Carga y escena sin equivalente o de imagen.
exc('Tim_UploadList', 'P: sube las imágenes TIM a la VRAM; el port las sube a la GPU (render); fase de imagen')
exc('SceneDef_LoadSoundBanks', 'P: carga los bancos de sonido en la SPU; el port los lee para su mezclador (assets::taf, app); sin SPU que comparar')
exc('FreeLevelData', 'P: libera la memoria del nivel; el port suelta el nivel al volver a la shell (app); no hay memoria que comparar')
igual_r('LoadScene', 'Lo que reubica lo comparan las pruebas de t6_carga.rs (17 funciones, f39eccb); lo que crea (cámara, jugador y guiones) lo comparan guiones_eventos y guiones_estado. Sin la herencia de los ObjDef (bsd.inherit en cargar_con), replay oraculo cambia en 27 grabaciones (oraculo_moh/t6/rehaz/carga_sin_herencia.log)', CG + ', ' + GU)
exc('Scene_Create', 'sin equivalente propio: crea el objeto escena (su onUpdate, Scene_Update, y su onDraw); el port no tiene objeto escena: Scene_Update se compara (t6_m05.rs::scene_update) y el dibujo es de imagen')
exc('Compartments_LoadInitial', 'sin equivalente: el port carga todas las zonas del nivel al empezar (divergencia declarada «Se dibuja el nivel entero»)')
for f in ['CompStream_Reset', 'CompStream_ListMissing', 'CompStream_ListSpare', 'CompStream_Step']:
    exc(f, 'sin equivalente: la carga de compartimentos por zona; el port tiene todas las zonas cargadas (divergencia declarada «Se dibuja el nivel entero»)')
for f in ['Prim_SelectBuffer', 'Prim_Begin', 'Prim_End']:
    exc(f, 'P: la reserva de primitivas de la tabla de ordenación; el port dibuja en la GPU (render); fase de imagen')
exc('Scene_Draw', 'P: dibuja los compartimentos y las marcas de impacto; el port dibuja en la GPU (render); fase de imagen')
exc('FixedGun_Draw', 'P: dibujo del arma fija (y del fogonazo); el port lo dibuja en la aplicación; fase de imagen')
# --- Objetos del escenario.
exc('Prop_OnTouch', 'solo después de la primera diferencia: antes de diferir solo corre en 3_3 (1405 llamadas), siempre con un personaje que la toca sin culatazo de frente, y vuelve 0 sin tocar nada (los 213 vectores guardados, t6/informe_objetos.md). El daño de las balas y las explosiones corre en 4_2 (paso 1576) y 5_1 (paso 448), después de la primera diferencia de su grabación: allí la bala del jugador da en el objeto en el port y en un soldado en el nativo. Con la mitad del daño en tocar_objeto, replay oraculo cambia en esas dos (t6/mut, toque_objeto_sin_dano), pero ya fuera del tramo igual')
igual_r('Prop_Create', 'replay oraculo compara su posición (la de Obj_PlaceAtEntity, que coloca el objeto donde dice la entidad) y su salud desde que nace: con una unidad más de vida cambia en 1_2, 2_2 y otras (t6/mut, vida_prop); con el objeto movido en add_objeto no cambia, porque colocar_en_entidad lo vuelve a poner. Las diferencias de pos.y de 3_2 y 5_4 son de la búsqueda del suelo (divergencias declaradas «El suelo con varias zonas» y «todas las zonas»)')
R['FixedGun_Update'] = ('arreglado', 'tools/oraculo/tests/t6_m05.rs::fixed_gun_update_cabeceo (39 llamadas comparadas: el cabeceo del arma, obj->rot.x, y la altura a la que mira la cámara, lookGoal.y, en la grabación arma_cabeceo_9_4) y ' + antes('FixedGun_Update') + '. Arreglo 80c43f7: el port solo cabeceaba con mirar (triángulo y la cruceta o el stick derecho); el C lee AXIS_PITCH sin el botón que lo habilita (CtlDigitalUpdate(pad, AXIS_PITCH, 0)), luego el stick derecho y luego el izquierdo (CtlAxisValueWith(pad, 0, 2, 0)), prop.c:328-334; y apuntaba a 200 justos en planta, donde el C usa SquareRoot0 del cuadrado de lookGoal (199). El disparo del arma no sale en ninguna grabación: con el arma sin disparar nunca, replay oraculo no cambia (t6/mut, arma_fija_sin_disparo). Sin el arreglo fallan 38 de 39, la primera en el paso 243: rot.x nativo 196608, port 0 (worktree oraculo_moh/worktrees/t6_cabeceo, t6/demo_cabeceo_antes.log). El orden jugador/arma (MANNED un paso antes, la posición del jugador subido un paso tarde) va en la divergencia «El jugador se mueve antes que los soldados» (44a2af7)', '80c43f7, 44a2af7', '')
exc('FixedGun_OnTouch', 'sin equivalente: vuelve siempre Obj_Collide(...) != 0 sin más efecto, y en las 109 llamadas de las 28 corridas vuelve 0 (el toque del jugador con el arma va por Player_OnDamage, que compara T3)')
igual_r('FixedGun_Create', 'replay oraculo compara su salud desde que nace: con una unidad más cambian arma_fija_9_4, arma_cabeceo_9_4 y 9_4 desde el paso 11 (t6/mut, vida_arma). La guiñada de partida (GVAR_BASE_YAW) no se distingue: a 0 no cambia (arma_guinada_0), porque el tope de ±0x294 alrededor de ella no se alcanza. La esfera de 100 con centro en -50 y el fogonazo, como el C; el bloque de IA no se usa (declarado: consulta 46)')
exc('AnimProp_Update', 'solo en vacío: antes de diferir solo corre en 5_1 (2 llamadas), y en los vectores de 5_1 no cambia nada del objeto salvo el canal de su animación en 1 de 60 (solo las globales del intérprete de animación); su posición, lo único del objeto que compara replay oraculo, no cambia. Con los objetos sin moverse o sin sus disparadores, replay oraculo no cambia (t6/mut, anima_sin_mover y anima_sin_disparadores)')
exc('SolidProp_Update', 'solo en vacío: sus 8966 llamadas antes de diferir son de 2_1, y en sus vectores no cambia nada del objeto (solo las globales del intérprete de animación: g_AnimChan, g_AnimExecArg, g_AnimDef): los objetos sólidos de 2_1 están quietos. Con los objetos sin moverse o sin sus disparadores, replay oraculo no cambia (t6/mut, anima_sin_mover y anima_sin_disparadores)')
igual_r('AnimProp_Create', 'replay oraculo compara su salud desde que nace: con una unidad más cambia en 5_1 desde el paso 1 (t6/mut, vida_anim)'); igual_r('SolidProp_Create', 'replay oraculo compara su salud desde que nace: con una unidad más cambia en 2_1 desde el paso 5 (t6/mut, vida_solido)')
igual_r('BoxProp_Create', 'replay oraculo compara su salud desde que nace: con una unidad más cambia en 1_2 desde el paso 14, la 1777 y la 1779 (t6/mut, vida_caja)'); igual_r('AnimSpinProp_Create', 'replay oraculo compara su salud desde que nace: con una unidad más cambia en 1_1 y sus copias desde el paso 1 (t6/mut, vida_gira). La var1 que toma del var5 de su entidad no se distingue: con var5 + 1 no cambia (gira_var5_mas_1)')
exc('AnimSpinProp_Update', 'solo después de la primera diferencia: antes de diferir solo corre en 1_1 y sus tres copias (16 llamadas, pasos 1 a 5), y ahí solo baja la espera de su programa (chan.wait, vars[2]), que replay oraculo no compara. Desde el paso 6 su posición difiere: el programa espera lo que da un rand() (AnimCmd_RandomVar), y el nativo llega a ese rand() con unas 2 llamadas más que el port (t6/informe_objetos.md, pregunta 1); las funciones del objeto hacen lo mismo que el C. Con el giro a la mitad o la var1 cambiada, replay oraculo no cambia (t6/mut, gira_mitad y gira_var5_mas_1)')
exc('BoxProp_Draw', 'sin equivalente: solo cuenta los fotogramas fuera de la vista y marca seen; el port no borra nada fuera de la vista (divergencias declaradas «Nada se borra fuera de la vista» y «Los objetos fijos están siempre»)')
# --- Aparición y escaleras.
for f in ['SpawnQueue_Reset', 'SpawnQueue_Push', 'SpawnQueue_Step']:
    exc(f, 'sin equivalente: la cola de aparición (g_MaxEnemies 5) es la divergencia declarada «Sin límite de soldados vivos»; el port crea al soldado en el acto. Las 400 llamadas a SpawnQueue_Push son de 5_1 y arma_fija_9_4, después de la primera diferencia (arma_fija_9_4 se corta en el paso 135 por esto)')
exc('Entity_OnLeave', 'sin equivalente: las escaleras de mano (ETYPE_LADDER) se crean y se borran al entrar y salir de su celda; divergencia declarada «Escaleras de mano sin el sistema de volúmenes». Sus 4 llamadas son de escaleras')
exc('Entity_OnPlayerEnter', 'sin equivalente: igual que Entity_OnLeave (escaleras, divergencia declarada «Escaleras de mano sin el sistema de volúmenes»); el fin de nivel (sim::guion::volumen) no sale en sus 5 llamadas')
exc('Obj_LeaveGround', 'solo después de la primera diferencia: sus 46 llamadas son de level2p_12_1 y apuntar_level2p_12_1 (saltos, desde el paso 211) y de 2_3 (la escalera del paso 1355), todas después de la primera diferencia de estado de su grabación (la salud de LEVEL2P en el paso 1, declarada; 2_3 en el paso 1). Aun así, en los saltos de level2p_12_1 onGround y vel.y del jugador siguen iguales hasta el paso 281. Solo pone onGround a 0')

def main():
    raw = open(CSV, encoding='utf-8', newline='').read()
    rows = list(csv.reader(io.StringIO(raw)))
    h = rows[0]; I = {k: h.index(k) for k in h}
    faltan = []
    hechas = 0
    for r in rows[1:]:
        if r[I['tanda']] != 'T6':
            continue
        f = r[I['funcion']]
        if f not in R:
            faltan.append(f); continue
        res, pr, co, ex = R[f]
        r[I['ejecucion']] = ejecucion(f)
        r[I['resultado']] = res
        r[I['prueba']] = pr
        r[I['commit']] = co
        r[I['excepcion']] = ex
        hechas += 1
    if faltan:
        print('faltan', faltan); sys.exit(1)
    out = io.StringIO(); csv.writer(out, lineterminator='\n').writerows(rows)
    if len(sys.argv) > 1 and sys.argv[1] == 'escribir':
        open(CSV, 'w', encoding='utf-8', newline='').write(out.getvalue())
    print(hechas, 'filas;', sum(1 for v in R.values() if v[0] == 'igual'), 'igual,', sum(1 for v in R.values() if v[0] == 'arreglado'), 'arreglado,', sum(1 for v in R.values() if v[3]), 'excepción')
main()
