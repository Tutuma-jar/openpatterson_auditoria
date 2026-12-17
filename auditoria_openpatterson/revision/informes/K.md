# Informe K: clasificación de las 1 601 funciones y confirmación de las 608 NA

Sesión K, de solo lectura. No he tocado el repo ni el decomp, no he compilado nada ni he hecho commits. El port se leyó en
una instantánea de HEAD `db5403e` sacada con `git archive` al scratchpad, así que lo que N1 escribía a la vez no afecta.

## Qué se hizo

- **`revision/funciones.csv`** (2 209 filas, UTF-8, coma, las 20 columnas del prompt, mismos `id` y mismo orden que
  `v2/inventario_HEAD/decomp_funciones.csv`). Rellenas: `id`, `funcion`, `modulo`, `tanda`, `config`, `tipo`,
  `archivo_decomp`, `equivalente_port`, `metodo`, `programa`, `motivo_metodo`, `na_confirmada` y `notas`. Las columnas
  de las tandas (`ejecucion`…`revisada_por`) quedan vacías.
- **`revision/herramientas/comprobar_funciones.py`**: el validador (detalle abajo).
- **Cómo se clasificó.** Cada módulo lo hizo un subagente con el mismo brief. Leía cada función en el decomp, buscaba su
  equivalente en el port leyendo el código (las pistas del inventario solo como punto de partida), decidía V/T/P y lo
  justificaba en una frase. Las 608 NA se repartieron en dos subagentes que leyeron cada función del decomp: las de C
  una a una y las asm de `sdk/` por su unidad y su símbolo PSY-Q. Al principio lancé 15 subagentes a la vez; por orden
  del usuario, relayada por la orquestadora, paré 13 y los reanudé de dos en dos sin perder su trabajo.
- **Lo que revisé yo:**
  - una muestra de 20 filas de 12 módulos, leyendo la línea citada del port y su doc frente a la función del decomp.
    Todas cuadraban; algunas correspondencias son laxas pero correctas (p. ej. `Text_RemoveAt` → `paso_guiones`);
  - todas las salidas por script: ids, orden y formato de las citas;
  - que **cada una de las 1 705 citas `ruta:línea (fn)` cae en una línea de HEAD que contiene ese nombre**. Solo
    fallaron dos (`pose.rs:27` era el doc de `slerp`, que está en la `:28`) y las corregí;
  - las 10 NA refutadas, leyendo el decomp: `CHEAT_WIREFRAME` sí se llama en `main_loop.c:982`, y el montón lo lee
    `player.c:1787`.
- **No hecho, a propósito:** decidir si el port está bien. Eso queda para las tandas.

## Commits

Ninguno: la sesión es de solo lectura y no escribe en el repo.

## Verificación

```
> python revision/herramientas/comprobar_funciones.py --repo C:/Users/Pablo/Documents/Proyectos/openpatterson_rust
filas: 2209; NA confirmadas: 598; NA no confirmadas: 10; citas al port: 1705 (comprobadas en db5403e)
  M01: P=11, T=53, V=31
  M02: P=6, T=29, V=70
  M03: P=7, T=60, V=23
  M04: P=13, T=54, V=61
  M05: P=17, T=120, V=35
  M06: P=59, T=23, V=14
  M07: P=66, T=25, V=5
  M08: P=19, T=40, V=17
  M09: P=40, T=80, V=27
  M10: P=56, T=53, V=27
  M11: P=40, T=117, V=5
  M12: P=26, T=134, V=5
  M13: P=35, T=72, V=26
  NA: P=2, T=3, V=5
RESULTADO: OK
```

`cobertura_oraculo.py` lee el CSV sin errores de formato: «NA confirmadas: 598/608». Termina en FALLO, como debe,
porque faltan las tandas.

### Recuento

