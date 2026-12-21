# T9R6, agente 1: las 16 mutaciones vivas «la rama corre en el nativo pero la prueba no compara lo que cambia»

Solo lectura. Worktree `oraculo_moh/worktrees/T9R6`, decomp `moh99_decomp`, datos del nativo en `oraculo_moh/vectores_t9`
(las demás carpetas `t9b…t9f` son las mismas corridas, copiadas aquí). Guiones de esta carpeta:

- `indice.py` → `indice.txt`: cobertura y vectores de las funciones en todas las corridas.
- `bsd_anims.py`: animaciones de los `.BSD` del disco (nivel 12_x y los tres extras).
- `proyectiles.py` → `proyectiles.txt`: `Projectile_Create` de los jugadores: dueño (`vuelve.flags2`) y `WEAPON_PULL_BACK`.
- `burla.py`: `Player_UpdateDead` que piden la vida nueva y si el otro pierde `PL_CAN_TAUNT`.
- `acuerdos.py`: corridas de `partida_dos_jugadores` (acuerdo, primera muerte).
- `ejes.py`, `ejes2.py` → `ejes2.txt`: `PlayerAxisWith(Flag)` con stick, por la entrada del nativo.
- `granadas.py`: colocación de la granada en `Player_ThrowGrenade`.

Criterio (el de las revisiones anteriores): ERROR si la parte cambiada corre en el nativo, hay datos (o se sacan con
el arnés tal cual, p. ej. `--vectores-pasos`) y la prueba no la compara; OBSERVACIÓN si la rama no sale en el nativo o
compararla exige tolerar una divergencia declarada.

Un hallazgo general: varias pruebas del port **rehacen a mano el pegamento** que se muta (p. ej. `player_respawn`
llama ella misma a `reaparecer` + `reiniciar_potenciadores` + `elegir_salida`; `projectile_create` no ejecuta el port,
solo comprueba constantes), así que la mutación no puede morir aunque el resultado del nativo esté en los vectores.

---

## age1 — LoadExtraObjDefs: `*a += anims` → `*a += 0` (`crates/assets/src/bsd/mod.rs:152`)

| | |
|---|---|
| Qué cambia | Las listas `ObjDef::anim` de los `.BSD` extra dejan de correrse al juntarlas con el nivel. El nivel 12_x tiene 0 animaciones (`bsd_anims.py`: `numAnims=0` en 12_1…12_7), así que el 1.º extra (personaje p1, 36 anims) no cambia; el 2.º (p2, 36) pasa a usar las del p1 (mismos fotogramas por índice: sin efecto en la duración, quizá en las raíces) y el **3.º, el juego de armas (Set1, 27 anims), pasa a usar las animaciones del cuerpo del p1** (fotogramas 11,13,35,… en vez de 27,12,13,…). |
| C | `load_scene.c:465-503`: cada `.BSD` extra se reubica contra su propio búfer (`SceneDef_RelocAnims`, `ObjDef_Relocate` :499): las anims de cada ObjDef apuntan a su archivo. |
| ¿Corre? | Sí, siempre: 3 llamadas en el paso 0 de cada corrida (p. ej. `level2p_12_1`). |
| ¿Datos? | Directo: `LoadExtraObjDefs.txt` trae `mem g.g_ExtraObjDefs[k].anim` (puntero, p. ej. `level2p_12_1` llamada 3: `g_ExtraObjDefs[5].anim: 0 -> ram:801C901C`, `numAnims 17`), sin truncar para esos campos; no es un índice comparable directamente. Indirecto y fuerte: en el port las armas toman de ahí `Modelo::fotogramas` (`game/src/escenario.rs:994` y `:1034-1052`), `boca`/`cola` (`:1025-1026`) y `centros`. La duración de las animaciones del arma decide cuándo cambia la ranura: `centro_12_2/jugadores.txt` (que compara `partida_dos_jugadores`, sin acuerdo) tiene `ctl.slot` 0→1 en el paso 51 tras `Player_HolsterWeapon` en el 41, y la traza `jugador.obj.chan[0].toFrame/pos`. |
| Divergencia | Ninguna la cubre (la representación por índices es del port; el efecto en las armas no está declarado). |
| Nota | La tanda corrió age1 solo con `t9_partida` y `t9_jugador` (`mut1.py:56-61`), **no con `t9_level2p`**, que es donde está `partida_dos_jugadores` (compara `ctl.slot` en `centro_12_2`, `modos_*`, `mira0_12_2`). Es muy probable que ahí muera (no he podido correrlo: sin cargo). |
| Juicio | **ERROR**: la razón de la tanda («el índice de animación no lo lleva ningún vector») es falsa: el efecto llega a la duración de las animaciones del arma, que está en `jugadores.txt`. Matarla: correr la mutación con `t9_level2p` (si muere, la fila queda bien y sobra la nota); si no, comparar en `load_extra_obj_defs` que cada ObjDef extra con anims apunta a anims de su propio archivo (p. ej. `Modelo::fotogramas` del arma frente a las del `.BSD` del arma leído aparte). |

