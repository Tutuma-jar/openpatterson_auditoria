# T6 — M05: guiones, mensajes, volúmenes, carga de la escena y objetos del escenario (informe)

Sesión T6 de la auditoría de openpatterson_rust frente al nativo del decomp (`tools/nativo`). Base: 7e53ddd
(cierre de T5). Son las 172 filas de `tanda = T6` de `funciones.csv`: 120 T, 35 V y 17 P. Vienen de `script.c`,
`event.c`, `spawn.c`, `trigger.c`, `scene.c`, `prop.c`, `spin_prop.c`, la carga del nivel y la mensajería. Además,
las seis notas de la orden (el cabeceo del arma fija, la caída del nativo, la matriz del jugador muerto, el giro del
jugador al apuntar, la rama agachada de `Enemy_SetRangeVars` y dos textos de T5). Commits d55c8d5 a 093c5c7, todos
locales y sin push.

## Resumen

- **82 funciones con comparación real contra datos del nativo:** 79 «igual» y 3 «arreglado»
  (`CreateCameraAndPlayer`, `SpawnEntity` y `FixedGun_Update`).
  - 24 tienen prueba de vectores propia, unas 225 000 llamadas comparadas:
    - 8 en `tools/oraculo/tests/t6_m05.rs`: 7 funciones V puras y `FixedGun_Update` (`fixed_gun_update_cabeceo`);
    - 16 en `tools/oraculo/tests/t6_carga.rs` (17 pruebas: `AlignUp` tiene la suya, pero queda como excepción).
  - 51 se comparan con las dos pruebas de los guiones, `guiones_eventos` y `guiones_estado` (t6_m05.rs):
    - corren el mundo del port en las 28 grabaciones;
    - comparan cada suceso de guion con los del nativo: mensaje, objeto, entidad, quién lo manda y si es directo
      o de la cola. Son 3218 directos y 129 de la cola;
    - comparan el estado de los guiones: banderas de las entidades, objetivos, textos, alarma y nivel ganado. Son
      4258 campos y 4600 valores;
    - el tramo comparado llega hasta un corte por corrida, con su motivo.
  - 7 solo se comparan con `replay oraculo`: la carga (`LoadScene`) y las seis funciones que crean los objetos del
    escenario.
  - En cada una, una mutación del juego hace fallar su prueba. Son 61 mutaciones en `oraculo_moh\t6\mut`: 33
    fallan y 28 pasan. Las que pasan están explicadas en su fila.
- **90 excepciones.** 82 + 90 = 172.
  - 46 sin ninguna llamada en las 28 corridas.
  - 11 solo después de la primera diferencia.
  - 7 solo en vacío: corren, pero ninguna llamada distingue lo que hacen.
  - 14 sin equivalente en el port.
  - 12 P de dibujo, memoria, sonido o texto.
- **Nueve «igual» de la primera pasada pasaron a excepción** al mutar el juego: ninguna mutación las distinguía (ver
  «Cómo se demostró que fallan antes»).
- **Arreglos del juego:**
  1. **El jugador corre el guion de su entidad de inicio (1360cba).** En el C, el jugador es un objeto de su
     entidad de inicio: `SpawnEntity(1, FindPlayerStart(n))`. Recibe el `MSG_INIT` al crearlo y el de cada vida
     nueva, y su entidad cuenta como la del emisor en los filtros. El port no le daba entidad ni guion. Sin el
     arreglo, `guiones_eventos` falla en las 28 corridas, porque el primer suceso del nativo es el INIT del jugador.
  2. **El arma fija cabecea con la cruceta sin triángulo y con el stick izquierdo (80c43f7, nota 1).**
     `FixedGun_Update` lee el cabeceo de tres sitios (prop.c:328-334): `CtlDigitalUpdate(pad, AXIS_PITCH, 0)`, sin
     el botón que lo habilita; luego el stick derecho; luego el izquierdo. Apunta a la altura que da `SquareRoot0`
     del cuadrado de la distancia, 199 y no 200. Sin el arreglo, `fixed_gun_update_cabeceo` falla en 38 de 39
     llamadas.
- **El nativo ya no se cae al morir subido al arma fija (0c8309a, nota 2).** El fallo era del emulador de memoria
  baja del nativo, no del juego.
- **Notas 3 y 4, declaradas (093c5c7).** La matriz del jugador muerto copia el giro de la cámara (player.c:159), y
  el jugador gira al apuntar (`Player_UpdateAim`). Las dos quedan en la divergencia «El cuerpo del jugador no gira
  hacia la mira», con los usos de esa matriz por los soldados.
- **Nota 5, comparada (240a718).** La rama agachada de `Enemy_SetRangeVars` se compara con el agachado del nativo:
  1767 llamadas con el jugador agachado, de 3207.