| módulo | tanda | filas | V | T | P | sin equivalente |
|---|---|---|---|---|---|---|
| M01 | T3 | 95 | 31 | 53 | 11 | 21 |
| M02 | T2 | 105 | 70 | 29 | 6 | 6 |
| M03 | T5 | 90 | 23 | 60 | 7 | 20 |
| M04 | T4 | 128 | 61 | 54 | 13 | 11 |
| M05 | T6 | 172 | 35 | 120 | 17 | 24 |
| M06 | T7 | 96 | 14 | 23 | 59 | 21 |
| M07 | T8 | 96 | 5 | 25 | 66 | 50 |
| M08 | T9 | 76 | 17 | 40 | 19 | 18 |
| M09 | T9 | 147 | 27 | 80 | 40 | 35 |
| M10 | T10 | 136 | 27 | 53 | 56 | 67 |
| M11 | T10 | 162 | 5 | 117 | 40 | 91 |
| M12 | T10 | 165 | 5 | 134 | 26 | 83 |
| M13 | T1 | 133 | 26 | 72 | 35 | 46 |
| **total** | | **1 601** | **346** | **860** | **395** | **493** |

- **Por programa:** `nativo_level` 924, `nativo_shell` 463 y `nativo_level2p` 224. Suman 1 611: las 1 601 más las 10
  NA refutadas.
- **Por tanda:** T1 141 (133 + 8 NA), T2 105, T3 95, T4 128, T5 90, T6 172, T7 96, T8 98 (96 + 2 NA), T9 223 y
  T10 463.

## NA: 598 confirmadas, 10 no

- **Confirmadas (598):**
  - las 349 asm de `src/main/sdk` y `src/shell/sdk`: son `INCLUDE_ASM` en unidades que
    `config/slus_009.74.yaml` marca como SDK de Sony (PSY-Q 4.6). Las 54 `func_` sin nombre se confirmaron por su
    unidad;
  - el C de PSY-Q: libgpu, libspu, libsnd, libds, libpad, libcd, libapi, libc2 y FntPrint;
  - libmcrd, libpress y la E/S de la tarjeta;
  - `__start`, la carga de overlays, el CD y los flujos de LEVEL, y la memoria de los menús.

  Cada fila lleva su motivo en `na_confirmada`.
- **No confirmadas (10).** Tienen método, programa y tanda:

| id | función | método | tanda | por qué |
|---|---|---|---|---|
| src/level/cd.c:554 | Mem_AllocFromSizes | V | T1 | Elige el tramo del .bsd y con él fija `g_ObjDefCount`; se compara con `Bsd::parse` (`assets/src/bsd/mod.rs:87`). Depende del montón libre. |
| src/level/cd.c:602 | CdLoadFileBestFit | V | T1 | Parsea la tabla de tramos del sector 0 del .bsd, que el port también parsea. Solo la E/S es NA. |
| src/level/free_later.c:12 | inl_StripVisible | P | T8 | Parte del dibujo en alambre. |
| src/level/free_later.c:82 | Compartment_DrawWire | P | T8 | Escenario en alambre (LINE_G4) con el truco `CHEAT_WIREFRAME`, alcanzable desde `main_loop.c:982`. El port no lo tiene. |
| src/main/main_text2.c:381 | InitHeap | T | T1 | Fija `g_HeapFree`, que lee el juego (el fuego rápido, en `player.c:1787`). |
| src/main/main_text2.c:428 | HeapAlloc | T | T1 | Igual que la anterior. |
| src/main/main_text2.c:530 | free | T | T1 | Igual que la anterior. |
| src/main/main_text2.c:733 | CdGetRootDir | V | T1 | Raíz ISO9660; frente a `disc/src/iso.rs:40 (read_tree)`. |
| src/main/main_text2.c:768 | CdSearchFile | V | T1 | Ruta → lba y tamaño; frente a `disc/src/lib.rs:90` e `iso.rs:123 (find)`. Diferencias ya vistas: el original baja 8 niveles y el port 16, y el port no distingue mayúsculas. |
| src/main/main_text2.c:918 | CdFindInDir | V | T1 | Registros de directorio; frente a `iso.rs:65 (read_dir)`. El original redondea los sectores hacia abajo (`size>>11`) y el port hacia arriba (`div_ceil`). |

## Decisiones tomadas sin preguntar

1. **Programa:**
   - `src/shell*` → `nativo_shell`;
   - `src/level2p` o `config` = `2P` (las 39 de M09 y 1 de M13 en `src/level`) → `nativo_level2p`;
   - el resto de `src/level` y `src/main` → `nativo_level`.