## agj1 — Projectile_Create: `WEAPON_PULL_BACK` retrocede `dist>>1` en vez de `dist>>2` (`crates/sim/src/proyectil.rs:1529`)

| | |
|---|---|
| Qué cambia | El retroceso del proyectil de las armas con `WEAPON_PULL_BACK` (1/2 en vez de 3/4 de la distancia boca-cuerpo). |
| C | `projectile.c:1114-1127`. En LEVEL2P la única arma con la bandera es `g_Weapons[2]` (flags 10), el bazooka. |
| ¿Corre? | Sí: 4 cohetes en `vectores_t9` (`proyectiles.txt`): `azar_12_3` llamada 59 paso 1432 (= `bazuca_12_3_1432`), `azar_12_4` 2 (llamada 105 paso 1466 y otra), `azar_12_5` llamada 121 paso 2577. Todos `Rocket_Create`, `ctlMode=9`, `alt=0`. |
| ¿Datos? | Sí: la salida de `Projectile_Create` trae la posición ya retrocedida, p. ej. `azar_12_3` paso 1432: `*vuelve.pos = (-345243648, 2818048, 128057344)`, con `*shooter.pos` en la misma llamada. |
| Divergencia | En el modo 9 el cuerpo del C copia la vista (`docs/divergencias.md:233-240` solo declara 0, 1, 7 y 8), así que no hay una declarada que obligue a tolerar; pero la posición exacta depende de que la boca del port (`punto_junta` con la pose del arma) dé la del nativo, cosa que nadie ha comparado. |
| Prueba | `projectile_create` (`t9_partida.rs:2339-2400`) **no ejecuta el port**: compara daño, vida y rapidez de la llamada con constantes. `Mundo::disparar*` es `pub(crate)`. |
| Juicio | **ERROR (débil)**: hay 4 llamadas con el dato y nada del `Projectile_Create` del port se compara. Matarla: crear los proyectiles del port en el paso del disparo (mundo del paso, o un envoltorio público de `disparar_con`) y comparar `pos` con `*vuelve.pos` (o, si la boca no es exacta, la distancia en planta al cuerpo tras el retroceso, que con la mutación pasa de 1/4 a 1/2). |

## agj2 — Projectile_Create: todo proyectil es del jugador 0 (`proyectil.rs:1405`)