- **Nota 6, corregida:** los textos de T5 (618 golpes, y la fila de `Enemy_OnDamage`), sin tocar el veredicto.
- **Divergencias nuevas o corregidas:**
  - «La vida nueva no manda `MSG_REMOVED`» (1360cba).
  - El orden jugador/arma fija dentro de «El jugador se mueve antes que los soldados» (44a2af7).
  - El suelo de los objetos fijos en «Los objetos fijos están siempre» (44a2af7).
  - La matriz del jugador muerto (093c5c7).

## Arreglos

### El jugador corre el guion de su entidad de inicio (2a0ffa3, 1360cba, 38e0339)

- **Qué hace el C.** `CreateCameraAndPlayer` crea al jugador con `SpawnEntity(1, FindPlayerStart(n))`: el jugador
  es el objeto de su entidad de inicio (`ETYPE_START` con `var5` igual a su número). Esa entidad tiene guion en todos
  los niveles: registra los manejadores 8, 9, 13, 14, 47-50, 102, 108 y 157.
  - `SpawnEntity` le manda el `MSG_INIT` al crearlo.
  - La vida nueva que sigue a `InitLevel` vacía los registros y se lo vuelve a mandar (`InitNewLife`).
  - En LEVEL, los jugadores van antes que las entidades. En LEVEL2P van después, y cada uno recibe el INIT dos veces
    (`Player_NewLife` y luego `Msg_Initialize`).
  - Sus banderas de guion (`obj->scriptBytes`) siguen con su objeto aunque se vacíen los registros.
- **Qué hacía el port.** El jugador no tenía entidad ni guion. Así faltaban sus registros, y su entidad no contaba
  como la del emisor en los filtros (`FILTER_WHO`, `FILTER_VAR5`, etiquetas).
- **El arreglo.** `sim::guion::inicio_de` busca la entidad de inicio de cada jugador. `arrancar_guiones(esc,
  nivel_nuevo)` manda los INIT en el orden del original. `game::partida::crear_seguido` recibe el mundo de la vida
  anterior (`vida`) para conservar las banderas del jugador.
- **Divergencia nueva:** «La vida nueva no manda `MSG_REMOVED`». En el original, `InitNewLife` borra los objetos
  con los mensajes aún en marcha, y sus guiones corren `MSG_REMOVED`. Pero esos manejadores solo usan las órdenes 1,
  2, 7 y 12, cuyo efecto vacía `MsgSys_Shutdown` justo después.
- **La prueba.** 2a0ffa3 añade al port una bitácora de los sucesos de guion, solo para las pruebas (`Guiones::bitacora`).
  `guiones_eventos` y `guiones_estado` (1360cba) corren el mundo del port con la entrada de cada grabación y
  comparan con el nativo:
  - **Sucesos directos** (`Msg_SendMessageDirectly`): mensaje, objeto o entidad que lo recibe, quién lo manda, y su
    paso con una holgura de 0 a 2 pasos. La holgura existe porque el nativo crea las entidades con la cola, en el
    tiempo libre del fotograma; está declarado en «Nada depende del tiempo de CPU».
  - **Sucesos de la cola** (`MsgSys_ProcessNextMessage`), con una holgura de −1 a 4 pasos. El nativo corre un
    mensaje por cada paso libre.
  - **El estado de los guiones de la traza del nativo:** las banderas de cada entidad, los objetivos, `g_LevelFlags`,
    los objetivos primarios, el texto, la alarma y la cola de aparición. Se compara cada valor nuevo en su paso, con
    la misma holgura.
  - **El corte de cada corrida** (`CORTES`, con su motivo): hasta dónde el mundo es el mismo por cosas de fuera de los
    guiones. Hay 11 corridas con corte:
    - 1_3, porque el nativo borra cajas fuera de la vista (declarado);
    - 4_1, 4_2, 4_3, 5_1, 5_3, 5_4, 7_1, 7_2 y 9_2, porque el combate o el camino difieren (muertes en pasos
      distintos, una bala que da en otro sitio);
    - `arma_fija_9_4`, por la cola de aparición (declarado «Sin límite de soldados vivos»).

    Las otras 17 se comparan enteras.
- **Demostrado** en el worktree `oraculo_moh\worktrees\t6_jugador`: 2a0ffa3 (sin el arreglo) con el `t6_m05.rs`
  nuevo. `guiones_eventos` falla en las 28 corridas, y el primer suceso del nativo, el INIT del jugador (paso 0), no
  está en el port (`t6\demo_jugador_antes.log`).
- **38e0339** rehace las 20 trazas de regresión (`grabaciones/*.traza`): solo cambia el hash del estado, por los
  registros nuevos.

### El cabeceo del arma fija (80c43f7, 44a2af7; nota 1)

