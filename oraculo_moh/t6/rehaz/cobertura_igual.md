| Función | Resultado | Mutaciones que fallan |
|---|---|---|
| `Entity_SpawnOnce` | igual | `T6R:spawn_once_nunca_crea` |
| `Level_SetState` | igual | `primarios_mas_1` |
| `Entity_ShareTag` | igual | `etiqueta_igual_par` |
| `Objective_Add` | igual | `objetivo_delante`, `objetivo_no_se_anade` |
| `SceneDef_RelocAnims` | igual | `carga: first_key + 1` |
| `SceneDef_RelocAnimKeys` | igual | `carga: cuaterniones corridos` |
| `SceneDef_RelocBones` | igual | `carga: child de +0x10` |
| `SceneDef_RelocSkinMeshes` | igual | `carga: polígonos corridos` |
| `SceneDef_RelocSkinVertSets` | igual | `carga: conjunto 1 corrido` |
| `SceneDef_RelocSkinVertGroups` | igual | `carga: un vértice menos` |
| `LoadPropertySets` | igual | `carga: pad de +0` |
| `ObjDef_Relocate` | igual | `T6R:objdef_colored_34`, `carga: bones + 1 y otras tres` |
| `CreateCameraAndPlayer` | arreglado | `jugadores_despues`, `T6R:jugador_sin_entidad` |
| `LoadScene` | igual | `carga_sin_herencia` |
| `Obj_SetBoundsFromBox` | igual | `carga: limites_caja + 0x1F` |
| `Prop_Create` | igual | `colocar_mas_1`, `vida_prop` |
| `FixedGun_Update` | arreglado | `T6R:arma_sin_raiz0`, `T6R:arma_sin_stick_izq`, `T6R:arma_sin_cruceta` |
| `FixedGun_Create` | igual | `vida_arma` |
| `AnimProp_Create` | igual | `vida_anim` |
| `SolidProp_Create` | igual | `vida_solido` |
| `BoxProp_Create` | igual | `vida_caja` |
| `Scene_UpdateAnimColors` | igual | `color_contador_mas_1`, `T6R:colores_vuelta_tarde` |
| `Scene_Update` | igual | `color_contador_mas_1` |
| `Script_FlagAddr` | igual | `bandera_objeto_otra` |
| `Script_FindIndex` | igual | `guion_de_entidad` |
| `Obj_SetScriptFlags` | igual | `bits_guion_corridos` |
| `MsgSys_Init` | igual | `jugadores_despues` |
| `MsgSys_Shutdown` | igual | `vida_sin_vaciar` |
| `Msg_Send` | igual | `T6R:mandar_filtro5_consigo` |
| `MsgSys_ProcessNextMessage` | igual | `T6R:cola_al_reves`, `T6R:cola_uno_por_paso`, `T6R:cola_desde_atras` |
| `Msg_SendMessageDirectly` | igual | `directo_sin_correr` |
| `Msg_Initialize` | igual | `crear_sin_init`, `T6R:jugador_init_una_vez`, `T6R:dos_init_una_vez` |
| `CreateHandlerRegData` | igual | `T6R:registros_tope_40` |
| `FreeHandlerRegData` | igual | `vida_sin_vaciar` |
| `AllocateHandlerRegistration` | igual | `registro_al_final`, `T6R:registros_tope_40` |
| `FreeHandlerRegistration` | igual | `quitar_nunca` |
| `RegisterMessage` | igual | `registro_al_final` |
| `UnregisterMessage` | igual | `quitar_nunca` |
| `SendMessage` | igual | `T6R:mandar_filtro5_consigo` |
| `QueueMessage` | igual | `T6R:cola_al_reves`, `T6R:cola_sin_emisor`, `T6R:cola_sin_otro` |
| `inl_ScriptPeek` | igual | `T6R:no_logico` |
| `inl_ScopeObj` | igual | `ambito_propio_otro` |
| `inl_ScopeEntity` | igual | `ambito_entidad_otra` |
| `Script_Run` | igual | `directo_sin_correr`, `bandera_objeto_otra`, `T6R:no_logico` |
| `GetHandlerRec` | igual | `manejador_otro` |
| `Func_RegisterMsg` | igual | `registro_al_final`, `manejador_otro` |
| `Func_UnregisterMsg` | igual | `quitar_nunca` |
| `Func_SendMsg` | igual | `mandar_otro_mensaje` |
| `Func_SetScriptFlags` | igual | `bits_guion_corridos` |
| `Func_Spawn` | igual | `T6R:spawn_otra`, `T6R:spawn_once_nunca_crea` |
| `Func_SetLevelState` | igual | `primarios_mas_1` |
| `Func_AddObjective` | igual | `objetivo_no_se_anade` |
| `Obj_PlaceAtEntity` | igual | `colocar_mas_1` |
| `SpawnEntity` | arreglado | `T6R:jugador_sin_entidad`, `T6R:inicio_otro_numero` |
| `SpawnEntityDef` | igual | `crear_sin_init` |
| `SpawnEntityPickup` | igual | `recogible_mas_1` |
| `Entity_Spawn` | igual | `crear_sin_init`, `T6R:spawn_otra` |
| `Entity_RelocBase` | igual | `carga: tags de +0x4C` |
| `Entity_RelocClass2` | igual | `T6R:clase2_sin_primero`, `carga: health de +0x5D` |
| `Entity_RelocClass6` | igual | `carga: x6c de +0x68` |
| `Entity_RelocClass3` | igual | `carga: obj_defs al revés` |
| `Scene_InitEntityScripts` | igual | `jugadores_despues`, `T6R:jugador_init_una_vez` |
| `Scene_InitEntities` | igual | `carga: def_offset + 4` |
| `LoadPaths` | igual | `T6R:caminos_yz`, `carga: key de +2` |
| `FindPlayerStart` | igual | `inicio_mas_1`, `T6R:inicio_otro_numero`, `carga: ángulos y, z cambiados` |
| `Player_PlaceAtStart` | igual | `inicio_mas_1` |
| `Scene_ClearSpawned` | igual | `vida_sin_vaciar` |
| `AnimSpinProp_Create` | igual | `vida_gira` |
| `Trigger_InCylinder` | igual | `cilindro_borde` |
| `Trigger_InBox` | igual | `caja_cuarto`, `T6R:caja_radio_mas` |
| `Trigger_Contains` | igual | `cilindro_borde` |
| `Trigger_SendEnterPlayer` | igual | `volumen_al_reves` |
| `Trigger_SendEnterOther` | igual | `volumen_otro_al_reves` |
| `Trigger_OnEnter` | igual | `volumen_al_reves`, `volumen_otro_al_reves` |
| `Trigger_SendLeavePlayer` | igual | `volumen_al_reves`, `T6R:sale_jugador_nada` |
| `Trigger_OnLeave` | igual | `volumen_al_reves`, `volumen_otro_al_reves`, `T6R:base_sale_es_entra` |
| `Obj_UpdateTriggers` | igual | `dentro_sin_mascara` |
| `Obj_FindTriggers` | igual | `dentro_sin_mascara` |
| `Obj_CheckTriggers` | igual | `dentro_sin_mascara` |