| | |
|---|---|
| Qué cambia | `Tirador::Jugador(i)` → `Jugador(0)`: el dueño del proyectil (de quién son la baja y el «no me daña lo mío»). |
| C | `projectile.c:1094-1099`: `OBJ2_PLAYER1/OBJ2_PLAYER2` del que dispara pasa al proyectil (y `Handle_Set(&proj->hShooter, obj2)`, :1088). |
| ¿Corre? | Siempre que dispara un jugador: p. ej. `level2p_12_1` 111 llamadas, 28 del jugador 1 y 83 del 2; `mata2_12_4` 112 del 2 (`proyectiles.txt`). |
| ¿Datos? | Sí, en cada llamada: `*vuelve.flags2` (bit 0x1000/0x2000) y `*vuelve.ctl.hShooter`. Ejemplo: `level2p_12_1` llamada 1 paso 64, `*vuelve.flags2=4640` (0x1220: PLAYER1). |
| Divergencia | Ninguna. |
| Prueba | `projectile_create` no ejecuta el port; `player_on_damage_herida` monta el proyectil con el dueño del nativo. |
| Juicio | **ERROR**: dato en todas las llamadas, sin divergencia, y no depende de la geometría. Matarla: ejecutar la creación del port para el jugador `k` de la llamada (`shooter`) y comparar `tirador` con el bit `OBJ2_PLAYER1/2` de `*vuelve.flags2`. |

## ahb7 — PlayerBody_UpdateDead: la caída sin `inl_Rand(2)` (`crates/sim/src/jugador.rs:1409`)

| | |
|---|---|
| Qué cambia | Siempre `CAIDA_A` (0x19) y no gasta el `rand()` de la partida. |
| C | `player.c:668-672`: `Sound_Play(0, inl_Rand(2) + SND0_FALL_A, …)` y `PL_FALL_SOUND`. |
| ¿Corre? | En cada caída con golpe: `muere1_12_2` paso 1647, `mata2_12_5` pasos 1607 y 2906 (y 4606 del otro), `recoger_12_2` 1418, `mata2_12_2` 1684 (y 4682). |
| ¿Datos? | Sí, en la traza: `g.g_Voices[k].snd` en el paso en que se pone `PL_FALL_SOUND`: `muere1_12_2` paso 1647 `g_Voices[1].snd=25` (FALL_A); `recoger_12_2` 1418 `g_Voices[4].snd=26` (FALL_B); `mata2_12_2` 1684 `snd=26`. Salen las dos. La semilla de antes de la llamada no está en la traza (otros gastan `rand` en el mismo paso), pero se saca con el arnés tal cual: `--vectores-pasos` de `PlayerBody_UpdateDead` en esos pasos (las dos ventanas que hay, `toma_12_2_633` 625-641 y `pausa_12_5_2075` 2068-2082, no llegan a la caída). |
| Divergencia | No: `docs/divergencias.md:123-129` declara que no gastan el azar de la partida **el tono y el volumen** de los sonidos (también «los golpes del cuerpo al caer»); la elección entre las dos caídas sí la hace el port con el `rand` de la partida (`paso_cuerpo(..., rand)`), como el C. La razón de la tanda («el azar del port no es el del nativo») no se sostiene para esto. |
| Prueba | `player_update_dead` (`t9_partida.rs:1673-1870`) compara `PL_FALL_SOUND`, la animación y la posición del cuerpo, no `partida.sonidos_cuerpo` ni la semilla. |
| Juicio | **ERROR**: hay dato (qué caída suena, en la traza) y la semilla se saca con una ventana. Matarla: en el paso de la caída, sembrar el `rand` con la semilla de antes de la llamada de la ventana y comparar el sonido de `sonidos_cuerpo` con `g_Voices[].snd` (y la semilla de después). |

## ahn2 — Player_NewLife: en la partida no se elige punto de salida (`crates/sim/src/partida.rs:758-760`, `if activa` → `if !activa`)