- **Qué hace el C** (`FixedGun_Update`, prop.c:328-334):
  - `input = CtlDigitalUpdate(pad, AXIS_PITCH, 0)`: la cruceta arriba o abajo, sin el botón que habilita el eje
    (triángulo).
  - Si da 0 y el mando es analógico, el stick derecho; y si también da 0, el izquierdo (`CtlAxisValueWith(pad, 0, 2,
    0)`).
  - El cañón apunta a `lookGoal`, a la distancia que da `SquareRoot0` del cuadrado de la de la cámara (199, no 200).
- **Qué hacía el port.** Solo cabeceaba con `mirar`: triángulo con la cruceta, o el stick derecho. Y apuntaba a 200.
- **El arreglo**, en `paso_arma_fija` (crates/sim/src/arma_fija.rs). En el `Comando` del port, ±127 es un botón y
  lo de en medio un stick. La cruceta sin triángulo llega como `andar`, y con triángulo como `mirar`. El eje lee:
  - `mirar` si es un botón, o si `andar` no lo es;
  - si no, `andar`;
  - y si da 0, el stick de `andar`.

  El cañón usa `raiz0(MIRA_LEJOS * MIRA_LEJOS)`.
- **La grabación nueva** `grabaciones/oraculo/arma_cabeceo_9_4.{opgrab,nativo,estado}`: la de `arma_fija_9_4`
  cortada en 280 pasos. El jugador, subido, mueve la cruceta arriba (242-251) y abajo (252-261), y el stick
  izquierdo al tope arriba (262-270) y abajo (271-279). El stick está a 126, el tope: con −90 la diferencia es la
  curva del stick, declarada en «Ejes analógicos lineales». La hace el programa `oraculo_moh\t6\cabeceo`.
- **La prueba** `fixed_gun_update_cabeceo` compara, en cada una de las 39 llamadas del tramo, el cabeceo del arma
  (`obj->rot.x`, tras la llamada) y la altura a la que mira la cámara (`lookGoal.y`) con las del nativo.
- **Demostrado** en el worktree `t6_cabeceo`: f39eccb (sin el arreglo) con la prueba y la grabación nuevas. Fallan 38
  de 39, y la primera es el paso 243: `rot.x` nativo 196608, port 0 (`t6\demo_cabeceo_antes.log`). Con solo el
  cambio del mando, sin `raiz0`, quedaban 6 diferencias de una unidad en `rot.x`.
- **El orden** (44a2af7). En el original, el arma se mueve antes que el jugador; en el port, el jugador va antes
  que los objetos (declarado). Así el jugador subido se coloca con el giro y el cabeceo del arma del paso anterior
  (su posición y su `ctl.yaw` van un paso por detrás), y el arma se sabe llevada (`GVAR_MANNED`) un paso antes. Va
  en «El jugador se mueve antes que los soldados». Es lo que deja el `.estado` de la grabación nueva: `pos.y` del
  jugador desde el paso 245.

### El nativo ya no se cae al morir subido al arma fija (0c8309a; nota 2)

- **La causa.** El registro inmediato del nativo (`NATIVO_REGISTRO_INMEDIATO=1`) da la instrucción
  `FixedGun_Update+0x1b9`: `or byte [eax+0x11], 0x40` con `eax` 0. Al morir el jugador subido, `FixedGun_Update` no
  encuentra jinete y hace `inl_ObjFromHandle(obj->hParent)->flags2 |= OBJ2_BLOCKS_SIGHT` con `hParent` 0.
  - En la PS1 eso escribe en la RAM del núcleo, sin más.
  - El arnés emula las lecturas y escrituras de la memoria baja, pero no las que operan con un inmediato (`80`,
    `81`, `83` con `add`/`or`/`and`/`sub`/`xor`).
- **El arreglo**, en `tools/nativo/src/mem.rs` (`emula`): la lectura, la operación y la escritura en la memoria baja
  de esas instrucciones.
- **La prueba.** `tools/nativo/tests/arma_fija.rs::muere_subido_al_arma_fija_sin_caer`: misión 8, nivel 4, semilla
  1, 500 pasos, con la entrada `tools/nativo/entradas/muere_en_arma_fija_9_4.txt` (el jugador se sube y se queda).
  Exige que el nativo acabe bien y que el volcado tenga algún paso con salud ≤ 0.
- **Demostrado:** antes del arreglo, la prueba falla con salida −1073741819, una violación de acceso
  (`t6\demo_nativo_arma_antes.log`, worktree `t6_nativo_arma`).
- **El port** no escribe nada en ese caso: sin jinete, no hay objeto al que poner la bandera. El original solo
  escribe en memoria que no es de nadie, así que es lo mismo.

### Notas 3 y 4: la matriz del jugador (093c5c7)

- **Nota 3.** `Player_UpdateDead` copia `obj->rot = cameraObj->rot` (player.c:159). Muerto, la matriz del jugador
  lleva el giro y el cabeceo de la cámara de la muerte. En el port el cuerpo sigue su posición y su guiñada, y los
  soldados ven el cabeceo de la última vista. Solo cambia hacia dónde salta un casco al que da una bala del jugador
  ya muerto.
