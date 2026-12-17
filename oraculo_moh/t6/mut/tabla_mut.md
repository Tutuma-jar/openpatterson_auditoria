| Qué se cambia en el juego | Archivo | Funciones | Resultado | Log |
|---|---|---|---|---|
| `comparten_etiqueta`: solo casan las etiquetas pares | guion.rs | Entity_ShareTag | falla: Entity_ShareTag: 73 de 11328 llamadas distintas; guiones_eventos: 19 diferencias | `etiqueta_igual_par.log` |
| `contiene`, cilindro: `>= -40` en lugar de `> 0` | guion.rs | Trigger_InCylinder, Trigger_Contains | falla: Trigger_InCylinder: 1 de 66022 llamadas distintas; Trigger_Contains: 1 de 79718 llamadas distintas | `cilindro_borde.log` |
| `contiene`, caja: media x una unidad mayor | guion.rs | Trigger_InBox | **pasa**: — (ningún punto a una unidad del borde) | `caja_mas_1.log` |
| `objetivo`: el nuevo al principio de la lista | guion.rs | Objective_Add | falla: Objective_Add: 86 de 123 llamadas distintas | `objetivo_delante.log` |
| colores animados: el contador una unidad mayor | colores.rs | Scene_UpdateAnimColors, Scene_Update | falla: Scene_Update: 25 de 28 llamadas distintas; Scene_UpdateAnimColors: 32650 de 47480 llamadas distintas | `color_contador_mas_1.log` |
| `registrar`: el registro nuevo al final de la lista | guion.rs | RegisterMessage, Func_RegisterMsg, AllocateHandlerRegistration | falla: guiones_eventos: 24 diferencias; guiones_estado: 12 campos distintos | `registro_al_final.log` |
| `quitar`: no quita nada | guion.rs | UnregisterMessage, Func_UnregisterMsg, FreeHandlerRegistration | falla: guiones_eventos: 7 diferencias | `quitar_nunca.log` |
| `olvidar`: no quita nada | guion.rs | UnregisterObjectMessages | **pasa**: — (`UnregisterObjectMessages` queda en excepción, solo en vacío) | `olvidar_nada.log` |
| `mandar`: encola también para los objetos muertos | guion.rs | QueueMessage, Obj_IsDying | **pasa**: — (ningún suceso para un objeto muerto en los tramos comparados) | `mandar_a_muertos.log` |
| `atiende`: el mensaje 0 de la cola no se atiende | guion.rs | MsgEvent_HasReceiver | **pasa**: — (ningún INIT pasa por la cola; `MsgEvent_HasReceiver` queda en excepción) | `atiende_msg0_no.log` |
| el reloj de los guiones un paso tarde (`paso % 10 == 1`) | guion.rs | Msg_Send, SendMessage | **pasa**: — (ningún guion atiende `MSG_TICK` en los tramos comparados) | `tic_desfasado.log` |
| `crear_entidad`: sin mirar si ya está creada | guion.rs | Entity_SpawnOnce | **pasa**: — (la entidad nunca estaba ya creada: 398 llamadas) | `crear_siempre.log` |
| `estado_nivel`: la orden 3 no gana el nivel | guion.rs | Level_SetState | **pasa**: — (la orden 3 no sale) | `ganado_no.log` |
| `estado_nivel`: la orden 2 una unidad mayor | guion.rs | Level_SetState, Func_SetLevelState | falla: guiones_estado: 24 campos distintos | `primarios_mas_1.log` |
| `bandera`: las del guion (`SCOPE_SCRIPT_FLAG`) con el índice cambiado | guion.rs | Script_Run | **pasa**: — (anotado en `Script_Run`) | `bandera_guion_otra.log` |
| `volumen`: entrar y salir del jugador cambiados | guion.rs | Trigger_OnEnter, Trigger_OnLeave, Trigger_Send*Player | falla: guiones_eventos: 33 diferencias; guiones_estado: 94 campos distintos | `volumen_al_reves.log` |
| `disparadores`: no guarda dónde está el objeto | guion.rs | Obj_UpdateTriggers, Obj_FindTriggers, Obj_CheckTriggers | falla: guiones_eventos: 3 diferencias | `dentro_sin_mascara.log` |
| `mensaje_directo`: solo corre el INIT | guion.rs | Msg_SendMessageDirectly, Script_Run | falla: guiones_eventos: 40 diferencias; guiones_estado: 342 campos distintos | `directo_sin_correr.log` |
| `contiene`, caja: la media x es la cuarta parte | guion.rs | Trigger_InBox | falla: Trigger_InBox: 3605 de 13696 llamadas distintas | `caja_cuarto.log` |
| `contiene`, caja: el giro con el signo cambiado | guion.rs | Trigger_InBox | **pasa**: — (anotado en `Trigger_InBox`) | `caja_giro_al_reves.log` |
| las dos anteriores a la vez | guion.rs | UnregisterObjectMessages, QueueMessage | **pasa**: — | `muertos_y_olvidar.log` |
| `add_objeto`: el `TYPE_PROP` 4 unidades más en x | mundo.rs | Prop_Create | **pasa**: 0 grabaciones cambian (la posición la pone `colocar_en_entidad`) | `crear_prop.log` |
| `add_objeto`: las cajas 4 unidades más en x | mundo.rs | BoxProp_Create | **pasa**: 0 grabaciones cambian (lo mismo) | `crear_caja.log` |
| `add_objeto`: el `TYPE_ANIM_PROP` 4 unidades más en x | mundo.rs | AnimProp_Create | **pasa**: 0 grabaciones cambian (lo mismo) | `crear_anim.log` |
| `add_objeto`: el que gira 4 unidades más en x | mundo.rs | AnimSpinProp_Create | **pasa**: 0 grabaciones cambian (lo mismo) | `crear_gira.log` |
| `add_objeto`: el arma fija 4 unidades más en x | mundo.rs | FixedGun_Create | **pasa**: 0 grabaciones cambian (lo mismo) | `crear_arma.log` |
| `paso_objetos`: el giro del que gira a la mitad | mundo.rs | AnimSpinProp_Update | **pasa**: 0 grabaciones cambian (el giro no se compara; `AnimSpinProp_Update` queda en excepción) | `gira_mitad.log` |
| `add_objeto`: la var1 del que gira, `var5 + 1` | mundo.rs | AnimSpinProp_Create | **pasa**: 0 grabaciones cambian (anotado en `AnimSpinProp_Create`) | `gira_var5_mas_1.log` |
| `add_objeto`: la guiñada de partida del arma fija a 0 | mundo.rs | FixedGun_Create | **pasa**: 0 grabaciones cambian (el tope no se alcanza; anotado en `FixedGun_Create`) | `arma_guinada_0.log` |
| `paso_objetos`: los que animan sin sus disparadores | mundo.rs | AnimProp_Update, SolidProp_Update | **pasa**: 0 grabaciones cambian (`AnimProp_Update` y `SolidProp_Update` quedan en excepción) | `anima_sin_disparadores.log` |
| `paso_objetos`: los objetos no se mueven | mundo.rs | AnimProp_Update, SolidProp_Update, AnimSpinProp_Update | **pasa**: 0 grabaciones cambian (lo mismo) | `anima_sin_mover.log` |
| `tocar_objeto`: la mitad del daño | proyectil.rs | Prop_OnTouch | falla: 2 grabaciones cambian (nivel_4_2, nivel_5_1); las dos después de la primera diferencia (`Prop_OnTouch` queda en excepción) | `toque_objeto_sin_dano.log` |
| `atiende`: cualquier registro del mensaje vale | guion.rs | MsgEvent_HasReceiver, MsgSys_ProcessNextMessage | **pasa**: — (devuelve 1 en las 176 llamadas) | `atiende_sin_registro.log` |
| `atiende`: sin mirar si el objeto sigue | guion.rs | MsgEvent_HasReceiver, inl_HandleValid | **pasa**: — (devuelve 1 en las 176 llamadas) | `atiende_muertos.log` |
| el reloj de los guiones cada 11 pasos | guion.rs | Msg_Send, SendMessage | **pasa**: — (lo mismo) | `tic_mas_lento.log` |
| `bandera`: las del objeto o la entidad con el índice cambiado | guion.rs | Script_FlagAddr, Script_Run | falla: guiones_eventos: 3 diferencias | `bandera_objeto_otra.log` |
| `Script_Run`: `<` entero como `<=` | guion.rs | Script_Run, inl_ScriptPeek | **pasa**: — (anotado en `Script_Run`) | `menor_o_igual_entero.log` |
| `colocar_en_entidad`: el objeto una unidad más en x | guion.rs | Obj_PlaceAtEntity, Prop_Create | falla: 19 grabaciones cambian (apuntar_1_1, apuntar_stick_1_1, arma_cabeceo_9_4, arma_fija_9_4…) | `colocar_mas_1.log` |
| `paso_arma_fija`: nunca dispara | arma_fija.rs | FixedGun_Update | **pasa**: 0 grabaciones cambian (ninguna grabación dispara con el arma; anotado en `FixedGun_Update`) | `arma_fija_sin_disparo.log` |
| `contiene`, caja: sin la segunda prueba, la girada | guion.rs | Trigger_InBox | **pasa**: — (anotado en `Trigger_InBox`) | `caja_sin_giro.log` |
| `add_objeto`: el `TYPE_PROP` con una unidad más de vida | mundo.rs | Prop_Create | falla: 8 grabaciones cambian (nivel_1_2, nivel_2_2, nivel_2_3, nivel_3_1…) | `vida_prop.log` |
| `add_objeto`: las cajas con una unidad más de vida | mundo.rs | BoxProp_Create | falla: 5 grabaciones cambian (nivel_1_2, nivel_2_2, nivel_3_2, nivel_3_3…) | `vida_caja.log` |
| `add_objeto`: el `TYPE_ANIM_PROP` con una unidad más de vida | mundo.rs | AnimProp_Create | falla: 1 grabaciones cambian (nivel_5_1) | `vida_anim.log` |
| `add_objeto`: el `TYPE_SOLID_PROP` con una unidad más de vida | mundo.rs | SolidProp_Create | falla: 4 grabaciones cambian (nivel_2_1, nivel_2_2, nivel_2_3, nivel_5_1) | `vida_solido.log` |
| `add_objeto`: el que gira con una unidad más de vida | mundo.rs | AnimSpinProp_Create | falla: 4 grabaciones cambian (apuntar_1_1, apuntar_stick_1_1, lanzar_stick_1_1, nivel_1_1) | `vida_gira.log` |
| `add_objeto`: el arma fija con una unidad más de vida | mundo.rs | FixedGun_Create | falla: 4 grabaciones cambian (arma_cabeceo_9_4, arma_fija_9_4, nivel_2_3, nivel_9_4) | `vida_arma.log` |
| `add_objeto`: el `TYPE_SOLID_PROP` 4 unidades más en x | mundo.rs | SolidProp_Create | **pasa**: 0 grabaciones cambian (lo mismo) | `crear_solido.log` |
| `crear_entidad`: el soldado nuevo sin su INIT | guion.rs | Entity_Spawn, SpawnEntityDef, Msg_Initialize | falla: guiones_eventos: 14 diferencias; guiones_estado: 33 campos distintos | `crear_sin_init.log` |
| `correr`: el ámbito del que manda y el del otro cambiados | guion.rs | inl_ScopeObj, inl_ScopeEntity | **pasa**: — | `ambito_envia_otro.log` |
| `guion_de`: el objeto corre el guion de su entidad (`script`) y no el suyo | guion.rs | Script_FindIndex | falla: guiones_eventos: 34 diferencias; guiones_estado: 26 campos distintos | `guion_de_entidad.log` |
| `correr`, registrar: el manejador de al lado | guion.rs | GetHandlerRec, Func_RegisterMsg | falla: guiones_eventos: 36 diferencias; guiones_estado: 104 campos distintos | `manejador_otro.log` |
| `arrancar_guiones`: en LEVEL, el INIT de los jugadores después de las entidades | guion.rs | Scene_InitEntityScripts, CreateCameraAndPlayer, MsgSys_Init | falla: guiones_eventos: 26 diferencias | `jugadores_despues.log` |
| `arrancar_guiones`: la vida nueva no vacía los registros ni las entidades creadas | guion.rs | MsgSys_Shutdown, Scene_ClearSpawned, FreeHandlerRegData | falla: guiones_eventos: 5 diferencias | `vida_sin_vaciar.log` |
| `volumen`: entrar y salir de los demás cambiados | guion.rs | Trigger_SendEnterOther, Trigger_OnEnter, Trigger_OnLeave | falla: guiones_eventos: 2 diferencias | `volumen_otro_al_reves.log` |
| orden 3: los bits del guion del soldado corridos uno | guion.rs | Obj_SetScriptFlags, Func_SetScriptFlags | falla: guiones_eventos: 7 diferencias; guiones_estado: 18 campos distintos | `bits_guion_corridos.log` |
| orden 2: manda el mensaje siguiente | guion.rs | Func_SendMsg | falla: guiones_eventos: 5 diferencias | `mandar_otro_mensaje.log` |
| `crear_entidad`: el recogible una unidad más en x | guion.rs | SpawnEntityPickup | falla: 11 grabaciones cambian (arma_cabeceo_9_4, arma_fija_9_4, nivel_2_2, nivel_2_3…) | `recogible_mas_1.log` |
| `partida::inicio`: el jugador una unidad más en x | partida.rs | Player_PlaceAtStart, FindPlayerStart | falla: 29 grabaciones cambian (apuntar_1_1, apuntar_level2p_12_1, apuntar_stick_1_1, arma_cabeceo_9_4…) | `inicio_mas_1.log` |
| `correr`: el ámbito propio lee el objeto del otro | guion.rs | inl_ScopeObj | falla: guiones_estado: 1 campos distintos; guiones_eventos: 3 diferencias | `ambito_propio_otro.log` |
| `correr`: el ámbito propio lee la entidad del que manda | guion.rs | inl_ScopeEntity | falla: guiones_eventos: 40 diferencias; guiones_estado: 320 campos distintos | `ambito_entidad_otra.log` |
| `objetivo`: el objetivo nuevo no se añade | guion.rs | Func_AddObjective, Objective_Add | falla: guiones_estado: 26 campos distintos | `objetivo_no_se_anade.log` |