| | |
|---|---|
| Qué cambia | Al volver (`SucesoJugador::Vuelve`) en un mapa de partida no se llama a `elegir_salida`: el jugador reaparece donde lo deja `reaparecer`. |
| C | `main_loop.c:349-364`: con `respawn`, `Player_PickSpawnPoint(obj)` (:355-356); desde `Player_Respawn` (`main_loop.c:478-486`). |
| ¿Corre? | Sí: 44 llamadas de `Player_NewLife` con `respawn=1` y 39 de `Player_Respawn` en `vectores_t9`. |
| ¿Datos? | Sí: `Player_Respawn.txt`/`Player_NewLife.txt` traen la posición de después; p. ej. `mata2_12_5` `Player_Respawn` llamada 1 paso 1618: `*obj.pos.x` 81287104 → `despues` −52690944. |
| Divergencia | Ninguna. |
| Prueba | `player_respawn` y `player_new_life` (`t9_partida.rs:1971-2072`) **llaman ellas mismas** a `reaparecer` y `elegir_salida`; el camino del port (`partida_jugadores`, `pub(crate)`) solo corre en `partida_dos_jugadores`, cuyas corridas acaban antes de la primera muerte (`acuerdos.py`: todas las del acuerdo < primera `Player_StartDeath`). |
| Juicio | **ERROR**: dato en 39/44 llamadas, sin divergencia; lo que no se compara es justo la composición del port. Matarla: que la prueba pase por el camino real (un `Mundo::paso` en el paso de la vuelta con el estado del nativo, o un `Mundo::volver(esc, i, pos)` público que use también `partida_jugadores`) en vez de rehacerlo. |

## ahu3 — Player_UpdateDead: al pedir la vida nueva el otro no pierde `PL_CAN_TAUNT` (`partida.rs:755-757`)

| | |
|---|---|
| Qué cambia | El rival conserva `burla` (`PL_CAN_TAUNT`) cuando el muerto vuelve. |
| C | `player.c:230-237`: `((PlayerCtl *) o->ctl)->flags &= ~PL_CAN_TAUNT` en la rama que pide la vida nueva. |
| ¿Corre? | Sí, y con efecto: de 17 peticiones de vida nueva en `vectores_t9`, **10 quitan el bit al otro** (`burla.py`). |
| ¿Datos? | Sí, en la memoria de `Player_UpdateDead`: `mata2_12_5` llamada 72 paso 1618: `mem obj[00050004].ctl.flags: 143130624 -> 8912896` (−0x8000000); también `cambio_12_2`@1661, `mata2_12_2`@1713, `mata2_12_5`@2916, `muere1_12_2`@1682, `recoger_12_2`@1428, `suelta_12_2`@1713, `vuelta_12_5a/b`@1620, `vuelta_12_5c`@1846. La medida de la tanda («0 pasos con PL_CAN_TAUNT en 50726») es de `partida_dos_jugadores`, que no llega a ninguna muerte. |
| Divergencia | Ninguna. |
| Prueba | `player_update_dead` no corre `partida_jugadores` ni mira el `ctl.flags` del otro. |
| Juicio | **ERROR**. Matarla: en `player_update_dead` (o en la prueba del camino real de ahn2), en el paso de la petición, comparar `jugadores[1-k].partida.burla` del port con el bit 0x8000000 del `ctl.flags` del otro tras la llamada. |

## ahw1 — Player_Respawn: la vuelta de la partida no reinicia los potenciadores (`partida.rs:753-754`)

| | |
|---|---|
| Qué cambia | En `SucesoJugador::Vuelve` no se llama a `reiniciar_potenciadores(i)`. |
| C | `Player_NewLife` → `Player_Restart` → `Player_Reset` (`player.c:1679`): los potenciadores que corren se acaban y los pausados vuelven a contar. |
| ¿Corre? | Sí, con efecto en 3 de las 39 `Player_Respawn`: `mata2_12_2` paso 1713, `mata2_12_5` paso 4616, `recoger_12_2` paso 1428. |
| ¿Datos? | Sí: `mata2_12_2` `Player_Respawn` llamada 1 paso 1713: `*obj.ctl.powerups[0].kind=14`, `time=-1200` → `despues …time=1200` (`mem jugador.ctl.powerups[0].time: -1200 -> 1200`). |
| Divergencia | Ninguna. |
| Prueba | `player_respawn` llama ella a `m.reiniciar_potenciadores(k)` (`t9_partida.rs:1993`) y compara el resultado; el pegamento mutado no corre. |
| Juicio | **ERROR**, por lo mismo que ahn2. Matarla igual: la prueba por el camino real de la vuelta. |