- **Nota 4.** Al apuntar, `Player_UpdateAim` gira el cuerpo hacia la mira; en el port, no (ya declarado). Lo que
  los soldados leen de esa matriz sale de la vista: hacia dónde saltan los cascos, `Ai_InSightsOf` y el lado del
  golpe. Es lo que compara `attachment_launch` de T5, con el frente del nativo.
- Las dos van en «El cuerpo del jugador no gira hacia la mira», con esos usos.

### Nota 5: la rama agachada de `Enemy_SetRangeVars` (240a718)

- **La grabación nueva** (fuera del repo): `oraculo_moh\t6\agachado_1_1.opgrab`, la de 1_1 con el botón de agacharse
  en el paso 30. Vectores en `vectores_t5\agachado_1_1`, con `jugador_agachado.txt`: el agachado del jugador del
  nativo por paso (`ctl.flags & PL_CROUCHED`, de la traza).
- **La prueba.** `enemy_set_range_vars` (t5_m03.rs) toma, si existe ese archivo, la postura del último paso guardado
  antes de cada llamada, y compara el alcance del port con el del nativo sin apartar ninguna. Son 3207 llamadas
  comparadas, 1767 con el jugador agachado.
- **Mutación:** con `agachado && false` en el juego fallan 1767 llamadas.
- `vectores_t5\LEEME.md` lo cuenta en su punto 7.

### Nota 6: los textos de T5

- En `funciones.csv` (`Dog_OnDamage` y `Enemy_OnDamage`) y en `informes/T5.md`, «615 golpes del jugador» pasa a ser
  «618 golpes del jugador (con los 3 culatazos)».
- En `Enemy_OnDamage` se quita «sin el daño del causante fallan 9» y se explica por qué ya no vale. La rama sin el
  daño del causante de `dano_del_causante` no la usa el juego: la bala lleva su daño, `p.dano`, en `golpe_en`. Con
  esa rama cambiada la prueba pasa, y con el daño de la bala a la mitad fallan 8 (T5R5, `t5r5/mut`).
- En la tabla de T5.md, la fila de esa mutación dice «pasa (corregido en T6)».
- El veredicto de las dos filas no cambia. Copia de antes: `oraculo_moh\t6\funciones.antes_nota6.csv`.

### Otros cambios

- **d55c8d5.** Opción `--vectores-mem` del nativo (y del oráculo): el tope de líneas `mem` por llamada. La carga
  escribe miles de punteros por llamada.
- **d0f256b.** `comparten_etiqueta` y `objetivo` pasan a ser públicas en `sim::guion`, para las pruebas.
- **f39eccb.** `limites_caja` se reexporta desde `app`, para las pruebas.
- **44a2af7.** El paréntesis de «Los objetos fijos están siempre» describía mal el original. `Prop_Create` escribe
  el suelo en la entidad, y `Obj_PlaceAtEntity` coloca el objeto donde dice ella; el port lo pone en el suelo desde
  el principio, como el original.

## Excepciones

90, con su motivo en la columna `excepcion` del CSV:

- **Sin ninguna llamada** (46). Las cuenta `t6\cobertura.txt`, en las 28 corridas.
  - `ScriptSound_Stop`, `Entity_HasTag`, `Objective_Remove`, `Objective_Complete`, `Objective_IsDone`,
    `ScriptTexAnim_Step`, `ScriptTexAnim_SetFrame`, `Query_IsPlayer` y `Obj_SetGoal`.
  - `Tim_UploadCount`, `LoadTexture`, `ObjDef_RelocVerts`, `SceneFree_Stub`, `CreatePlayer_Stub`,
    `Compartment_Free` y `Scene_OnDelete`.
  - `Alarm_Create`, `Alarm_Update`, `Alarm_OnDelete` y `Alarm_Start`.
  - `CompStream_IsLoaded`, `CompStream_NotWanted`, `CompStream_SetZone` y `DebugPrintf`.
  - `Script_PushVarClass1` a `6` y `Script_PushVar`.
  - `MsgSys_PendingCount`, `MsgSys_ProcessPendingMessages`, `SpawnQueue_Flush`, `Trigger_InSphere` y
    `Trigger_SendLeaveOther`.
  - Las órdenes de guion de las anteriores: `Func_SendMsgTo`, `Func_StopSound`, `Func_RemoveObjective`,
    `Func_CompleteObjective`, `Func_IsObjectiveDone`, `Func_StepTexAnim`, `Func_SetTexAnimFrame`, `Func_HasTag`,
    `Func_ShareTag` y `Func_SetGoal`.