2. **V exige una fn del port a la que llamar.** 46 filas que los subagentes dejaron en V sin equivalente pasaron a T
   (29) o a P (17), y en `notas` pone «[K: era V, pasa a …]». Son helpers puros sin fn en el port: `inl_Abs/Min/Max`,
   `PadHistory*`, `CtlAxis*`, `VisNode_*`, `actor_track`/`model` de la shell, `Movie_*`, etc. Las tandas pueden
   devolverlas a V si escriben el adaptador.
3. **NA refutadas:** las del CD del SLUS y las del montón van a T1 (M13: arranque y memoria). Las del alambre van a T8
   (M07: dibujo).
4. **Funciones vacías o de depuración** de los módulos (`*_Stub`, `PrintControlConfig`, `DebugPrintf`, los ganchos
   vacíos de `screen.c`…): siguen en su módulo con T o P y `ninguno`, porque el prompt no permite NA dentro de los
   módulos. Son candidatas claras a `excepcion` en su tanda.
5. **Las citas apuntan a la línea del `fn` en `db5403e`.** Si N1 u otras sesiones cambian esos archivos, las líneas se
   moverán. El nombre entre paréntesis sirve para encontrarlas; el validador con `--repo --commit <hash>` dice cuáles
   ya no cuadran.
6. **Las asm de `src/main/sdk` de M13 (las 30 de libgte/libc):** V las matemáticas que tienen fn en el port
   (`rsin`, `ratan2`, `SquareRoot*`, `RotMatrix*`, `rand`…), P las que solo cargan registros del GTE o las usa el 3D de
   los menús, y T `RotTrans`/`RotTransSV` (cámara).

## Riesgos, dudas y posibles hallazgos

- **Pistas del inventario:** muchas estaban mal. Los subagentes corrigieron unas 300 (en la mayoría la línea apuntaba
  al comentario y no al `fn`, pero hay decenas que apuntaban a otra cosa: tests, campos, constantes o una fn sin
  relación) y rellenaron más de 150 que venían vacías. Ejemplos de las erróneas del todo:
  - `Level_ReadOptions` → `enemigo.rs:1093`;
  - `Obj_Create` → `proyectil.rs:1738`;
  - `shell_entry` → `exe.rs:136` (es la entrada de un PSX-EXE);
  - `Compartment_CullTree` → el campo `mask0`.
- **V con matices** (el vector necesitará adaptador o tolerancia):
  - **cálculos en flotante en el port:** `Matrix_FromPosRotScale`, `Sound_CalcVolume`, `Burst_*`, `Player_AimCamera`;
  - **azar con otro generador** (misma LCG), que hay que sembrar desde el nativo: `Debris_Create`, `Burst_*`,
    `Explosion_UpdateParts`, emisores del V2;
  - **fns privadas del port:** `Animador::orden`, `paso_polvo`, `estado_nivel`, métodos de `EstadoV2`;
  - **fns del port que solo usan las pruebas:** `Caja::segmento`, `rayo::esfera`, `porcentaje`.
- **Posibles divergencias no declaradas**, apuntadas para que las miren las tandas (no las he juzgado):
  - **T9:** `ResetLevelStats` de LEVEL2P se ejecuta en cada reaparición, y `reaparecer` no pone a cero las
    estadísticas;
  - **T9:** `Level_SetState` en LEVEL2P no hace la música (1) ni la alarma (4), y el port sí;
  - **T9:** `AnimCmd_Nop73` en LEVEL2P no hace nada, y el port ejecuta la alarma de LEVEL;
  - **T9:** `SpawnByType` en LEVEL2P solo crea `TYPE_SOLID_PROP`;
  - **T9:** `Player_SetCrouching`, `Player_CenterCrosshair`: el port usa las constantes de LEVEL;
  - **T5:** `inl_ObjPart` suelta el acople desde los pies;
  - **T4:** las órdenes de luces se saltan sin una divergencia declarada que las nombre;
  - **T10:** `calib_menu.c`/`config_menu.c` no salen en la lista de pantallas que faltan;
  - **T1:** `CdSearchFile` (niveles y mayúsculas) y `CdFindInDir` (redondeo de sectores).
- **Ritmo distinto del original:**
  - **`MsgSys_ProcessNextMessage`:** el original reparte eventos en la espera del VSync (`idle.c`) y el port vacía la
    cola al final del paso, así que la traza T puede desfasarse entre pasos;
  - **la alarma:** el port la lleva por paso y el original por VSync.