## akt1 — ObjDef_InitFromTSP: los hijos de los nodos interiores al revés (`crates/assets/src/tsp.rs:422`)

| | |
|---|---|
| Qué cambia | `children[k]` → `children[2-k]`: el orden de los hijos de cada nodo interior. |
| C | `tsp.c:327-410`: recorre los nodos y pasa los tres hijos de cada interior de desplazamiento a puntero (`child[0]`, `child[2]`, `child[1]`). |
| ¿Corre? | Sí: 4 llamadas por corrida en el paso 0 (144 en total según la tanda). |
| ¿Datos? | Sí, completos: la memoria de la llamada trae cada hijo reubicado, sin truncar (no hay «cambios más» en `ObjDef_InitFromTSP.txt`): `level2p_12_1` llamada 1: `mem ram:8017A218: 36 -> 2149032484`, `ram:8017A21C: 2924 -> …`, `ram:8017A220: 3320 -> …` (nodo en `tspNodes`=`ram:8017A200`, hijos en +0x18/+0x1C/+0x20 con su desplazamiento antiguo). |
| Divergencia | `docs/divergencias.md:63-66` («Se dibuja el nivel entero») dice que el port no recorta con el árbol, pero el árbol que lee sí es una parte de la función; comparar el orden no exige tolerar nada. |
| Prueba | `obj_def_init_from_tsp` (`t9_partida.rs:2545-2576`) compara vuelta, `numVerts`, `numNormals`. |
| Juicio | **ERROR**. Matarla: para cada `mem ram:A: off -> ptr` con `A-tspNodes` = desplazamiento de un nodo interior + 0x18+4k, comprobar que el hijo `k` del nodo del port es el nodo de desplazamiento `off` (o ninguno con `off<0`). |

## akt2 — ObjDef_InitFromTSP: una hoja con una cara menos (`tsp.rs:397`)

| | |
|---|---|
| Qué cambia | El final del rango de caras de cada hoja (`first..first+count-1`). |
| C | `tsp.c:400-410`: en una hoja solo reubica `child[0]` (el puntero a sus caras); `numFaces` no lo escribe, lo leen después las de dibujar. |
| ¿Corre? | Sí (las mismas llamadas). |
| ¿Datos? | Solo el principio de cada hoja (`mem ram:8017BA8C: 16288 -> 2149055348`); el número de caras no lo escribe la función, así que no sale en `mem`; ninguna función registrable recibe la hoja como argumento (`Compartment_CullTree` recibe la raíz), así que sacarlo exigiría cambiar el arnés (volcar la memoria de los nodos). |
| Divergencia | — |
| Nota | La mataría `crates/assets/tests/disco.rs:86-99` (la suma de caras de las hojas tiene que ser `t.faces.len()`), que no es del oráculo y la tanda no corrió. |
| Juicio | **OBSERVACIÓN**: lo que cambia no lo escribe el nativo en esta función y el arnés no lo ve. Basta con anotar que la mata la prueba de disco. |

## akw1 — PlayerAxisWith: el stick de andar como cabeceo al revés (`crates/sim/src/jugador.rs:1024`)

| | |
|---|---|
| Qué cambia | El signo del cabeceo leído del stick de andar (`CtlAxisValueWith(pad,0,2,1)`). |
| C | `player.c:3005-3013`. |
| ¿Corre? | Una vez con efecto (`ejes2.txt`): `level2p_12_1` paso 308, mando `0012 80 80 80 01` (LY a tope), `*v=-3916800`. Las otras 42 llamadas con stick no tocan el de andar. |
| ¿Datos? | Sí: `PlayerAxisWith.txt` de `level2p_12_1`, llamada del paso 308, `despues *v`. |
| Divergencia | Sí: el valor exacto exige la curva del mando (`docs/divergencias.md:221-226`, «Ejes analógicos lineales»); por eso `ejes_jugando` salta las llamadas con stick. Solo el signo se podría comparar tolerándola. |
| Juicio | **OBSERVACIÓN** (comparar exige tolerar la divergencia, y es una sola llamada). Si se quiere matar: en `ejes_jugando`, en las llamadas con el stick de andar y el cabeceo a 0, comparar el signo (y que sea distinto de 0) de `ejes[CABECEO]` con `*v`. |

