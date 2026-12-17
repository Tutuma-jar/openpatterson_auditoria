### Arregladas (17)

| Función | Método | Prueba | Commit |
|---|---|---|---|
| `inl_Rand` | V | t1::inl_rand; crates/sim/src/rand.rs::tests::el_producto_se_desborda_en_32_bits | 88a5b66 |
| `Player_Restart` | T | or | 580a5ce |
| `InitNewLife` | T | crates/sim/src/cielo.rs::tests::gasta_511_numeros; or | 848a8ff |
| `Pause_StrafeEdge` | T | pausa | d186d3d |
| `Pause_YawEdge` | T | pausa | d186d3d |
| `Pause_Update` | T | pausa | d186d3d |
| `VectorNormal_Core` | V | gc | a3d2795 |
| `ratan2` | V | gc; t1::ratan2 | 68f9329 |
| `ApplyRotMatrix` | V | gc | a3d2795 |
| `RotMatrixX` | T | gc | a3d2795 |
| `SquareRoot0` | V | gc; t1::square_root0 | 68f9329 |
| `ApplyMatrixLV` | V | gc | a3d2795 |
| `RotMatrix` | V | gc | 68f9329 |
| `RotMatrixYXZ` | V | gc; t1::obj_update_matrix | 68f9329 |
| `TransposeMatrix` | V | gc | a3d2795 |
| `SquareRoot12` | V | gc; t1::square_root12 | 68f9329 |
| `MulMatrix2` | V | gc | a3d2795 |

### Iguales (41)

| Función | Método | Prueba |
|---|---|---|
| `Frame_Sync` | T | or |
| `inl_Abs` | T | t1::inl_abs |
| `inl_Min` | T | t1::inl_min |
| `inl_Max` | T | t1::inl_max |
| `inl_Min3` | T | t1::inl_min3 |
| `inl_Max3` | T | t1::inl_max3 |
| `inl_DotSV` | V | t1::inl_dot_sv_y_row |
| `inl_DotRow` | V | t1::inl_dot_sv_y_row |
| `inl_Dist` | V | t1::inl_dist |
| `inl_QuatToMatrix` | V | t1::inl_quat_to_matrix |
| `inl_Scale` | V | t1::inl_scale |
| `LevelInit_Stub` | T | lectura: función vacía (main_loop.c, llamada en main_loop.c:56) |
| `Level_InitSystems` | T | or |
| `MainLoop` | T | or |
| `ResetLevelStats` | T | or |
| `Player_NewLife` | T | or |
| `InitLevel` | T | or |
| `Level_Respawn` | T | lectura: es InitNewLife() sin más (main_loop.c:541); crates/sim/src/cielo.rs::tests::gasta_511_numeros y or |
| `Level_Run` | T | or |
| `level_entry` | T | or |
| `Obj_UpdateMatrix` | V | t1::obj_update_matrix |
| `Obj_RotMatrix` | V | t1::obj_update_matrix; gc |
| `ObjDef_Find` | V | t1::obj_def_find |
| `RenderObj_InitByType` | T | or |
| `Obj_InitDefaults` | T | or |
| `Obj_Create` | T | or |
| `FrameEnd_Stub` | T | or |
| `Obj_UpdateAll` | T | or |
| `Obj_CollideAll` | T | or |
| `Obj_SavePrevPos` | T | or |
| `Obj_Move` | T | or |
| `Obj_ApplyLights` | T | lectura: solo llama a ObjLights_Stub, vacía (orden de animación 27) |
| `SpawnEntityByType` | T | or |
| `Obj_FindByType` | T | or |
| `Vec_ApproxDistXZ` | V | t1::vec_approx_dist_xz |
| `Entity_SpawnPosed` | T | or |
| `rand` | V | t1::rand |
| `libc_abs` | T | t1::libc_abs |
| `rcos` | V | t1::rcos |
| `rsin` | V | t1::rsin |
| `libc_labs` | T | t1::libc_labs |

### Excepciones (83)