- **Solo después de la primera diferencia** (11):
  - `Script_DeleteObj`, `SpawnEffect`, `RunQuery`, `Query_IsDead`, `Func_DeleteObj`, `Func_Effect` y `Func_Query`:
    sus 2 llamadas son de 5_1, en el paso 1360, después del corte de 5_1 en los guiones (448).
  - `Trigger_SendAction`: sus 4 llamadas son de `arma_fija_9_4` en el paso 240, después de su corte (135).
  - `Obj_LeaveGround`: sus 46 llamadas son de saltos en LEVEL2P y de la escalera de 2_3, después de la primera
    diferencia de estado de su grabación. Aun así, en los saltos de `level2p_12_1`, `onGround` y `vel.y` del jugador
    siguen iguales hasta el paso 281.
  - `Prop_OnTouch`: antes de diferir vuelve 0 sin tocar nada (3_3). El daño de balas y explosiones corre en 4_2 y 5_1,
    después de la primera diferencia. Ahí la mutación de la mitad del daño sí cambia el `.estado`.
  - `AnimSpinProp_Update`: sus 16 llamadas antes de diferir solo bajan la espera de su programa. Desde el paso 6 de
    1_1, su posición difiere por el `rand()` de la carga.
- **Solo en vacío** (7): corren, pero en ninguna llamada hacen algo que se distinga.
  - `UnregisterObjectMessages`: un registro que queda de un objeto borrado no se usa nunca. Por eso, con
    `Guiones::olvidar` vacío, las pruebas pasan.
  - `MsgEvent_HasReceiver` devuelve 1 en las 195 llamadas de la corrida completa (`t6d`).
  - `Obj_IsDying` devuelve 0 en las 204.
  - `inl_HandleValid` da un handle válido en las 29.
  - `Obj_NotifyTriggers`: antes de los cortes no encuentra volúmenes con acción.
  - `SolidProp_Update`: los objetos de 2_1 están quietos.
  - `AnimProp_Update`: 2 llamadas antes de diferir, sin efecto en lo que se compara.
- **Sin equivalente en el port** (14):
  - `AlignUp`: el port usa `usize::next_multiple_of`. La prueba `align_up` compara esa expresión, pero no hay código
    del juego que mutar.
  - `Scene_Create`: el port no tiene objeto escena.
  - `Compartments_LoadInitial`, `CompStream_Reset`, `CompStream_ListMissing`, `CompStream_ListSpare` y
    `CompStream_Step`: «Se dibuja el nivel entero».
  - `SpawnQueue_Reset`, `SpawnQueue_Push` y `SpawnQueue_Step`: «Sin límite de soldados vivos».
  - `Entity_OnLeave` y `Entity_OnPlayerEnter`: sus llamadas son de escaleras, «Escaleras de mano sin el sistema de
    volúmenes».
  - `FixedGun_OnTouch`: devuelve 0 en las 109 llamadas, sin más efecto.
  - `BoxProp_Draw`: «Nada se borra fuera de la vista».
- **P** (12):
  - **Sonido de guion: `ScriptSound_Play` y `Func_PlaySound`.** La única llamada (3_2, paso 11) pide la voz banco 0,
    muestra 50. El port la pide en el paso 11, pero el comparador P la cuenta en el paso 12 en el nativo, que corre
    ese guion en la espera del VSync, después de volcar el paso 11. Es la primera diferencia de sonidos de
    `nivel_3_2.estado`. La voz es la misma; solo cambia el paso en que se cuenta.
  - **Texto de guion: `ShowScriptText` y `Func_ShowText`.** La línea es de pantalla. Su estado (`g_ScriptTextY`,
    `g_TextCount`) lo compara `guiones_estado`.
  - **Dibujo y memoria:** `Tim_UploadList`, `SceneDef_LoadSoundBanks`, `FreeLevelData`, `Prim_SelectBuffer`,
    `Prim_Begin`, `Prim_End`, `Scene_Draw` y `FixedGun_Draw`.

### Las «igual» sostenidas por `replay oraculo`, revisadas

Para cada una he mirado en el C si tiene una rama que pueda no correr. También he mirado si sus llamadas antes de
diferir hacen algo (`t6\antes_de_diferir.txt` y `t6\informe_objetos.md`):

- **Con efecto antes de diferir, y una mutación que `replay oraculo` ve:**
  - `Prop_Create`, `BoxProp_Create`, `AnimProp_Create`, `SolidProp_Create` y `AnimSpinProp_Create`. `replay oraculo`
    compara la salud de cada objeto desde que nace. Con una unidad más de vida en `add_objeto` para su tipo,
    cambian 1_2, 2_2, 5_1, 2_1 y 1_1 desde el paso de la creación (`vida_*`).
  - **Ojo:** la posición del objeto la pone `Obj_PlaceAtEntity` (`colocar_en_entidad`), no la función de crear.
    Moverlo en `add_objeto` no cambia nada (`crear_*`), y moverlo en `colocar_en_entidad` cambia 19 grabaciones
    (`colocar_mas_1`).
  - `FixedGun_Create`: con una unidad más de vida cambian `arma_fija_9_4`, `arma_cabeceo_9_4` y 9_4 desde el paso
    11 (`vida_arma`). La guiñada de partida (`GVAR_BASE_YAW`) no se distingue: a 0, `replay oraculo` no cambia
    (`arma_guinada_0`), porque el tope de ±0x294 alrededor de ella no se alcanza.
  - `LoadScene`: lo que reubica lo comparan las 16 pruebas de `t6_carga.rs`, y lo que crea (cámara, jugador y
    guiones), las de los guiones.