## akw3 — PlayerAxisWithFlag: el stick de andar como cabeceo sin apuntar en vez de apuntando (`jugador.rs:1020`)

| | |
|---|---|
| Qué cambia | La condición `apuntando` → `!apuntando`: el port leería el stick de andar como cabeceo justo cuando **no** apunta, y no cuando apunta. |
| C | `player.c:3016-3024`: solo con `PL_AIMING`. |
| ¿Corre? | La rama tomada (stick + `PL_AIMING`) no sale nunca: 0 llamadas con `aim=1`. Pero **la decisión contraria sí**: 26 llamadas con el stick de andar a tope, sin apuntar, en las que el nativo deja `*v=0` (`ejes2.txt`: `apuntar_level2p_12_1` pasos 215, 216, 217…, mando `2094 80 80 80 01`). Con la mutación el port daría ahí un valor ≠ 0. |
| ¿Datos? | Sí: esas 26 llamadas de `PlayerAxisWithFlag.txt` (`*v` = 0 tras la llamada). |
| Divergencia | No hace falta tolerar ninguna: el valor esperado es 0 exacto (el port bueno tampoco lee el stick: no hay curva de por medio). `ejes_jugando` las salta solo porque `con_andar` (`t9_jugador.rs:504-508`) mete en el saco del stick también las que no lo leen. |
| Juicio | **ERROR** (leve). Matarla: en `ejes_jugando`, no saltar las llamadas con el stick de andar cuando el eje del cabeceo está a 0 y el nativo deja `*v=0`: comparar que el port deja también 0. |

## ajn6 — Player_Fire: el modo 8 (AUTOMATICA) no dispara a la mira (`crates/sim/src/proyectil.rs:1362-1365`)

| | |
|---|---|
| Qué cambia | `libre` sin `modo::AUTOMATICA`: en el modo 8 la bala sale de la boca hacia el eje del arma en vez de hacia la mira, y sin `sin_choque` (`noCollide`). |
| C | `player.c:2427-2442`: modos 0, 1, 7 y 8 → `alt=1` (el disparo va a la mira). |
| ¿Corre? | Mucho: **869** `Projectile_Create` con `shooter.ctl.ctlMode=8` y `alt=1` en `vectores_t9` (además 1460 en el 7, 130 en el 1, 39 en el 0). Ejemplo: `apuntar_level2p_12_1`. |
| ¿Datos? | Sí, en cada llamada: `arg alt:s32=1` y `*vuelve.ctl.noCollide>0` (todas las de modo 8), además de `*vuelve.pos` y `*vuelve.rot`. |
| Divergencia | La dirección exacta sí tocaría la de la recta por la mira (`docs/divergencias.md:298-306`, unas 4 unidades de guiñada); pero que el disparo vaya a la mira (`alt`, `noCollide≠0`) no exige tolerar nada. |
| Prueba | `player_fire` compara cargador, `autoFire`, `fireWait`, `recoilAdd`; `projectile_create` no ejecuta el port. |
| Juicio | **ERROR**. Matarla: crear el proyectil del port en el paso del disparo y comparar `sin_choque != 0` con `*vuelve.ctl.noCollide != 0` (o el `alt` de la llamada con el `libre` del port). |

## akh2 — Player_HolsterWeapon: no suena el arma al guardarla (`crates/sim/src/mundo.rs:372`)