- **Estado fuera de la simulación:** estas T necesitan que el volcado del port incluya estado de `app`, o pasar a P:
  - los efectos solo visuales (`Sparks/Burst/Debris_Update`) viven en `app` (`Efectos`/`Estallidos`);
  - la cámara en primera persona vive en `app/src/lib.rs:401 (camara)`.
- **El montón (`g_HeapFree`):** si el fuego rápido entra en la comparación, también cuentan `malloc`, `calloc`,
  `HeapCalloc`, `ResetHeap` y `CdLoadFile` (reserva `size+1`), que siguen confirmadas como NA. El valor depende de
  cómo monte N1 el montón.
- **`CtlDigitalSetAccel`** cita constantes (`jugador.rs:23/28`), no una fn.
- **El asm no está en el decomp** (no hay `asm/`): las 54 `func_` del SDK se confirmaron por su unidad y su huella,
  sin leer las instrucciones.

## Lo que necesita la siguiente fase

- **`funciones.csv`** está en `revision/`, una fila por función.
  - Cada tanda filtra por `tanda` = `Tn`. Las NA con `na_confirmada` = `no:` también llevan tanda.
  - `equivalente_port` usa el formato `ruta:línea (fn)`, varias separadas por `; ` (o `ninguno`, con el motivo en
    `notas`), con las líneas de `db5403e`.
- **Validar después de editar:**

  ```
  python revision/herramientas/comprobar_funciones.py [--repo <repo> [--commit <hash>]] [--csv <otro.csv>]
  ```

  Comprueba:
  - las columnas y el orden, y que haya 2 209 filas;
  - que los ids, el orden, `funcion`, `modulo`, `config`, `tipo` y `archivo_decomp` sean los del inventario;
  - la tanda de cada módulo y el programa que le toca por carpeta y config;
  - V/T/P, y que `motivo_metodo` no esté vacío;
  - que `ninguno` lleve `notas`;
  - las NA: `sí: …` sin método, o `no: …` con método, programa y tanda;
  - con `--repo`, que cada cita exista en el commit y que su línea contenga el nombre de la fn.

  Por defecto usa el commit de `inventario_HEAD/commit.txt` (`db5403e`). Cuando las tandas cambien código, pasad
  `--commit HEAD` y actualizad las citas que se muevan.