- **Pasan a excepción**, porque antes de diferir no hacen nada que `replay oraculo` vea y ninguna mutación lo
  distingue:
  - `SolidProp_Update`: sus 8966 llamadas antes de diferir son de 2_1, con los objetos quietos. En los vectores
    solo cambian las globales del intérprete de animación.
  - `AnimProp_Update`: 2 llamadas antes de diferir, en 5_1.
  - `AnimSpinProp_Update`: 16 llamadas antes de diferir, que solo bajan la espera de su programa. Desde el paso 6
    de 1_1 difiere por el `rand()` de la carga.
  - `Prop_OnTouch`: antes de diferir vuelve 0 sin tocar nada. El daño corre en 4_2 y 5_1 después de la primera
    diferencia. Allí la mutación de la mitad del daño sí cambia el `.estado`, pero ya fuera del tramo igual.
- **El cálculo de «antes de diferir» de los objetos.** El de T5 (`antes_de_diferir.py`) toma la primera diferencia
  de los soldados y del jugador. Para estas funciones (`antes_props.py`) cuento además la primera de cualquier
  objeto del escenario: tipos 0x1770-0x177A, sus cuentas y los sin pareja. Las cifras de esas filas son las de
  este cálculo, más estricto.

## Qué probar jugando

1. **La ametralladora fija de 9_4** (o de cualquier nivel que la tenga). Subido, mueve la vista arriba y abajo con
   la cruceta sin triángulo, con la cruceta con triángulo y con el stick izquierdo: el cañón tiene que cabecear en
   los tres casos, hasta su tope. Con el stick derecho, también. Es 80c43f7.
2. **Morir subido al arma fija** (9_4, quedándote en ella con soldados disparando). El juego no tiene que hacer nada
   raro. El arreglo es del nativo; el port nunca se cayó.
3. **El principio de cada nivel y de cada vida nueva.** Los objetivos, el texto y lo que pasa al empezar tienen que
   salir como en el original. El guion de la entidad de inicio del jugador corre ahora al crearlo y en cada vida
   nueva. En dos jugadores (LEVEL2P), igual para los dos. Es 1360cba.
4. **Entrar y salir de volúmenes.** Puertas que se abren al llegar, soldados que aparecen al cruzar una zona, la
   alarma, el fin de nivel. Mejor en volúmenes en caja girada y en cilindro: 3_3, 4_2 y 5_1 tienen muchos.
5. **Los colores animados de la escena** (luces que parpadean, el agua): el ritmo como en el original.
6. **Los objetos que giran** (`AnimSpinProp`, 1_1 y otros): giran como en el original, aunque pueden arrancar unos
   pasos antes o después, porque el `rand()` de la carga no cuadra con el del nativo (ver «Decisiones y riesgos»).

## Cómo se demostró que fallan antes

### Los arreglos

| Arreglo | Worktree y base | Prueba | Antes | Log |
|---|---|---|---|---|
| El guion del jugador (1360cba) | `t6_jugador`, 2a0ffa3 con el `t6_m05.rs` nuevo | `guiones_eventos` | falla en las 28 corridas; el primer suceso del nativo, el INIT del jugador, no está en el port | `t6\demo_jugador_antes.log` |
| El cabeceo del arma fija (80c43f7) | `t6_cabeceo`, f39eccb con la prueba y la grabación nuevas | `fixed_gun_update_cabeceo` | fallan 38 de 39; la primera en el paso 243, `rot.x` nativo 196608, port 0 | `t6\demo_cabeceo_antes.log` |
| El nativo al morir en el arma fija (0c8309a) | `t6_nativo_arma`, sin el cambio de `mem.rs` | `muere_subido_al_arma_fija_sin_caer` | el nativo sale con −1073741819 | `t6\demo_nativo_arma_antes.log` |
| La rama agachada (240a718, nota 5) | en el sitio, con copia (`t6\enemigo.bak`) | `enemy_set_range_vars` | con `agachado && false` en el juego, fallan 1767 | — |

### Las «igual»: cambiando el juego, no la prueba

Worktrees `oraculo_moh\worktrees\t6_mut`, `t6_mut2` y `t6_mut3`, en 093c5c7, con
`CARGO_TARGET_DIR=oraculo_moh\target_t6w` (y `target_t6w2`).