| | |
|---|---|
| Qué cambia | No se empuja el sonido de guardar (`sonido_guardar`). |
| C | `player.c:3460-3482`: `Sound_Play(bank, holsterSnd, obj, 0x10000, 0, 0x8000, 0x3334, …)`. |
| ¿Corre? | **144 de las 145** llamadas de `vectores_t9`. |
| ¿Datos? | Sí, en la memoria de la llamada: `azar_12_1` llamada 1: `mem g.g_Voices[1].snd: 3 -> 20`, `.bank 2 -> 0`, `.volume -> 8388608`, `.pitch -> 32768`, `.pitchRand -> 13108`, posición. |
| Divergencia | Solo el azar del tono (`docs/divergencias.md:123-129`); número, banco, volumen, tono base y `pitchRand` son fijos. Hay precedente de comparar voces con `g_Voices` (`t9_recogibles.rs:524-590`, `t5_m03.rs:1352-1380`). |
| Prueba | `player_holster_weapon` (`t9_jugador.rs:986-1035`) prueba `Armas::guardar`; el sonido lo pone `mundo.rs`, que no corre. |
| Juicio | **ERROR**. Matarla: tras `guardar`, pasar por lo que hace `mundo.rs` con `guardada` (o comparar `d.sonido_guardar` y la bandera `guardada` con `g_Voices[].snd/bank` de la llamada). |

## ajm4 — Player_ThrowGrenade: granada bajo el suelo sube 16 y no 32 (`crates/sim/src/proyectil.rs:3551`)

| | |
|---|---|
| Qué cambia | Con la granada bajo el suelo al crearla, `pos.y = suelo − 0x10_0000` en vez de `− 0x20_0000`. |
| C | `player.c:2310-2315`. |
| ¿Corre? | 2 de las 15 granadas de `vectores_t9` (`granadas.py`): `azar_12_1` llamada 294 paso 2413 (`floorY` 9699328, y al crear 14745600 → final 7602176 = `floorY − 0x200000`) y `azar_12_2` llamada 139 paso 3199 (después la mueve el trazado contra la pared). |
| ¿Datos? | Sí: la posición final de la granada en la memoria de `Player_ThrowGrenade` (`mem obj[…].pos.y`), la inicial en la salida de `Projectile_Create` (desde `Grenade_Create`) del mismo paso, y `*obj.floorY`. |
| Divergencia | La subida es independiente de la boca y del trazado (en `azar_12_1`@2413 la y final es exactamente la del suelo − 0x20). |
| Prueba | `player_throw_grenade` solo cuenta que salga la granada; `colocar_granada` es privada. |
| Juicio | **ERROR**: corre 2 veces, el dato está. Matarla: hacer pública (para el oráculo, como otras) `colocar_granada` y llamarla con la posición inicial del nativo, `floorY` y la posición del jugador; comparar `pos.y` (y `pos`) con la memoria de la llamada. |

## ajm5 — Player_ThrowGrenade: no vuelve al punto de atrás si hay un objeto en el tramo (`proyectil.rs:3571-3573`)

| | |
|---|---|
| Qué cambia | Con un objeto entre el punto de atrás y la mano, la granada se queda en la mano. |
| C | `player.c:2355-2377` (`best != NULL` → `pos = prevPos`). |
| ¿Corre? | **No**: en ninguna de las 15 granadas queda `pos == prevPos` (`granadas.py`). |
| ¿Datos? | No hay caso; sacarlo exige una corrida nueva con alguien pegado al que lanza. |
| Juicio | **OBSERVACIÓN** (la rama no sale en el nativo). La razón de la tanda («corre pero no se compara») está mal: no corre. |

## ajc11 — Player_Update: la carga de la granada sube de 2 en 2 (`crates/sim/src/armas.rs:780`)

