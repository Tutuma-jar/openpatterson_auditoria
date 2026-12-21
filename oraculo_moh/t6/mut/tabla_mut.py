# La tabla de mutaciones del informe, de resultados*.txt y los logs.
import re, os
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/mut/'
D = {
 'objetivo_no_se_anade': ('`objetivo`: el objetivo nuevo no se añade', 'guion.rs', 'Func_AddObjective, Objective_Add'),
 'ambito_propio_otro': ('`correr`: el ámbito propio lee el objeto del otro', 'guion.rs', 'inl_ScopeObj'),
 'ambito_entidad_otra': ('`correr`: el ámbito propio lee la entidad del que manda', 'guion.rs', 'inl_ScopeEntity'),
 'ambito_envia_otro': ('`correr`: el ámbito del que manda y el del otro cambiados', 'guion.rs', 'inl_ScopeObj, inl_ScopeEntity'),
 'guion_de_entidad': ('`guion_de`: el objeto corre el guion de su entidad (`script`) y no el suyo', 'guion.rs', 'Script_FindIndex'),
 'manejador_otro': ('`correr`, registrar: el manejador de al lado', 'guion.rs', 'GetHandlerRec, Func_RegisterMsg'),
 'jugadores_despues': ('`arrancar_guiones`: en LEVEL, el INIT de los jugadores después de las entidades', 'guion.rs', 'Scene_InitEntityScripts, CreateCameraAndPlayer, MsgSys_Init'),
 'vida_sin_vaciar': ('`arrancar_guiones`: la vida nueva no vacía los registros ni las entidades creadas', 'guion.rs', 'MsgSys_Shutdown, Scene_ClearSpawned, FreeHandlerRegData'),
 'volumen_otro_al_reves': ('`volumen`: entrar y salir de los demás cambiados', 'guion.rs', 'Trigger_SendEnterOther, Trigger_OnEnter, Trigger_OnLeave'),
 'bits_guion_corridos': ('orden 3: los bits del guion del soldado corridos uno', 'guion.rs', 'Obj_SetScriptFlags, Func_SetScriptFlags'),
 'mandar_otro_mensaje': ('orden 2: manda el mensaje siguiente', 'guion.rs', 'Func_SendMsg'),
 'recogible_mas_1': ('`crear_entidad`: el recogible una unidad más en x', 'guion.rs', 'SpawnEntityPickup'),
 'inicio_mas_1': ('`partida::inicio`: el jugador una unidad más en x', 'partida.rs', 'Player_PlaceAtStart, FindPlayerStart'),
 'etiqueta_igual_par': ('`comparten_etiqueta`: solo casan las etiquetas pares', 'guion.rs', 'Entity_ShareTag'),
 'cilindro_borde': ('`contiene`, cilindro: `>= -40` en lugar de `> 0`', 'guion.rs', 'Trigger_InCylinder, Trigger_Contains'),
 'caja_mas_1': ('`contiene`, caja: media x una unidad mayor', 'guion.rs', 'Trigger_InBox'),
 'caja_cuarto': ('`contiene`, caja: la media x es la cuarta parte', 'guion.rs', 'Trigger_InBox'),
 'caja_giro_al_reves': ('`contiene`, caja: el giro con el signo cambiado', 'guion.rs', 'Trigger_InBox'),
 'caja_sin_giro': ('`contiene`, caja: sin la segunda prueba, la girada', 'guion.rs', 'Trigger_InBox'),
 'objetivo_delante': ('`objetivo`: el nuevo al principio de la lista', 'guion.rs', 'Objective_Add'),
 'color_contador_mas_1': ('colores animados: el contador una unidad mayor', 'colores.rs', 'Scene_UpdateAnimColors, Scene_Update'),
 'registro_al_final': ('`registrar`: el registro nuevo al final de la lista', 'guion.rs', 'RegisterMessage, Func_RegisterMsg, AllocateHandlerRegistration'),
 'quitar_nunca': ('`quitar`: no quita nada', 'guion.rs', 'UnregisterMessage, Func_UnregisterMsg, FreeHandlerRegistration'),
 'olvidar_nada': ('`olvidar`: no quita nada', 'guion.rs', 'UnregisterObjectMessages'),
 'mandar_a_muertos': ('`mandar`: encola también para los objetos muertos', 'guion.rs', 'QueueMessage, Obj_IsDying'),
 'muertos_y_olvidar': ('las dos anteriores a la vez', 'guion.rs', 'UnregisterObjectMessages, QueueMessage'),
 'atiende_msg0_no': ('`atiende`: el mensaje 0 de la cola no se atiende', 'guion.rs', 'MsgEvent_HasReceiver'),
 'atiende_sin_registro': ('`atiende`: cualquier registro del mensaje vale', 'guion.rs', 'MsgEvent_HasReceiver, MsgSys_ProcessNextMessage'),
 'atiende_muertos': ('`atiende`: sin mirar si el objeto sigue', 'guion.rs', 'MsgEvent_HasReceiver, inl_HandleValid'),
 'tic_desfasado': ('el reloj de los guiones un paso tarde (`paso % 10 == 1`)', 'guion.rs', 'Msg_Send, SendMessage'),
 'tic_mas_lento': ('el reloj de los guiones cada 11 pasos', 'guion.rs', 'Msg_Send, SendMessage'),
 'crear_siempre': ('`crear_entidad`: sin mirar si ya está creada', 'guion.rs', 'Entity_SpawnOnce'),
 'crear_sin_init': ('`crear_entidad`: el soldado nuevo sin su INIT', 'guion.rs', 'Entity_Spawn, SpawnEntityDef, Msg_Initialize'),
 'ganado_no': ('`estado_nivel`: la orden 3 no gana el nivel', 'guion.rs', 'Level_SetState'),
 'primarios_mas_1': ('`estado_nivel`: la orden 2 una unidad mayor', 'guion.rs', 'Level_SetState, Func_SetLevelState'),
 'bandera_guion_otra': ('`bandera`: las del guion (`SCOPE_SCRIPT_FLAG`) con el índice cambiado', 'guion.rs', 'Script_Run'),
 'bandera_objeto_otra': ('`bandera`: las del objeto o la entidad con el índice cambiado', 'guion.rs', 'Script_FlagAddr, Script_Run'),
 'volumen_al_reves': ('`volumen`: entrar y salir del jugador cambiados', 'guion.rs', 'Trigger_OnEnter, Trigger_OnLeave, Trigger_Send*Player'),
 'dentro_sin_mascara': ('`disparadores`: no guarda dónde está el objeto', 'guion.rs', 'Obj_UpdateTriggers, Obj_FindTriggers, Obj_CheckTriggers'),
 'directo_sin_correr': ('`mensaje_directo`: solo corre el INIT', 'guion.rs', 'Msg_SendMessageDirectly, Script_Run'),
 'menor_o_igual_entero': ('`Script_Run`: `<` entero como `<=`', 'guion.rs', 'Script_Run, inl_ScriptPeek'),
 'colocar_mas_1': ('`colocar_en_entidad`: el objeto una unidad más en x', 'guion.rs', 'Obj_PlaceAtEntity, Prop_Create'),
 'arma_fija_sin_disparo': ('`paso_arma_fija`: nunca dispara', 'arma_fija.rs', 'FixedGun_Update'),
 'crear_prop': ('`add_objeto`: el `TYPE_PROP` 4 unidades más en x', 'mundo.rs', 'Prop_Create'),
 'crear_caja': ('`add_objeto`: las cajas 4 unidades más en x', 'mundo.rs', 'BoxProp_Create'),
 'crear_anim': ('`add_objeto`: el `TYPE_ANIM_PROP` 4 unidades más en x', 'mundo.rs', 'AnimProp_Create'),
 'crear_solido': ('`add_objeto`: el `TYPE_SOLID_PROP` 4 unidades más en x', 'mundo.rs', 'SolidProp_Create'),
 'crear_gira': ('`add_objeto`: el que gira 4 unidades más en x', 'mundo.rs', 'AnimSpinProp_Create'),
 'crear_arma': ('`add_objeto`: el arma fija 4 unidades más en x', 'mundo.rs', 'FixedGun_Create'),
 'gira_mitad': ('`paso_objetos`: el giro del que gira a la mitad', 'mundo.rs', 'AnimSpinProp_Update'),
 'gira_var5_mas_1': ('`add_objeto`: la var1 del que gira, `var5 + 1`', 'mundo.rs', 'AnimSpinProp_Create'),
 'arma_guinada_0': ('`add_objeto`: la guiñada de partida del arma fija a 0', 'mundo.rs', 'FixedGun_Create'),
 'anima_sin_disparadores': ('`paso_objetos`: los que animan sin sus disparadores', 'mundo.rs', 'AnimProp_Update, SolidProp_Update'),
 'anima_sin_mover': ('`paso_objetos`: los objetos no se mueven', 'mundo.rs', 'AnimProp_Update, SolidProp_Update, AnimSpinProp_Update'),
 'toque_objeto_sin_dano': ('`tocar_objeto`: la mitad del daño', 'proyectil.rs', 'Prop_OnTouch'),
 'vida_prop': ('`add_objeto`: el `TYPE_PROP` con una unidad más de vida', 'mundo.rs', 'Prop_Create'),
 'vida_caja': ('`add_objeto`: las cajas con una unidad más de vida', 'mundo.rs', 'BoxProp_Create'),
 'vida_anim': ('`add_objeto`: el `TYPE_ANIM_PROP` con una unidad más de vida', 'mundo.rs', 'AnimProp_Create'),
 'vida_solido': ('`add_objeto`: el `TYPE_SOLID_PROP` con una unidad más de vida', 'mundo.rs', 'SolidProp_Create'),
 'vida_gira': ('`add_objeto`: el que gira con una unidad más de vida', 'mundo.rs', 'AnimSpinProp_Create'),
 'vida_arma': ('`add_objeto`: el arma fija con una unidad más de vida', 'mundo.rs', 'FixedGun_Create'),
}
NOTA = {
 'toque_objeto_sin_dano': '; las dos después de la primera diferencia (`Prop_OnTouch` queda en excepción)',
 'caja_mas_1': ' (ningún punto a una unidad del borde)',
 'olvidar_nada': ' (`UnregisterObjectMessages` queda en excepción, solo en vacío)',
 'mandar_a_muertos': ' (ningún suceso para un objeto muerto en los tramos comparados)',
 'muertos_y_olvidar': '',
 'atiende_msg0_no': ' (ningún INIT pasa por la cola; `MsgEvent_HasReceiver` queda en excepción)',
 'atiende_sin_registro': ' (devuelve 1 en las 176 llamadas)',
 'atiende_muertos': ' (devuelve 1 en las 176 llamadas)',
 'tic_desfasado': ' (ningún guion atiende `MSG_TICK` en los tramos comparados)',
 'tic_mas_lento': ' (lo mismo)',
 'crear_siempre': ' (la entidad nunca estaba ya creada: 398 llamadas)',
 'ganado_no': ' (la orden 3 no sale)',
 'bandera_guion_otra': ' (anotado en `Script_Run`)',
 'menor_o_igual_entero': ' (anotado en `Script_Run`)',
 'caja_giro_al_reves': ' (anotado en `Trigger_InBox`)',
 'caja_sin_giro': ' (anotado en `Trigger_InBox`)',
 'arma_fija_sin_disparo': ' (ninguna grabación dispara con el arma; anotado en `FixedGun_Update`)',
 'crear_prop': ' (la posición la pone `colocar_en_entidad`)',
 'crear_caja': ' (lo mismo)', 'crear_anim': ' (lo mismo)', 'crear_solido': ' (lo mismo)', 'crear_gira': ' (lo mismo)', 'crear_arma': ' (lo mismo)',
 'gira_mitad': ' (el giro no se compara; `AnimSpinProp_Update` queda en excepción)',
 'gira_var5_mas_1': ' (anotado en `AnimSpinProp_Create`)',
 'arma_guinada_0': ' (el tope no se alcanza; anotado en `FixedGun_Create`)',
 'anima_sin_disparadores': ' (`AnimProp_Update` y `SolidProp_Update` quedan en excepción)',
 'anima_sin_mover': ' (lo mismo)',
}
def detalle(n):
    p = B + n + '.log'
    if not os.path.exists(p): return ''
    t = open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'(\d+) grabaciones frente al nativo: \d+ iguales, (\d+) cambian', t)
    if m:
        cambian = [os.path.basename(x).replace('.opgrab','') for x in re.findall(r'grabaciones/oraculo\\(\S+?): CAMBIA', t)]
        return f'{m.group(2)} grabaciones cambian' + (f' ({", ".join(cambian[:4])}{"…" if len(cambian) > 4 else ""})' if cambian else '')
    r = []
    for th, x in re.findall(r"thread '(\w+)' \(\d+\) panicked at [^\n]*\n([^\n]+)", t):
        x = x.strip()
        r.append(x if x[:1].isupper() else f'{th}: {x}')
    return '; '.join(r)
filas = []
for f in ['resultados.txt', 'resultados2.txt', 'resultados3.txt', 'resultados4.txt', 'resultados5.txt', 'resultados6.txt', 'resultados7.txt']:
    if not os.path.exists(B + f): continue
    for l in open(B + f):
        p = l.split()
        if len(p) != 2 or p[1] == 'NO_APLICA': continue
        n, res = p
        if f == 'resultados.txt' and n in ('colocar_mas_1', 'arma_fija_sin_disparo'): continue  # sin replay: se repitieron en la 2
        if f == 'resultados2.txt' and n == 'crear_solido': continue  # sin memoria en la 2: se repitió en la 3
        d = D.get(n, (n, '?', '?'))
        extra = NOTA.get(n, '')
        filas.append(f'| {d[0]} | {d[1]} | {d[2]} | {"falla" if res == "FALLA" else "**pasa**"}: {detalle(n) or ("—" if res == "PASA" else "")}{extra} | `{n}.log` |')
print('| Qué se cambia en el juego | Archivo | Funciones | Resultado | Log |')
print('|---|---|---|---|---|')
print('\n'.join(filas))