- **Cómo.** Scripts en `oraculo_moh\t6\mut`: `mutaciones.py` (cada mutación es un texto del juego y su cambio),
  `aplicar.py` y `correr*.sh`. Resultados en `resultados*.txt` y un log por mutación.
  - Cada mutación cambia un archivo del juego (`crates/sim` o `crates/game`), nunca la prueba. Corre la prueba que
    toca (las de `t6_m05.rs`, o `replay oraculo` entero para las de los objetos) y deja el worktree limpio
    (`git checkout -- crates`).
  - `replay oraculo` cuenta como fallo si alguna grabación cambia respecto a su `.estado`.
- **Tres tropiezos míos, corregidos:**
  - En la primera tanda, las dos de `replay oraculo` corrieron una prueba vacía (un `\r` en la lista). Se repitieron
    en la segunda.
  - `crear_solido` se quedó sin memoria en la segunda tanda (`crear_solido_sin_memoria.log`). Se repitió en la
    tercera.
  - `menor_o_igual` y la primera `crear_sin_init` no se aplicaron (el texto salía dos veces). Se rehicieron con más
    contexto.
- **Al acabar,** los tres worktrees se quitaron.

[TABLAMUT]

**Lo que dicen las que pasan.** Ninguna sostenía una «igual» sin otra mutación que falle en la misma función, salvo
las que ahora son excepción:

- `UnregisterObjectMessages`, `MsgEvent_HasReceiver`, `Obj_IsDying` e `inl_HandleValid`: solo en vacío. Lo cuentan
  las llamadas completas del nativo (`oraculo_moh\t6d`: `Obj_IsDying` da 0 en las 204, `MsgEvent_HasReceiver` 1 en
  las 195 e `inl_HandleValid` un objeto válido en las 29).
- `AnimProp_Update`, `SolidProp_Update`, `AnimSpinProp_Update` y `Prop_OnTouch`.
- `Obj_NotifyTriggers`: antes de los cortes no encuentra volúmenes con acción.

Las demás que pasan son ramas que no corren en ninguna corrida, anotadas en su fila:

- el reloj de los guiones, porque ningún guion atiende `MSG_TICK` en los tramos comparados;
- la orden 3 de `Level_SetState`;
- la entidad ya creada de `Entity_SpawnOnce`;
- las banderas del guion y el `<` entero con iguales en `Script_Run`;
- la caja girada de `Trigger_InBox`;
- el disparo del arma fija;
- la guiñada de partida del arma y la var1 del que gira;
- los ámbitos del que manda y del otro (`inl_ScopeObj`, `inl_ScopeEntity`), porque los guiones de los tramos
  comparados solo leen el propio. Los vectores dan el ámbito 0 (objeto) y el 3 (disparador) en las 1657 llamadas
  guardadas. Con el propio cambiado, las dos fallan (`ambito_propio_otro`, `ambito_entidad_otra`).

## Commits, en orden

| Commit | Qué |
|---|---|
| d55c8d5 | nativo: Opción `--vectores-mem` para el tope de líneas `mem` por llamada |
| 2a0ffa3 | sim: Bitácora de los eventos que corren los guiones, para las pruebas del oráculo |
| 1360cba | sim: El jugador corre el guion de su entidad de inicio (con `guiones_eventos`, `guiones_estado` y la divergencia de `MSG_REMOVED`) |
| 38e0339 | replay: Trazas de regresión con el guion del jugador |
| d0f256b | oraculo: Pruebas de T6 de las etiquetas, los volúmenes, los objetivos y los colores animados |
| f39eccb | oraculo: Pruebas de T6 de la carga de la escena y las entidades |
| 80c43f7 | sim: El arma fija cabecea con la cruceta sin triángulo y con el stick izquierdo |
| 44a2af7 | docs: El orden del jugador y el arma fija, y el suelo de los objetos fijos |
| 0c8309a | nativo: Emula las escrituras con un inmediato en la memoria baja |
| 240a718 | oraculo: Enemy_SetRangeVars con el jugador agachado del nativo |
| 093c5c7 | docs: La matriz del jugador que leen los soldados, también muerto |

[COMPILA]

## Verificación

[VERIFICACION]

## Decisiones y riesgos

- **Las holguras de los guiones.** Los sucesos se comparan con holgura de paso: 0 a 2 los directos y −1 a 4 los de
  la cola. Las dos salen de lo que hace el nativo en el tiempo libre del fotograma (crear entidades de la cola, un
  mensaje por paso libre), declarado en «Nada depende del tiempo de CPU». El precio: un suceso de la cola movido un
  paso no se ve.
- **El reloj de los guiones (`MSG_TICK`) no queda probado.** Con el reloj un paso tarde o cada 11 pasos, las pruebas
  pasan (`tic_desfasado`, `tic_mas_lento`), porque ningún guion atiende `MSG_TICK` en los tramos comparados.
