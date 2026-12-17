| Función | Método | Resultado | Prueba o motivo | Commit |
|---|---|---|---|---|
| `Entity_SpawnOnce` | T | igual | guiones_eventos y guiones_estado (346 de 398 llamadas, 28 corridas); replay oraculo (117 antes de diferir) | 2a0ffa3, 1360cba |
| `Script_DeleteObj` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Level_SetState` | T | igual | guiones_eventos y guiones_estado (48 de 70 llamadas, 24 corridas); replay oraculo (46 antes de diferir) | 2a0ffa3, 1360cba |
| `SpawnEffect` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `ScriptSound_Play` | P | excepción | P: la única llamada (3_2, paso 11) pide la voz banco 0, muestra 50, volumen 0x10000, tono 0x10000 con azar… | — |
| `ScriptSound_Stop` | P | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `ShowScriptText` | P | excepción | P: el texto de guion es de pantalla (la línea y su altura, ShowScriptText): la única llamada (3_2, paso 11)… | — |
| `Entity_HasTag` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Entity_ShareTag` | V | igual | entity_share_tag (11328 llamadas) | d0f256b |
| `RunQuery` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Objective_Add` | V | igual | objective_add (123 llamadas) | d0f256b |
| `Objective_Remove` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Objective_Complete` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `ScriptTexAnim_Step` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `ScriptTexAnim_SetFrame` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Objective_IsDone` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Query_IsPlayer` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Query_IsDead` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Obj_SetGoal` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Tim_UploadCount` | P | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `LoadTexture` | P | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `ObjDef_RelocVerts` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Tim_UploadList` | P | excepción | P: sube las imágenes TIM a la VRAM; el port las sube a la GPU (render); fase de imagen | — |
| `SceneDef_LoadSoundBanks` | P | excepción | P: carga los bancos de sonido en la SPU; el port los lee para su mezclador (assets::taf, app); sin SPU que… | — |
| `SceneFree_Stub` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `FreeLevelData` | P | excepción | P: libera la memoria del nivel; el port suelta el nivel al volver a la shell (app); no hay memoria que comparar | — |
| `SceneDef_RelocAnims` | V | igual | t6_carga.rs::scene_def_reloc_anims (34 llamadas) | f39eccb |
| `SceneDef_RelocAnimKeys` | V | igual | t6_carga.rs::scene_def_reloc_anim_keys (34 llamadas) | f39eccb |
| `SceneDef_RelocBones` | V | igual | t6_carga.rs::scene_def_reloc_bones (34 llamadas) | f39eccb |
| `SceneDef_RelocSkinMeshes` | V | igual | t6_carga.rs::scene_def_reloc_skin_meshes (34 llamadas) | f39eccb |
| `SceneDef_RelocSkinVertSets` | V | igual | t6_carga.rs::scene_def_reloc_skin_vert_sets (34 llamadas) | f39eccb |
| `SceneDef_RelocSkinVertGroups` | V | igual | t6_carga.rs::scene_def_reloc_skin_vert_groups (34 llamadas) | f39eccb |
| `LoadPropertySets` | V | igual | t6_carga.rs::load_property_sets (28 llamadas) | f39eccb |
| `CreatePlayer_Stub` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `ObjDef_Relocate` | V | igual | t6_carga.rs::obj_def_relocate (1018 llamadas) | f39eccb |
| `CreateCameraAndPlayer` | T | arreglado | guiones_eventos y guiones_estado (26 de 26 llamadas, 26 corridas); replay oraculo (25 antes de diferir) | 2a0ffa3, 1360cba, 38e0339 |
| `LoadScene` | T | igual | replay oraculo (24 antes de diferir) | f39eccb, 2a0ffa3, 1360cba |
| `Obj_SetBoundsFromBox` | V | igual | t6_carga.rs::obj_set_bounds_from_box (5 llamadas) | f39eccb |
| `Prop_OnTouch` | T | excepción | solo después de la primera diferencia: antes de diferir solo corre en 3_3 (1405 llamadas), siempre con un personaje que la toca sin culatazo de… | — |
| `Prop_Create` | T | igual | replay oraculo (4 antes de diferir) | — |
| `FixedGun_Draw` | P | excepción | P: dibujo del arma fija (y del fogonazo); el port lo dibuja en la aplicación; fase de imagen | — |
| `FixedGun_Update` | T | arreglado | fixed_gun_update_cabeceo (39 llamadas); replay oraculo (1951 antes de diferir) | 80c43f7, 44a2af7 |
| `FixedGun_OnTouch` | T | excepción | sin equivalente: vuelve siempre Obj_Collide(...) != 0 sin más efecto, y en las 109 llamadas de las 28 corridas vuelve 0 (el… | — |
| `FixedGun_Create` | T | igual | replay oraculo (3 antes de diferir) | — |
| `AnimProp_Update` | T | excepción | solo en vacío: antes de diferir solo corre en 5_1 (2 llamadas), y en los vectores de 5_1 no cambia nada del objeto salvo… | — |
| `AnimProp_Create` | T | igual | replay oraculo (2 antes de diferir) | — |
| `SolidProp_Update` | T | excepción | solo en vacío: sus 8966 llamadas antes de diferir son de 2_1, y en sus vectores no cambia nada del objeto (solo las… | — |
| `SolidProp_Create` | T | igual | replay oraculo (5 antes de diferir) | — |
| `BoxProp_Draw` | T | excepción | sin equivalente: solo cuenta los fotogramas fuera de la vista y marca seen; el port no borra nada fuera de la vista… | — |
| `BoxProp_Create` | T | igual | replay oraculo (3 antes de diferir) | — |
| `Alarm_Create` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Alarm_Update` | P | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Alarm_OnDelete` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Alarm_Start` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Scene_UpdateAnimColors` | V | igual | scene_update_anim_colors (47480 llamadas) | d0f256b |
| `Prim_SelectBuffer` | P | excepción | P: la reserva de primitivas de la tabla de ordenación; el port dibuja en la GPU (render); fase de imagen | — |
| `Prim_Begin` | P | excepción | P: la reserva de primitivas de la tabla de ordenación; el port dibuja en la GPU (render); fase de imagen | — |
| `Prim_End` | P | excepción | P: la reserva de primitivas de la tabla de ordenación; el port dibuja en la GPU (render); fase de imagen | — |
| `Scene_Update` | V | igual | scene_update (28 llamadas) | d0f256b |
| `Scene_Draw` | P | excepción | P: dibuja los compartimentos y las marcas de impacto; el port dibuja en la GPU (render); fase de imagen | — |
| `Compartment_Free` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Scene_OnDelete` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Compartments_LoadInitial` | T | excepción | sin equivalente: el port carga todas las zonas del nivel al empezar (divergencia declarada «Se dibuja el nivel entero») | — |
| `Scene_Create` | T | excepción | sin equivalente propio: crea el objeto escena (su onUpdate, Scene_Update, y su onDraw); el port no tiene objeto escena:… | — |
| `CompStream_Reset` | T | excepción | sin equivalente: la carga de compartimentos por zona; el port tiene todas las zonas cargadas (divergencia declarada «Se… | — |
| `CompStream_IsLoaded` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `CompStream_ListMissing` | T | excepción | sin equivalente: la carga de compartimentos por zona; el port tiene todas las zonas cargadas (divergencia declarada «Se… | — |
| `CompStream_NotWanted` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `CompStream_ListSpare` | T | excepción | sin equivalente: la carga de compartimentos por zona; el port tiene todas las zonas cargadas (divergencia declarada «Se… | — |
| `CompStream_SetZone` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `CompStream_Step` | T | excepción | sin equivalente: la carga de compartimentos por zona; el port tiene todas las zonas cargadas (divergencia declarada «Se… | — |
| `DebugPrintf` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Obj_IsDying` | T | excepción | solo en vacío: devuelve 0 en todas sus llamadas (las 204 de las 29 grabaciones de grabaciones/oraculo, en la corrida con… | — |
| `Script_PushVarClass1` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVarClass2` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVarClass3` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVarClass4` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVarClass5` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVarClass6` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_PushVar` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Script_FlagAddr` | T | igual | guiones_eventos y guiones_estado (539 de 704 llamadas, 28 corridas); replay oraculo (482 antes de diferir) | 2a0ffa3, 1360cba |
| `Script_FindIndex` | T | igual | guiones_eventos y guiones_estado (6739 de 9977 llamadas, 28 corridas); replay oraculo (5918 antes de diferir) | 2a0ffa3, 1360cba |
| `Obj_SetScriptFlags` | T | igual | guiones_eventos y guiones_estado (20 de 45 llamadas, 9 corridas); replay oraculo (11 antes de diferir) | 2a0ffa3, 1360cba |
| `MsgSys_Init` | T | igual | guiones_eventos y guiones_estado (56 de 67 llamadas, 28 corridas); replay oraculo (50 antes de diferir) | 2a0ffa3, 1360cba |
| `MsgSys_Shutdown` | T | igual | guiones_eventos y guiones_estado (28 de 39 llamadas, 28 corridas); replay oraculo (25 antes de diferir) | 2a0ffa3, 1360cba |
| `Msg_Send` | T | igual | guiones_eventos y guiones_estado (4216 de 5140 llamadas, 28 corridas); replay oraculo (931 antes de diferir) | 2a0ffa3, 1360cba |
| `MsgSys_PendingCount` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `MsgSys_ProcessNextMessage` | T | igual | guiones_eventos y guiones_estado (104229 de 126395 llamadas, 28 corridas); replay oraculo (23982 antes de diferir) | 2a0ffa3, 1360cba |
| `MsgSys_ProcessPendingMessages` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Msg_SendMessageDirectly` | T | igual | guiones_eventos y guiones_estado (3930 de 5840 llamadas, 28 corridas); replay oraculo (3491 antes de diferir) | 2a0ffa3, 1360cba |
| `Msg_Initialize` | T | igual | guiones_eventos y guiones_estado (3893 de 5728 llamadas, 28 corridas); replay oraculo (3471 antes de diferir) | 2a0ffa3, 1360cba |
| `inl_HandlerRefersTo` | T | excepción | solo en vacío: en el C solo la llama UnregisterObjectMessages (script.c:468 y 502), y en el port es la condición de… | — |
| `UnregisterObjectMessages` | T | excepción | solo en vacío: quita los registros que nombran al objeto que se borra (Obj_Delete, después de su MSG_REMOVED); un… | — |
| `CreateHandlerRegData` | T | igual | guiones_eventos y guiones_estado (56 de 67 llamadas, 28 corridas); replay oraculo (50 antes de diferir) | 2a0ffa3, 1360cba |
| `FreeHandlerRegData` | T | igual | guiones_eventos y guiones_estado (84 de 106 llamadas, 28 corridas); replay oraculo (75 antes de diferir) | 2a0ffa3, 1360cba |
| `AllocateHandlerRegistration` | T | igual | guiones_eventos y guiones_estado (5921 de 8604 llamadas, 28 corridas); replay oraculo (5374 antes de diferir) | 2a0ffa3, 1360cba |
| `FreeHandlerRegistration` | T | igual | guiones_eventos y guiones_estado (124 de 210 llamadas, 24 corridas); replay oraculo (45 antes de diferir) | 2a0ffa3, 1360cba |
| `RegisterMessage` | T | igual | guiones_eventos y guiones_estado (5921 de 8604 llamadas, 28 corridas); replay oraculo (5374 antes de diferir) | 2a0ffa3, 1360cba |
| `UnregisterMessage` | T | igual | guiones_eventos y guiones_estado (1019 de 1243 llamadas, 28 corridas); replay oraculo (827 antes de diferir) | 2a0ffa3, 1360cba |
| `SendMessage` | T | igual | guiones_eventos y guiones_estado (4228 de 5157 llamadas, 28 corridas); replay oraculo (937 antes de diferir) | 2a0ffa3, 1360cba |
| `QueueMessage` | T | igual | guiones_eventos y guiones_estado (129 de 176 llamadas, 22 corridas); replay oraculo (54 antes de diferir) | 2a0ffa3, 1360cba |
| `inl_ScriptPeek` | T | igual | guiones_eventos y guiones_estado (57541 de 84358 llamadas, 28 corridas); replay oraculo (51490 antes de diferir) | 2a0ffa3, 1360cba |
| `inl_ScopeObj` | T | igual | guiones_eventos y guiones_estado (10704 de 15796 llamadas, 28 corridas); replay oraculo (9418 antes de diferir) | 2a0ffa3, 1360cba |
| `inl_ScopeEntity` | T | igual | guiones_eventos y guiones_estado (10704 de 15796 llamadas, 28 corridas); replay oraculo (9418 antes de diferir) | 2a0ffa3, 1360cba |
| `Script_Run` | T | igual | guiones_eventos y guiones_estado (2809 de 4137 llamadas, 28 corridas); replay oraculo (2427 antes de diferir) | 2a0ffa3, 1360cba |
| `AlignUp` | V | excepción | sin equivalente: el port no tiene función propia; usa usize::next_multiple_of de la biblioteca estándar… | — |
| `GetHandlerRec` | T | igual | guiones_eventos y guiones_estado (8735 de 12849 llamadas, 28 corridas); replay oraculo (7801 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_RegisterMsg` | T | igual | guiones_eventos y guiones_estado (5921 de 8604 llamadas, 28 corridas); replay oraculo (5374 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_UnregisterMsg` | T | igual | guiones_eventos y guiones_estado (104 de 136 llamadas, 22 corridas); replay oraculo (45 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_SendMsg` | T | igual | guiones_eventos y guiones_estado (12 de 17 llamadas, 5 corridas); replay oraculo (6 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_SendMsgTo` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_SetScriptFlags` | T | igual | guiones_eventos y guiones_estado (20 de 45 llamadas, 9 corridas); replay oraculo (11 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_Spawn` | T | igual | guiones_eventos y guiones_estado (346 de 398 llamadas, 28 corridas); replay oraculo (117 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_DeleteObj` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Func_Effect` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Func_PlaySound` | P | excepción | P: la única llamada (3_2, paso 11) pide la voz banco 0, muestra 50, volumen 0x10000, tono 0x10000 con azar… | — |
| `Func_StopSound` | P | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_SetLevelState` | T | igual | guiones_eventos y guiones_estado (48 de 70 llamadas, 24 corridas); replay oraculo (46 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_Query` | T | excepción | solo después de la primera diferencia: sus 2 llamadas son de 5_1 en el paso 1360 (el guion de la entidad que borra un objeto con una explosión),… | — |
| `Func_AddObjective` | T | igual | guiones_eventos y guiones_estado (81 de 123 llamadas, 26 corridas); replay oraculo (77 antes de diferir) | 2a0ffa3, 1360cba |
| `Func_RemoveObjective` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_CompleteObjective` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_IsObjectiveDone` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_StepTexAnim` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_SetTexAnimFrame` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_ShowText` | P | excepción | P: el texto de guion es de pantalla (la línea y su altura, ShowScriptText): la única llamada (3_2, paso 11)… | — |
| `Func_HasTag` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_ShareTag` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Func_SetGoal` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `inl_HandleValid` | T | excepción | solo en vacío: el handle es válido en todas sus llamadas (las 29 de las 29 grabaciones de grabaciones/oraculo,… | — |
| `MsgEvent_HasReceiver` | T | excepción | solo en vacío: devuelve 1 en todas sus llamadas: las 176 de las 28 corridas, que corren los 176 sucesos de la cola del… | — |
| `inl_SetPrevPos` | T | excepción | sin equivalente: Player_PlaceAtStart (spawn.c:421) pone prevPos = pos, y Obj_SavePrevPos lo vuelve a poner al empezar el… | — |
| `inl_SetPrevRot` | T | excepción | sin equivalente: igual que inl_SetPrevPos, con prevRot (spawn.c:422) | — |
| `Obj_PlaceAtEntity` | T | igual | guiones_eventos y guiones_estado (247 de 297 llamadas, 28 corridas); replay oraculo (145 antes de diferir) | 2a0ffa3, 1360cba |
| `SpawnEntity` | T | arreglado | guiones_eventos y guiones_estado (35 de 35 llamadas, 28 corridas); replay oraculo (25 antes de diferir) | 2a0ffa3, 1360cba, 38e0339 |
| `SpawnEntityDef` | T | igual | guiones_eventos y guiones_estado (120 de 555 llamadas, 26 corridas); replay oraculo (69 antes de diferir) | 2a0ffa3, 1360cba |
| `SpawnEntityPickup` | T | igual | guiones_eventos y guiones_estado (226 de 241 llamadas, 19 corridas); replay oraculo (48 antes de diferir) | 2a0ffa3, 1360cba |
| `Entity_OnLeave` | T | excepción | sin equivalente: las escaleras de mano (ETYPE_LADDER) se crean y se borran al entrar y salir de su celda; divergencia… | — |
| `Entity_OnPlayerEnter` | T | excepción | sin equivalente: igual que Entity_OnLeave (escaleras, divergencia declarada «Escaleras de mano sin el sistema de… | — |
| `SpawnQueue_Reset` | T | excepción | sin equivalente: la cola de aparición (g_MaxEnemies 5) es la divergencia declarada «Sin límite de soldados vivos»; el port… | — |
| `SpawnQueue_Push` | T | excepción | sin equivalente: la cola de aparición (g_MaxEnemies 5) es la divergencia declarada «Sin límite de soldados vivos»; el port… | — |
| `SpawnQueue_Step` | T | excepción | sin equivalente: la cola de aparición (g_MaxEnemies 5) es la divergencia declarada «Sin límite de soldados vivos»; el port… | — |
| `SpawnQueue_Flush` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Entity_Spawn` | T | igual | guiones_eventos y guiones_estado (346 de 796 llamadas, 28 corridas); replay oraculo (117 antes de diferir) | 2a0ffa3, 1360cba |
| `Obj_LeaveGround` | T | excepción | solo después de la primera diferencia: sus 46 llamadas son de level2p_12_1 y apuntar_level2p_12_1 (saltos, desde el paso 211) y de 2_3 (la… | — |
| `Entity_RelocBase` | V | igual | t6_carga.rs::entity_reloc_base_ (3621 llamadas) | f39eccb |
| `Entity_RelocClass2` | V | igual | t6_carga.rs::entity_reloc_class2 (576 llamadas) | f39eccb |
| `Entity_RelocClass6` | V | igual | t6_carga.rs::entity_reloc_class6 (289 llamadas) | f39eccb |
| `Entity_RelocClass3` | V | igual | t6_carga.rs::entity_reloc_class3 (957 llamadas) | f39eccb |
| `Scene_InitEntityScripts` | T | igual | guiones_eventos y guiones_estado (28 de 39 llamadas, 28 corridas); replay oraculo (25 antes de diferir) | 2a0ffa3, 1360cba |
| `Scene_InitEntities` | V | igual | t6_carga.rs::scene_init_entities_ (28 llamadas) | f39eccb |
| `LoadPaths` | V | igual | t6_carga.rs::load_paths (26 llamadas) | f39eccb |
| `FindPlayerStart` | V | igual | t6_carga.rs::find_player_start (30 llamadas); guiones_eventos y guiones_estado (90 de 101 llamadas, 28 corridas); replay oraculo (75 antes de diferir) | f39eccb, 2a0ffa3, 1360cba |
| `Player_PlaceAtStart` | T | igual | guiones_eventos y guiones_estado (60 de 71 llamadas, 28 corridas); replay oraculo (50 antes de diferir) | 2a0ffa3, 1360cba |
| `Scene_ClearSpawned` | T | igual | guiones_eventos y guiones_estado (28 de 39 llamadas, 28 corridas); replay oraculo (25 antes de diferir) | 2a0ffa3, 1360cba |
| `AnimSpinProp_Update` | T | excepción | solo después de la primera diferencia: antes de diferir solo corre en 1_1 y sus tres copias (16 llamadas, pasos 1 a 5), y ahí solo baja la espera… | — |
| `AnimSpinProp_Create` | T | igual | replay oraculo (4 antes de diferir) | — |
| `Trigger_InSphere` | V | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Trigger_InCylinder` | V | igual | trigger_in_cylinder (66022 llamadas) | d0f256b |
| `Trigger_InBox` | V | igual | trigger_in_box (13696 llamadas) | d0f256b |
| `Trigger_Contains` | V | igual | trigger_contains (79718 llamadas) | d0f256b |
| `Trigger_SendEnterPlayer` | T | igual | guiones_eventos y guiones_estado (82 de 99 llamadas, 25 corridas); replay oraculo (27 antes de diferir) | 2a0ffa3, 1360cba |
| `Trigger_SendEnterOther` | T | igual | guiones_eventos y guiones_estado (2 de 2 llamadas, 2 corridas); replay oraculo (1 antes de diferir) | 2a0ffa3, 1360cba |
| `Trigger_OnEnter` | T | igual | guiones_eventos y guiones_estado (89 de 106 llamadas, 27 corridas); replay oraculo (28 antes de diferir) | 2a0ffa3, 1360cba |
| `Trigger_SendLeavePlayer` | T | igual | guiones_eventos y guiones_estado (62 de 78 llamadas, 18 corridas); replay oraculo (9 antes de diferir) | 2a0ffa3, 1360cba |
| `Trigger_SendLeaveOther` | T | excepción | sin ejecutar: ninguna llamada en las 28 corridas | — |
| `Trigger_OnLeave` | T | igual | guiones_eventos y guiones_estado (66 de 82 llamadas, 20 corridas); replay oraculo (9 antes de diferir) | 2a0ffa3, 1360cba |
| `Obj_UpdateTriggers` | T | igual | guiones_eventos y guiones_estado (102254 de 125295 llamadas, 28 corridas); replay oraculo (21217 antes de diferir) | 2a0ffa3, 1360cba |
| `Obj_FindTriggers` | T | igual | guiones_eventos y guiones_estado (102254 de 125295 llamadas, 28 corridas); replay oraculo (21217 antes de diferir) | 2a0ffa3, 1360cba |
| `Obj_CheckTriggers` | T | igual | guiones_eventos y guiones_estado (106319 de 130235 llamadas, 28 corridas); replay oraculo (22190 antes de diferir) | 2a0ffa3, 1360cba |
| `Trigger_SendAction` | T | excepción | solo después de la primera diferencia: sus 4 llamadas son de arma_fija_9_4 en el paso 240, después de su corte en los guiones (135, la cola de… | — |
| `Obj_NotifyTriggers` | T | excepción | solo en vacío: sus 11 llamadas antes de los cortes de los guiones (level2p_12_1 y apuntar_level2p_12_1, desde el paso… | — |