| | |
|---|---|
| Qué cambia | `throwCharge` sube 2 por paso con el disparo mantenido. |
| C | `player.c:1161-1177`. |
| ¿Corre? | Sí: **836** llamadas de `Player_ThrowGrenade` con `throwCharge` entre 1 y 30 en `vectores_t9` (`azar_*`, `tipo_*`); las corridas de `partida_dos_jugadores` no cargan nunca (todas a 0). |
| ¿Datos? | Sí: el argumento `throwCharge` de cada paso: `azar_12_1` llamadas 222/224/226/228, pasos 2364-2367: 1, 2, 3, 4; y la traza (`jugador.ctl.throwCharge=0,1,2…` en `azar_12_1`). |
| Divergencia | Ninguna. |
| Prueba | `player_throw_grenade` y `player_use_weapon` ponen `carga` desde la llamada y no miran la siguiente. `Armas::antes` es pública (`armas.rs:696`). |
| Juicio | **ERROR**, y fácil. Matarla: en llamadas seguidas del mismo jugador (pasos n y n+1, sin `throwTimer` ni `fireWait`), correr `Armas::antes` con el disparo mantenido desde el estado de la n y comparar `carga` con el `throwCharge` de la n+1. |

---

## Tabla resumen

| Mut. | Función | ¿Corre en el nativo? | ¿Dato del nativo? | Divergencia | Juicio |
|---|---|---|---|---|---|
| age1 | LoadExtraObjDefs | sí (3/corrida) | indirecto: duración de las anims del arma → `ctl.slot` en `jugadores.txt` (`centro_12_2`); punteros en `mem` | no | ERROR (probablemente la mata `t9_level2p`, que la tanda no corrió) |
| agj1 | Projectile_Create | 4 cohetes | `*vuelve.pos` | no declarada (boca del port sin comparar) | ERROR (débil) |
| agj2 | Projectile_Create | siempre | `*vuelve.flags2` PLAYER1/2 | no | ERROR |
| ahb7 | PlayerBody_UpdateDead | 6+ caídas | `g_Voices[].snd` 25/26 en la traza; semilla con `--vectores-pasos` | no (la declarada es el tono) | ERROR |
| ahn2 | Player_NewLife | 44 con respawn | `despues *obj.pos` | no | ERROR |
| ahu3 | Player_UpdateDead | 10 de 17 peticiones | `mem obj[…].ctl.flags` del otro | no | ERROR |
| ahw1 | Player_Respawn | 3 con efecto | `despues *obj.ctl.powerups` | no | ERROR |
| akt1 | ObjDef_InitFromTSP | sí | hijos reubicados en `mem ram:` | no | ERROR |
| akt2 | ObjDef_InitFromTSP | sí | no (numFaces no se escribe; arnés) | — | OBSERVACIÓN |
| akw1 | PlayerAxisWith | 1 llamada | `*v` del paso 308 | sí (curva del stick) | OBSERVACIÓN |
| akw3 | PlayerAxisWithFlag | la decisión, 26 llamadas | `*v=0` | no | ERROR (leve) |
| ajn6 | Player_Fire | 869 disparos | `alt`, `noCollide` | no para `alt` | ERROR |
| akh2 | Player_HolsterWeapon | 144 de 145 | `mem g_Voices[]` | no (solo el tono) | ERROR |
| ajm4 | Player_ThrowGrenade | 2 granadas | `mem obj[…].pos.y` | no | ERROR |
| ajm5 | Player_ThrowGrenade | 0 | — | — | OBSERVACIÓN (no corre) |
| ajc11 | Player_Update | 836 llamadas | arg `throwCharge` | no | ERROR |

## ERROR (13)

age1, agj1, agj2, ahb7, ahn2, ahu3, ahw1, akt1, akw3, ajn6, akh2, ajm4, ajc11.

Con matices: age1 hay que correrla primero con `t9_level2p` (si muere ahí, la fila está bien y solo sobra la nota);
agj1 es débil (4 llamadas, y depende de que la boca del port coincida); akw3 es leve. Observaciones: akt2 (el nativo no
escribe lo que cambia; la mata `crates/assets/tests/disco.rs`), akw1 (exige tolerar la curva del stick), ajm5 (la rama
no corre en el nativo; la razón de la tanda está mal).