- **Material de trabajo:** las salidas de cada subagente, el script que las junta (`montar.py`, con mis correcciones)
  y las dudas por módulo están en la carpeta de notas compartida:
  `C:\Users\Pablo\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_236b81bc-98a6-4ca3-a3ea-54bed18cf9e2\K\`.

## Qué probar jugando

Nada: esta fase no cambia el port.

## Anexo: dudas por módulo (las que dieron los subagentes)

Los recuentos de cada cabecera son los de los subagentes, antes de que pasara a T/P las V sin equivalente. Los finales
están en la tabla de arriba.

### M01 (95: V44 T41 P10; 21 sin equivalente; ~30 pistas corregidas)
- CtlDigitalSetAccel (control.c:117) cita constantes ACEL_ANDAR/ACEL_GIRO (jugador.rs:23/28), no fns.
- CtlAxisRead (control.c:245) V contra con_mando + EjeDigital::leer: aproximación (zona muerta fija 20 %, sin curva; divergencia declarada).
- PadRead (pad.c:140), PadUpdate (pad.c:280): solo la vibración es comparable; lectura de hardware en crates/platform/src/mando.rs.
- Player_AimCamera (player.c:1062) P: el port la calcula en flotante en app/src/lib.rs:401 (camara); podría ser T sobre lookGoal.y.
- Weapon_GetBarrelPoints (projectile.c:817) V, pero en el port es un cierre dentro de disparar sobre puntos precalculados (no llamable suelto).
- Ladder_Create, PendingEntity_Drop/Set (builtin.c:78/165/186): equivalente laxo (final de jugador.rs paso; escaleras sin volúmenes, divergencia declarada).
- NewLife_Stub, LevelFree_Stub, PlayerDead_Stub (vacías) y PrintControlConfig (solo printf): T y ninguno; candidatas a excepción.
- Weapons_SetAmmoText (projectile.c:1542): correspondencia indirecta con assets/src/armas.rs:374.
### M02 (105: V70 T29 P6; 6 sin equivalente)
- Sin equivalente: Zones_Collect, Floor_ListZones, Walls_ListZones, Obj_ClearPartsTouched, Obj_TraceFromPrev, Obj_CalcPartsBox.
- Pistas corregidas: Zone_Register, Obj_TraceMove, Obj_RayPartsFromPrev, Projectile_SetTracer, Bullet_Create, Pellet_Create (fn equivocada); Zone_FloorAt, Rocket_Create, Obj_DefaultOnDamage ampliadas; casi todas las líneas desplazadas respecto a db5403e.
- Dudas: Obj_TraceLine (obj_collide.c:286) y Obj_TraceSphere (:981) en V contra Caja::segmento / rayo::esfera, que solo usan las pruebas (producción: corte_cara y cálculo en línea en mirar_enemigos). Obj_TraceMove (:404) en V contra corte_cara con método distinto. Obj_Collide (:423) y Obj_SlideOnWalls (walls.c:822) en V aunque podrían ser T. Obj_FacesAlong (:589), Obj_PartsTouch (:904) puras pero T por ir en línea. Obj_CalcHitPoints (:1143) T, repartido entre carga y paso. Projectile_AnglesToTarget (projectile.c:885) el port usa angulos_mira y no CameraCtl.look. Projectile_OnDelete (:756): sin voz de granada rodando ni enganche por handle en el port. Obj_CalcPartsBox: no se miró LEVEL2P.
### M03 (90: T60 V23 P7; 20 sin equivalente; 18 pistas corregidas de fondo)
- Sin equivalente: 10 de enemy_pool.c (divergencia «Sin límite de soldados vivos»), Blood_Add/Draw/Land/Update (violencia 0 en el disco: muerto en el original), Ai_HasLineOfSight (divergencia consulta 46), Enemy_FreeAttachments, inl_ClearOwner, EnemyUpdate_Stub, Pickup_Update, MsgPickup_Init (vacías).
- Ai_InSightsOf (ai_sight.c:212) T: en_la_mira usa rumbo/cabeceo del jugador, no pose ni throwPoint.
- Obj_FindNearestOfType/Obj_FindNearest (:387/:420) T aunque casi puras: el port busca en vista.otros/enemigos.
- Path_FindByKey/Path_NearestPoint (:532/:547) T: puras pero inlinadas en conducta (enemigo.rs:3254).
- DustPuffs_Update (blood.c:135) V: paso_polvo privado y guarda un gris en vez de r,g,b.
- inl_EnemyWeapon (enemy_attach.c:350) V: se compara la tabla g_EnemyWeapons frente a armas_enemigo.
- Enemy_InitAttachments (:56) T: acoples() parte de DefSoldado.
- inl_ObjPart (:615): el port suelta el acople desde los pies y no desde la pieza; sin divergencia declarada (posible hallazgo para T5).
- Emisores del V2 (v2.c:172/204/235) V: métodos privados de EstadoV2 con el rand de la partida.
- V2_OnDelete (v2.c:537) P con seguir_luz: indirecto.
### M04 (128: V61 T54 P13; 11 sin equivalente; 56 pistas corregidas y 61 rellenadas)
- Sin equivalente: AnimCmd_Spawn, PadClearPrevious, SetLightColor/SetLightDir/SetAmbient/ApplyLights (el port las salta con `largo`; sin divergencia declarada que las nombre), Gte_SetObjMatrix, DrawNoModel_Stub, ObjLights_Stub, TexAnim_ResetSlot, TexAnim_ResetAll.
- AnimCmd_* que solo tocan el Animador en V, pero Animador::orden es privada: habría que llegar por avanzar/disparadores (si no, T).
- Ai_AvoidWalls / Ai_TurnToward en T (métodos privados de Enemigo), casi matemáticas.
- Obj_PoseSkeleton V sobre mezcla/paso de app personajes.rs (divergencia declarada); Obj_UpdatePose P.
- Matrix_FromPosRotScale V contra render/escena.rs obj_matrix en flotante: comparación aproximada.
- Gte_SetPosRotScale con obj_matrix como parcial (el port compone vista·modelo en la GPU).
- TexAnim_Register parcial (tsp.rs:429 + game/escenario.rs:21): el port no tiene plazas.
### M05 (172: T120 V35 P17; 24 sin equivalente; 25 pistas corregidas y 80 rellenadas; líneas de guion.rs desplazadas 1-2)
- Sin equivalente: streaming de compartimentos (CompStream_*, Compartment_Free, Scene_OnDelete), SpawnQueue_*, Prim_SelectBuffer/Begin/End, vacías (DebugPrintf, SceneFree_Stub, CreatePlayer_Stub), FreeHandlerRegData/Registration, MsgSys_Shutdown, FixedGun_OnTouch (sin caja de choque en el port), BoxProp_Draw.
- MsgSys_ProcessNextMessage (script.c:373) → paso_guiones: el original ejecuta eventos en la espera del VSync (idle.c), el port al final del paso; el reparto entre pasos puede diferir.
- ScriptTexAnim_Step/SetFrame (event.c:361/366) T; podrían ser V o P.
- Alarm_Update (prop.c:786) P (sirena por SPU), el resto de Alarm_* T; el port por paso, el original por VSync.
- RegisterMessage/UnregisterMessage (script.c:609/704) T; V si se compara la tabla vía Guiones::registrar/quitar.
- Objective_Add/Remove V; Objective_Complete/IsDone T (dentro de instruccion).
- Entity_OnLeave (spawn.c:129) y SpawnEntity (spawn.c:42): aproximado (escalera en jugador.rs paso; sin PendingEntity).
- FreeLevelData (load_scene.c:194) P.
- Script_PushVar y PushVarClass1..6 V: hace falta montar Mundo y Escenario.
### M06 (96: P58 T23 V15; 21 sin equivalente; 12 pistas corregidas de contenido)
- Sin equivalente: 6 de SmokeObj/SmokeSource (efecto 2 de los guiones, divergencia declarada), Music_AllocSpu/OnTransfer/OnIrq/Rewind (sin flujo por medios búferes, divergencia declarada), SpriteDesc_Init, inl_AboveSq, Smoke_SetTexture, Explosion_OnDelete, Panel_Free, Sound_FadeOutObj, Text_Clear y los 4 ganchos vacíos de screen.c.
- Debris_Create, Burst_Create/Spawn, Explosion_UpdateParts en V: el port usa otro generador (misma LCG) y Burst en f32; hay que sembrar el azar del port con el del nativo y comparar con tolerancia (si no, P).
- Smoke_Init/Update V contra Humo de proyectil.rs: solo la configuración del cohete; ramas ACCEL, DRAG, MATRIX, CENTERED sin equivalente.
- Sound_ToListener/CalcVolume V contra volumen_3d en f32 (recorte 0x3FFF declarado): tolerancia.
- Sparks_Update, Burst_Update, Debris_Update T con estado en la app (Efectos/Estallidos): el volcado debe incluirlo, si no P.
- inl_ObjOfPtr, Sound_FindFreeVoice, Sound_ResetBanks P (solo se ven en las órdenes SPU).
- Fundidos (fade.c) P aunque el port los reduce a contadores; ScreenFade_Find T.
### M07 (96: P63 T25 V8; 50 sin equivalente; ~18 pistas corregidas; Compartment_CullTree apuntaba al campo mask0 → ninguno)
- Sin equivalente sobre todo por el dibujo con búfer de profundidad (sin OT, frustum ni recorte por nodos/máscaras: divergencias declaradas); view.c, inlines de render.c, Tri_Subdivide, Ot_Splice, modos de cámara de persecución y lateral.
- Camera_UpdateLookAt (camera.c:368) y Camera_Follow (:494) T: la primera persona solo vive en camara() de app/src/lib.rs:401, fuera de la simulación; quizá P.
- Stars_Init (sky.c:170) V: solo posiciones con la misma semilla; el color diverge por diseño.
- Sky_FillGradient (sky.c:284) V contra sky_bands; P si no hay vectores.
- view.c (Vec_Normalize, Plane_FromPoints, View_BuildFrustum, Plane_CalcD) P sin equivalente; Plane_Init/Delete, View_Init/Delete T.
- VisNode_Contains/Find, VisTree_FindAt (tsp.c:524/536/557) V sin nada del port con qué comparar.
- Camera_Init (camera.c:251) equivalente parcial.
### M08 (76: T40 V21 P15; 18 sin equivalente; ~15 pistas corregidas)
- Sin equivalente: cuerpo visible del otro jugador (divergencia declarada, apartado Red): 7 PlayerBody_*, Player_PoseBody, Player_InitBodyWeapon, PlayerBody_InitHead/InitCam, inl_CopyMatrix, inl_LenXZ; PrintControlConfig, Player_OnDelete, Player_SetHandlers, Player_CountHit.
- Pickup_Create (level2p/pickup.c:26) T.
- Player_OnTouch (level2p/player.c:1948) V (separar/apartar), pero la rama de Obj_Collide pide T.
- Player_AddKills (:3414) T: dispara el fin de partida.
- Player_SetStanding/SetCrouching (:95/:139) y Player_CenterCrosshair (:2936) V, pero el port usa las constantes de LEVEL (ojo agachado -0x50 vs -0x96; mira 0x83/120/0x56 vs 0x47/0x3C/0x2B): posible hallazgo para T9.
- PlayerApplyOptions (:818) parcial: en el port ese combo activa el truco del salto de LEVEL y no suelta recogible; no carga esquemas.
- Player_InitBody (:1799) → Cuerpos::new (app/personajes.rs:629): floja.
- Player_AimCamera (:1643) T (flotante en app lib.rs camara).
### M09 (147: T79 P40 V28; 35 sin equivalente; 16 pistas corregidas de fondo)
- Pose_Blend, Pose_SlerpQuarter (pose.c:45/492) → bsd/pose.rs slerp (versión de LEVEL); en LEVEL2P solo las usa el cuerpo del otro jugador, que el port no anima.
- Pause_StrafeEdge/YawEdge (level2p/main_loop.c:589/603) → pausa.rs leer: aproximado.
- Posibles divergencias no declaradas (para T9): ResetLevelStats (level2p/main_loop.c:243) se ejecuta en cada reaparición y el reaparecer del port no pone a cero las estadísticas; Level_SetState (event.c:27) en LEVEL2P no hace música (1) ni alarma (4) y el port sí; AnimCmd_Nop73 (anim_cmd.c:1829) en LEVEL2P no hace nada y el port ejecuta la alarma de LEVEL; SpawnByType (builtin.c:154) en LEVEL2P solo crea TYPE_SOLID_PROP y el port no lo restringe.
- ShutdownSystem 2P (main_loop.c:116) P o T.
- Recorte del árbol (level2p/tsp.c:35/88/93/111/136) P sin equivalente (divergencia «Se dibuja el nivel entero»).
- display.c: la pantalla partida no existe en el port; solo DrawFrame, Frame_Begin, InitDisplay con equivalente parcial.
### M10 (136: P48 T47 V41; 67 sin equivalente; 16 pistas corregidas de fondo; shell_entry apuntaba a exe.rs:136 (entrada de un PSX-EXE), Model_Create a campos de sst.rs)
- Sin equivalente: actor_track.c, view.c, model.c (el port no monta modelos 3D ni actores en la shell: divergencia «La shell»), gfx.c (wgpu sin OT), liberaciones/memoria, partes de SPU/CD/MDEC de movie.c y sound.c.
- StrCmpNoCase (shell/inlines.h:64) → menus.rs buscar, pero el port compara con == y distingue mayúsculas.
- Movie_DecodeFrame (movie.c:389) V con decode_frame: el nativo saca VLC y el port RGBA; comparable solo a la salida del MDEC del arnés.
- Movie_StartStream/NextFrame (movie.c:314/357) T (órdenes de CD).
- progress.c y shell_main.c:326/382/804/876 V sobre Progreso.
- Screen_Draw (screen.c:151) P; su espera de 8 pasos (flujo.rs paso) sería T.
- Shell_Init/Shell_Exit (shell_main.c:139/499) T con mucha parte P.
- Screen_PlaySfx (screen.c:191) ninguno (callback de actores).
### M11 (162: T117 P40 V5; 91 sin equivalente; las 13 pistas corregidas: MenuImage_Load, MenuImage_Draw, MenuItem_DrawStyle1, Menu_RunFrame erróneas)
- Sin equivalente: pantallas de calibrado, esquema de mando, opciones de mando, desarrollo, créditos de DWI, contraseñas y galería (no implementadas; sus *_Create citan menus_de solo por la lectura del guion); OnLeave/OnDestroy/*_Free/Unload* (Drop); modelos 3D, actores, MenuBox_New.
- Commend_ShowMedals (commend_menu.c:89) T aunque casi pura (fusionada con ShowPage en un método de Shell).
- *_New (menu.c:16/36/100/144) T: equivalente Menus::leer entero.
- Menu_FreeAll (menu.c:166) ≈ volver, que repone clonando y no libera.
- Menu_SetMovieParams (menu.c:1165) ninguno (el port fija 320x240 y pasa parámetros en Salida::Video).
- Menu_SyncSelection (menu_draw.c:463): solo m_audio tiene equivalente; la rama ctrl no existe.
- Enigma_FindCode, Gallery_IsSetLocked: casi puras sin port, T.
- calib_menu.c y config_menu.c: docs/divergencias.md no las nombra entre las pantallas que faltan.
### M12 (165: T134 P26 V5; 83 sin equivalente; 16 de 17 pistas corregidas, varias apuntaban a tests de disco.rs)
- Sin equivalente: 47 de pantallas que faltan (mult_opt, play, uniform, pname, secret, slide: divergencia «Pantallas de la shell que faltan»), 7 de video_menu (inalcanzable en el original: OptionMenu_OnEnter oculta m_option_video), OnLeave/OnDestroy que liberan, lista/avisos/callbacks de tarjeta en load/save (una sola ranura, declarado), FindOptionU.
- *_Create → menus_de + flujo.rs new, T: el port no tiene creadoras por pantalla.
- TitleMenu_Create (title_menu.c:37) P (efecto 4 callado por SPU).
- Save_MakeTitle (save_menu.c:547) V contra progreso.rs porcentaje: solo el porcentaje (falta el +1 del nivel recién acabado, nombre de archivo, icono); porcentaje solo se usa en un test.
- Mission_LevelState/LevelStars (mission_menu.c:217/228) V contra estado_nivel privada (alternativa Progreso::abierto/nota).
- MovieMenu_OnLeave (movie_menu.c:161) débil (trozo de lib.rs tick).
- LoadMenu_OnDraw/SaveMenu_OnDraw: solo el Screen_Draw genérico.
### M13 (133: T62 V36 P35; 46 sin equivalente; las 51 pistas cambiadas, varias erróneas del todo: Level_ReadOptions→enemigo.rs:1093, Obj_Create→proyectil.rs:1738, Obj_DrawAll→hud.rs:117, level_entry→exe.rs:136, Obj_Delete→estallidos.rs, MainLoop→select de LEVEL2P)
- Las 30 asm de src/main/sdk (libgte/libc): V las matemáticas con fn en el port (ratan2, rand, srand, rsin, rcos, sin_1, SquareRoot0/12, RotMatrix, RotMatrixYXZ, ApplyRotMatrix, ApplyMatrixLV, MulMatrix2, TransposeMatrix) y libc_abs/labs/RotMatrixX sin equivalente; P las 12 que solo cargan registros o las usa el 3D de los menús (SetRotMatrix, RotTransPers, MulMatrix, SetTransMatrix, MulMatrix0, TransMatrix, ScaleMatrix, ApplyMatrixSV, OuterProduct12, RotMatrixY/Z); T RotTrans y RotTransSV (sim/camara.rs paso).
- Obj_UpdateMatrix (objects.c:258) V sobre gte.rs rot_yxz: el port solo guarda el giro; el vector compara solo esa parte.
- Frame_IdleStep/IdleWork (idle.c:14/40) contra paso_guiones: no es 1:1 (divergencia «Nada depende del tiempo de CPU»).
- Frame_VSyncCallback (T) y ShutdownSystem (P) sin equivalente, método discutible.
- Obj_InViewDist, Obj_TickOffscreen: ninguno (divergencia «Nada se borra fuera de la vista»).
- Level_ReadOptions rama 2P (cd.c:765): equivalente flojo (opciones 2P por línea de órdenes en el port).
- Handles (objects.c:2055-2152, inlines.h:167, level.h:3506) en T: codificación distinta en el port.