- `Mem_AllocFromSizes`: memoria del original: el port no reparte un montón de la PSX (diseño).
- `CdLoadFileBestFit`: el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente que comparar (diseño).
- `Level_ReadOptions`: sus efectos (munición de la misión, opciones del mando, g_LevelParams) no entran en el volcado; el port pasa la munición como dotación del jugador.
- `Level_ReadOptions (2P)`: level2p_12_1 la corre en nativo_level2p, pero sus efectos (munición, opciones) no entran en el volcado.
- `Frame_Wait`, `Frame_Flush`, `Frame_Begin`, `inl_PushMatrix`, `inl_PopMatrix`, `inl_TriOnScreen`, `inl_TriNear`, `Level_ResetGraph`, `SetBackColor`, `PauseSprites_Link`, `Level_ShowEndScreen`, `Obj_DefaultDraw`, `InitRenderObject`, `Obj_DrawAll`, `Obj_DrawModel`, `Attachment_Draw`, `Attachments_Draw`: solo dibujo: monta la tabla de ordenación (primitivas y GPU de la PSX); el port no tiene OT ni GPU y el comparador P de N3 solo compara los Sound_Play (informes/N3.md).
- `Frame_IdleStep`: divergencia declarada «Nada depende del tiempo de CPU» (docs/divergencias.md): Frame_IdleStep atiende un mensaje por llamada y la cola de aparición solo en el turno 1; el port lo hace todo una vez por paso (paso_guiones).
- `Frame_IdleWork`: divergencia declarada «Nada depende del tiempo de CPU» (docs/divergencias.md): Frame_Sync la llama cuando sobra tiempo hasta el VSync (idle.c:73); en el arnés del nativo el VSync llega siempre tarde y no corre; el port vacía mensajes y cola una vez por paso.
- `Frame_VSyncCallback`: divergencia declarada «Nada depende del tiempo de CPU» (docs/divergencias.md): la interrupción de VSync cuenta tiempo real; el port va por pasos fijos.
- `inl_ObjFromHandle`, `ObjFromHandle`: divergencia declarada «Borrado inmediato y huecos de la tabla» (docs/divergencias.md): generación por hueco y borrado en el acto; los handles no entran en el volcado (los objetos se emparejan por tipo y orden). Además no mira la generación (el port sí, Tabla::get): medido con tools/nativo/parches/t1_handles.txt (e80946e), ningún handle caducado da el objeto nuevo de su hueco en los 22 escenarios de 1 800 pasos; no se ve en el juego y no se arregla.
- `ShutdownSystem`: la llama Level_Exit al acabar el nivel (main_loop.c:487): apaga SPU, CD, GPU y mandos de la consola, que el port no tiene.
- `Decals_Reset`: pendiente: falta herramienta: las marcas de bala no entran en el volcado (ni en el del nativo ni en el del port).
- `UpdateLevelStats`: pendiente: falta escenario: solo al ganar el nivel; la entrada de pausa y salida no gana y ningún escenario de 1 800 pasos acaba un nivel.
- `Level_Exit`: corre al salir desde la pausa; sus efectos (apagar el nivel y volver a la shell) no entran en el volcado y el port los hace en app (volver_a_shell), fuera de la simulación.
- `inl_CopyText`, `SaveLayers`, `ShowMain`, `ShowConfirm`: solo dibujo: monta la tabla de ordenación (primitivas y GPU de la PSX); el port no tiene OT ni GPU y el comparador P de N3 solo compara los Sound_Play (informes/N3.md); lo que decide qué se dibuja (opción elegida, confirmación) se compara en crates/app/src/pausa.rs::tests::igual_que_la_del_nativo.
- `MuteVoices`: apaga las voces de la SPU; el port no tiene SPU y el comparador P solo compara Sound_Play (en la pausa todo calla: divergencia declarada «En la pausa»).
- `inl_Cheat`: divergencia declarada «Pantallas de la shell que faltan» (docs/divergencias.md): sin trucos; inl_Cheat solo decide el alambre y la variante TAF, que el port no tiene.
- `PauseSprites_Reset`: solo dibujo: vacía los sprites del panel de la pausa (OT); el port no tiene OT.
- `SimpleObjectDeleteHandler`, `ObjectDeleteHandler`, `Obj_Delete`: pendiente: el volcado de N3 ya ve desaparecer proyectiles, recogibles, explosiones y objetos del escenario, pero en los escenarios difieren por causas de otras tandas (las balas del jugador viven un paso menos en el port, N3); no se puede dar por igual aquí.
- `Obj_InViewDist`, `Obj_TickOffscreen`: divergencia declarada «Nada se borra fuera de la vista» (docs/divergencias.md).
- `ObjDef_Get`: índice a puntero en la tabla de ObjDef: el port las resuelve al cargar (assets); la búsqueda por id, ObjDef_Find, sí se compara (t1_m13::obj_def_find).
- `FreeRenderObject`: memoria interna del original: el port no reserva RenderObj (el modelo va con la entidad); sin efecto en el volcado.
- `ObjList_InsertAfterCamera`, `ObjList_Append`, `ObjList_Remove`: el port no tiene la lista enlazada de objetos: recorre la tabla (divergencia declarada «Borrado inmediato y huecos de la tabla»: lo que recorre la tabla va en otro orden).
- `Obj_SetPos`: pendiente: falta escenario: la llama la cámara (camera.c:601) y no corre en ninguno de los 22 escenarios; la cámara no entra en el volcado.
- `Attachment_SetGteMatrix`: solo dibujo: monta la tabla de ordenación (primitivas y GPU de la PSX); el port no tiene OT ni GPU y el comparador P de N3 solo compara los Sound_Play (informes/N3.md); la matriz del acople que usa sale de acople::colocar, cuyas ApplyMatrixLV, MulMatrix2 y TransposeMatrix se comparan en gte_cruzado.
- `AiBlock_Alloc`: memoria interna del original: el port no reserva AiBlock (la IA va dentro del soldado); sin efecto en el volcado.
- `Obj_OnGoalSet`: pendiente: falta escenario: la llama Obj_SetGoal (event.c:409) y no corre en ninguno de los 22 escenarios.
- `Handle_IsObject`, `Handle_Set`, `Handle_Make`, `Handle_Index`, `Handle_Clear`, `Handle_IsStale`, `Handle_Register`, `Handle_MarkForDelete`, `Handle_DeleteMarked`: divergencia declarada «Borrado inmediato y huecos de la tabla» (docs/divergencias.md): generación por hueco y borrado en el acto; los handles no entran en el volcado (los objetos se emparejan por tipo y orden).
- `VectorNormalS`: pendiente: falta escenario: la usa el humo (particles.c:538) y no corre en ninguno de los 22 escenarios; VectorNormal_Core, su núcleo, sí se compara (gte_cruzado, VectorNormal y VectorNormalSS).
- `InitHeap`, `HeapAlloc`, `free`: divergencia declarada «Sin el montón de la consola» (docs/divergencias.md): el port no tiene montón; g_HeapFree, fuera de la traza, solo lo lee el truco de fuego rápido (player.c:1787), que no está (T3).
- `main`: arranque de la shell (nativo_shell): shell_1_1 la corre, pero el port difiere ya en el fotograma 4 (el cursor del menú, tanda de la shell); no se puede dar por igual aquí.
- `CdGetRootDir`, `CdSearchFile`, `CdFindInDir`: el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente (diseño).
- `srand`: divergencia declarada «Semilla de la grabación» (docs/divergencias.md): el original siembra con g_TitleCount en Shell_Init; el port, con la semilla de la grabación.
- `TransMatrix`, `ScaleMatrix`: el port solo la hace en coma flotante para dibujar (app: matrices de modelo), fuera de la simulación: no hay función de punto fijo que comparar con --sdk-prueba; no decide nada de la lógica.
- `RotMatrixY`: el port solo la hace en coma flotante para dibujar (app/src/hud.rs, radar), fuera de la simulación: no hay función de punto fijo que comparar con --sdk-prueba; no decide nada de la lógica.
- `RotTrans`, `RotTransSV`: pendiente: falta herramienta: la cámara (g_pCameraObj del nativo, sim::camara del port) no entra en el volcado.
- `OuterProduct12`: el port solo la hace en coma flotante para dibujar (app/src/lib.rs, camara), fuera de la simulación: no hay función de punto fijo que comparar con --sdk-prueba; no decide nada de la lógica.
- `RotMatrixZ`: el port solo la hace en coma flotante para dibujar (app/src/efectos.rs), fuera de la simulación: no hay función de punto fijo que comparar con --sdk-prueba; no decide nada de la lógica.
- `sin_1`: inalcanzable: el nativo no la compila (el decomp la tiene en el SDK pero ningún código del nivel la llama; 0 llamadas).
- `ApplyMatrixSV`: el port solo la hace en coma flotante para dibujar (app: dibujo de los acoples), fuera de la simulación: no hay función de punto fijo que comparar con --sdk-prueba; no decide nada de la lógica.
- `SetRotMatrix`, `RotTransPers`, `MulMatrix`, `SetTransMatrix`, `MulMatrix0`: solo en la shell (shell/model.c, view.c), para dibujar los modelos .GFX de los menús; el port no los dibuja (menús 2D) y nativo_shell solo compara el estado de los menús (shell_1_1).