- **Los cortes.** Cada corrida que no se compara entera tiene su corte y su motivo en `CORTES`. Todos son de fuera de
  los guiones: muertes del jugador en pasos distintos, una bala que da en otro sitio, el borrado fuera de la vista y
  la cola de aparición. Desde el corte no se compara nada de esa corrida. Las 17 corridas sin corte se comparan
  enteras.
- **Ramas que no corren en ninguna corrida, aunque la función sí:**
  - `Level_SetState`: solo las órdenes 1 (la música, que no se compara) y 2 (los objetivos primarios). La 0
    (niebla), la 3 (nivel ganado) y la 4 (alarma) no salen.
  - `Entity_SpawnOnce`: la entidad ya creada. En las 398 llamadas aún no lo estaba.
  - `MsgEvent_HasReceiver`: el mensaje 0 en la cola. Ningún INIT pasa por la cola.
  - `Script_Run`: las banderas del guion (`SCOPE_SCRIPT_FLAG`). Con el índice cambiado, las pruebas pasan.

  Las cuatro van anotadas en su fila.
- **Lo que hace el nativo sin el port, en un mismo paso.** `ScriptSound_Play` sale en el paso siguiente en el
  comparador P, porque el nativo corre ese guion en la espera del VSync. No es un fallo del port; queda como
  excepción P con el motivo.
- **El `rand()` de la carga.** El objeto que gira de 1_1 arranca 4 pasos tarde en el port (`informe_objetos.md`,
  pregunta 1). Las funciones del objeto hacen lo mismo que el C. La diferencia es el número de llamadas a `rand()`:
  cuando se crea el objeto, el nativo lleva unas 2 más que el port, y al final del paso 1, 43 más. Es el mismo
  «primera diferencia: paso 1 rand.semilla» de casi todos los `.estado`. Está fuera de M05; lo anoto para la fase
  siguiente.
- **Las balas de la ametralladora fija.** El volcado del port las etiqueta `TYPE_BULLET`. En el C son
  `TYPE_ENEMY_BULLET` con `OBJ_PLAYER_SHOT`. Ninguna grabación dispara la ametralladora en el tramo comparado, así
  que no se ha visto en datos. Lo dejo anotado en la fila de `FixedGun_Update`: el disparo nunca se compara.
- **Detalles de la alarma sin datos.** `Alarm_*` no corren en ninguna grabación. Leyendo, el port sigue al C salvo
  dos detalles menores de `informe_objetos.md`: la voz 0 en `Alarm_OnDelete`, y el final del toque estimado por
  duración. No los he cambiado sin datos del nativo que los prueben.
- **Las pruebas de la carga** las escribió un subagente (`t6_carga.rs`, informe en `t6\informe_carga.md`). Las he
  repasado y he integrado el archivo (f39eccb). Cada una lee los punteros que deja el nativo y los compara con lo
  que lee el parser del port. Mutando el parser, fallan todas, salvo `AlignUp`, que no tiene código del port.
- **El orden jugador/arma fija** se declara en vez de cambiarse. Cambiarlo es mover el paso de todos los objetos
  antes del jugador, que es la divergencia ya declarada y toca todo el mundo.
- **La nota 3** se declara: el cuerpo del port no copia la cámara de la muerte. Solo lo vería un casco al que da una
  bala del jugador ya muerto.
- **El CSV** se rellena con `oraculo_moh\t6\csv\filas.py`. Solo cambia mis 172 filas y sus cinco columnas
  (`ejecucion`, `resultado`, `prueba`, `commit`, `excepcion`). `revisada_por` y `revision_excepcion` quedan como
  estaban. Aparte, las dos filas de T5 de la nota 6.

## Lo que necesita la fase siguiente

- **El `rand()` de la carga y del paso 1** (riesgo de arriba): quién gasta en el nativo las llamadas de más.
- **Las holguras de paso** de los guiones, si se quiere distinguir un suceso de la cola movido un paso. Haría falta
  emular en el port el tiempo libre del fotograma, que es una divergencia declarada.
- **Las ramas sin datos:** la alarma (`Alarm_*`), las órdenes de nivel 0, 3 y 4, los objetivos que se quitan o se
  cumplen, y las banderas del guion. Haría falta una grabación que llegue a esos guiones (por ejemplo, ganar un nivel
  o encender la alarma).
- **Una grabación con un guion que atienda `MSG_TICK`**, para probar el reloj de los guiones.
- **Fase de imagen:** las P de dibujo (`Scene_Draw`, `Prim_*`, `Tim_UploadList`, `FixedGun_Draw`, `BoxProp_Draw`) y
  los colores animados en pantalla.
- **Worktrees de otras tandas** que siguen en `oraculo_moh\worktrees` (ver «Verificación»).

## Tabla por función

La prueba va abreviada; los nombres son de `tools/oraculo/tests/t6_m05.rs` (`t6_carga.rs` donde se dice). El texto
entero está en las columnas `prueba` o `excepcion` del CSV.

[TABLA]
