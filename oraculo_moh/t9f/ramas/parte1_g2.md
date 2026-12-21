# Barrido de ramas, parte 1, grupo G2

Recuentos con `vec.py` sobre `vectores_t9` (las dos carpetas de `t9f/ven`, `toma_12_2_633` y `pausa_12_5_2075`, ya
están copiadas allí y se cuentan una vez). Guiones: `g2_mainloop.py`, `g2_restart.py`, `g2_pickup.py`, `g2_postura.py`,
`g2_muerte.py`, `g2_updatedead.py`, `g2_traza.py` (transiciones del cuerpo en las trazas), `g2_aire.py`,
`g2_inl.py`, `g2_resultados.py`. Mutaciones: `mut1_g2.py` (49, todas con OLD único, `chk_mut.py`).
"Comparadas" = llamadas que la prueba no salta.

## ResetLevelStats (main_loop.c:243) — POBRE-RAMA (efecto nunca no trivial)
- Ramas: ninguna (el bucle de 13 armas siempre entra). Efecto: ~30 globales `g_Level*` y `g_Weapons[i].kills` a 0.
- Prueba `t9_partida::reset_level_stats`: cada `mem` de la llamada debe acabar en 0, y el mundo del arranque tras un
  paso con comandos vacíos tiene `estadisticas` por defecto.
- Datos: 14 llamadas (solo la primera de cada corrida: no tiene argumentos y las demás se repiten); **0 de 14 con algún
  `mem`** (todo ya estaba a 0): el bucle de la prueba no compara nada. LEVEL2P no suma nunca esas estadísticas
  (comentario de `mundo.rs:471`), así que en el nativo el efecto siempre es trivial; ni `--vectores-pasos` en una vuelta
  a la vida (cobertura: `pot_12_5_205` 6 llamadas) daría otra cosa.
- El riesgo está en el port (`mundo.rs:474`, cero en cada paso con dos jugadores, porque el port sí suma disparos):
  la prueba corre un paso sin disparos. Mutación: `ahe1` (sobrevivirá).

## Player_Restart (main_loop.c:282) — EFECTO-NO-COMPARADO
- Ramas no triviales: `WEAPON_NO_CLIP` (munición y máximo 0); `CHEAT_AMMO` (munición = máximo); primera ranura con
  munición (`first`); `alt == -1` (la primera de último recurso con 0); `first == -1` (ranura 0 con 0 y slot 0);
  salud = maxHealth.
- Prueba `t9_level2p::player_restart`: solo el culatazo (`parts[0].damage/baseDamage`), la altura al volver y la
  semilla. **No compara `ammo`, `ammoMax`, `clip`, `slot` ni `health`**, que están en los vectores (`despues
  *ctl.ammo[i]`).
- Datos (138 llamadas, 44 con paso > 0): slot siempre 0, `ammo[0]` siempre ≠ −1 ⇒ `first == -1` en 0; ninguna con
  `ammo == ammoMax` en todas ⇒ `CHEAT_AMMO` en 0; 4 llamadas con `ammo[3] = -1` (azar/mata2, paso 0); `alt == -1` no se
  puede decidir sin las definiciones (con `ammo[0]` ≠ −1 lo normal es que haya último recurso).
- Delegados: `Player_Reset` (su prueba), `Player_SelectWeapon` (culatazo y altura: sí), `Player_AddKills(obj, 0)` (no).
- Mutaciones: `ahr1` (clip), `ahr2` (alt), `ahr3` (first), `ahr4` (CHEAT_AMMO), `ahr5` (NO_CLIP).

## Player_NewLife (main_loop.c:349) — OK (con nota)
- Ramas: `respawn` (Player_PickSpawnPoint) 44 de 138; sin él (PlaceAtStart + guion) 94 de 138.
- Prueba `t9_partida::player_new_life`: posición, guiñada, cabeceo, salud y salud máxima. Con `respawn` corre
  `reaparecer` y `elegir_salida` a mano; sin él compara el mundo del arranque.
- Delegados: `ctl->restarts++` no existe en el port (no comparado). La elección de rama del port
  (`partida_jugadores`, `SucesoJugador::Vuelve` → `if activa { elegir_salida }`) no la recorre la prueba (llama a
  `elegir_salida` directamente).
- Mutaciones: `ahn1` (salud), `ahn2` (el despacho de la vuelta; puede sobrevivir en `player_new_life`).

## Decals_Reset (main_loop.c:368) — POBRE-RAMA (efecto nunca no trivial)
- Ramas: ninguna. Efecto: `g_DecalIdx = -1` y 100 `flags = 0`.
- Prueba `t9_partida::decals_reset`: el mundo del arranque sin marcas y los `mem` a −1/0.
- Datos: 14 llamadas, **0 con `g_DecalIdx` ≠ −1 o alguna marca con flags ≠ 0 antes** (una llamada por corrida, al
  cargar: cobertura 1 por corrida). No hay en el nativo un `Decals_Reset` con marcas.
- Mutación: ninguna útil (el port no tiene una función equivalente en `sim`: las marcas nacen vacías con el mundo).

## Player_Respawn (main_loop.c:478) — OK (con nota)
- Ramas: ninguna. `Player_NewLife(obj, 1)`, `Camera_Init`, quita `LVL_RESPAWN*` y devuelve los flags (siempre 0).
- Prueba `t9_partida::player_respawn`: salida (posición, giro), salud y potenciadores después.
- Datos: 39 llamadas, todas quitan `g_LevelFlags` (39/39), vuelta 0 en 39/39; potenciadores no vacíos antes en
  2 de 39 (`mata2_12_2@1713`, `mata2_12_5@4616`).
- Delegados: `g_LevelFlags` no se modela en el port (la vuelta es `muerte` = 0); `Camera_Init` es de la app. La
  prueba llama a `reiniciar_potenciadores` y `elegir_salida` a mano: el despacho de la partida no se prueba aquí.
- Mutación: `ahw1` (la vuelta sin `reiniciar_potenciadores`).

## Match_ReadLimits (main_loop.c:542) — POBRE-RAMA (un solo índice de tabla)
- Ramas en C: ninguna; dos lecturas de tabla con `g_MultLimit`. En el port (`configurar_partida`), `Some(k<8)` o
  `_ => (-1, -1)`.
- Prueba `t9_level2p::match_read_limits`: los dos límites; fuerza `o.limite = Some(..)`, así que la rama `_` del port
  no se compara.
- Datos: 34 llamadas, **las 34 con (−1, 3600)**: todas las grabaciones usan la misma opción. Ninguna corrida tiene
  otra opción de límite.
- Mutaciones: `ahq1` (otro índice de la tabla de tiempo), `ahq2` (rama sin opción).

## Match_ShowResults (main_loop.c:1067) — EFECTO-NO-COMPARADO + POBRE-RAMA
- Ramas: `g_MatchOver != 0` (vuelve, trivial) 0 de 27; rama larga 27 de 27. `AnnounceLeader`: empate (sin voces) 24,
  gana P2 3 (`mata2_12_2`, `mata2_12_5`, `recoger_12_2`), **gana P1 0 de 27**. Desde `Player_AddKills` (límite de
  bajas) 0 de 27 (el límite es siempre −1); todas desde `MainLoop` en el paso 3600.
- Prueba `t9_partida::match_show_results`: las bajas se **sacan** de los textos del nativo (no se comparan con
  `ctl->kills`), `g_MatchOver`, el marcador fuera y **cuántas** voces avanza la cola (3 o 0): no qué voz (quién
  gana).
- Mutaciones: `aho1` (gana P1: sobrevivirá, 0 llamadas), `aho2` (gana P2, voces cambiadas: sobrevivirá, solo se cuenta).

## Pickup_FindKind (pickup.c:5) — OK
- Ramas: encontrada (escribe índice y modelo) 1145 de 1145; no encontrada (no toca nada, trivial) 0.
- Prueba `t9_level2p::pickup_find_kind`: índice y modelo frente a `clase_recogible`.
- Mutación: `ahf1`.

## Pickup_Create (pickup.c:26) — POBRE-RAMA (offscreen; el resto OK)
- Ramas (1152 comparadas): se crea 682 / NULL 470 (vida 0 de la clase); `modelHash == -1` 1109 / ≠ −1 43; sin suelo
  (`Powerup_UpdateFalling`) 633 / con suelo 49 (los que se sueltan, paso > 0); `ENTITYDEF_RESPAWNS` 1103 / respawn −1 49
  (de ellas 22 con `ctl.timer` comparado); **`edef->offscreen` 0 de 1152** (ninguna entidad de los mapas 12 lo tiene; el
  port no lo modela).
- Prueba `t9_recogibles::pickup_create`: si se crea, x/z, cae y altura, y timer/respawn (en las 372 que traen el
  `ctl`). No compara el modelo (`ctl->model`, con `modelHash` ≠ −1) ni `boundRadius`/`boundLocal`.
- Mutaciones: `ahp1` (con suelo), `ahp2` (respawn −1), `ahp3` (vida 0 → NULL). Offscreen: sin mutación (no modelado).

## Pickup_CreateForEntity (pickup.c:106) — OK
- Ramas: del juego de armas (`var5 == 100 || n+1 == var5`) 277 de 1567; NULL 1290.
- Prueba `t9_recogibles::pickup_create_for_entity` (port `game::escenario::del_juego_de_armas` +
  `poner_recogible_partida`).
- Mutaciones: `ahg1`, `ahg2` (en `crates/game/src/escenario.rs`).

## inl_DistV (player.c:40) — OK
- Ramas (9076): `x < y` 1023; `max(x,y) < z` 4411; componentes negativas 7676.
- Prueba `t9_jugador::inl_dist_v` frente a `proyectil::distancia_aprox` (ordena en vez de intercambiar).
- Mutaciones: `ahv1`, `ahv2`.

## inl_ApproxLen2 (player.c:65) — OK
- Ramas (8810): x<0 4546; z<0 4389; `|x|<|z|` (m = x) 3976; m = z 4834.
- Mutaciones: `aha1`, `aha2`.

## inl_MinOf (player.c:78) — POBRE-RAMA (y la prueba no corre el port)
- Ramas: `a > b` (recorta al tope 0x320000) **0 de 4144**.
- Prueba `t9_jugador::inl_min_of`: compara `a.min(SEPARA_MAX)` (el `min` de Rust en la prueba) y que `b` sea la
  constante; no llama a `objetos::separar`, donde está el tope del port.
- Sin datos nativos con el empuje por encima de 50 (cobertura no distingue la rama).
- Mutación: `ahm1` (quita el tope en `separar`; sobrevivirá en `inl_min_of`).

## inl_ToSV (player.c:86) — OK
- Ramas: ninguna. Negativos 1509 de 1594, fracción ≠ 0 en todas; |v>>16| ≥ 0x8000 en 0 (el recorte a s16 lo hace la
  prueba con `as i16`, no el port); `pad` ≠ 0 antes en 0 (la comprobación de que no se toca es trivial).
- Mutación: `aht1`.

## Player_SetStanding (player.c:95) — EFECTO-NO-COMPARADO
- Ramas: `port < 0` (vuelve tras la altura) / `port >= 0` (ejes y factores, ojo). Quita `PL_CROUCHED` y
  `PL_PITCH_LOCK` (0x10).
- Prueba `t9_level2p::player_set_standing`: salta las 94 llamadas con `standHeight == 0`, que son **todas** las de
  `port = -1` (de `Player_Reset`): **`port < 0` comparadas 0 de 676**. En las 582 comparadas construye el jugador a mano
  (`agacharse` + `levantarse`) y compara la altura, `boundLocal.vy` y `eyeHeightGoal` del nativo **con la constante
  `sim::jugador::OJO`**, no con lo que deja `levantarse` (`ojo_meta`). No compara `PL_CROUCHED` (256 de 582 lo tienen
  antes), `PL_PITCH_LOCK` (0 de 582), los ejes (`CtlAxisSetScale`) ni `bodySpeedFactors` (cambian en 360).
- Mutaciones: `ahs1` (ojo), `ahs2` (ejes), `ahs3` (PL_CROUCHED). Las tres deberían sobrevivir.

## Player_SetCrouching (player.c:139) — POBRE-RAMA + EFECTO-NO-COMPARADO
- Ramas: `Handle_IsStale(hParent)` (sin padre: altura 150 y centro 0) **287 de 287**; montado (`hParent` ≠ 0) **0 de
  287**, y en ninguna traza un jugador tiene `hParent` ≠ 0 (`g2_traza.py`); `port < 0` 0 de 287.
- Prueba `t9_level2p::player_set_crouching`: altura, `boundLocal.vy` y `esc.ojo_agachado` frente a `eyeHeightGoal`
  **de antes** (lo que puso `Player_Update`), no lo que deja la función. No compara ejes ni factores.
- Mutaciones: `ahc1` (rama montado; sobrevivirá), `ahc2` (ejes; sobrevivirá), `ahc3` (centro sin padre).

## Player_UpdateDead (player.c:184) — EFECTO-NO-COMPARADO (+ POBRE-RAMA en side < 0)
- Ramas: `CAM_ANIM` (nunca en LEVEL2P, no modelada). Pide la vida nueva 17 de 1192 llamadas: por tiempo 1
  (`vuelta_12_5c@1846`), antes con botón y `BODY_ENDED` 16; P1 12, P2 5; en espera con el cuerpo acabado 239.
  `side < 0` (gira 180) **0 de 1192**. Marcador cada 32 tics: presentación.
- Prueba `t9_partida::player_update_dead`: simula cada muerte paso a paso y compara el paso de la vuelta y el cuerpo
  con la traza. Bien cubierta la decisión de volver.
- Delegados: al volver, el otro pierde `PL_CAN_TAUNT` (17 veces): el port lo hace en `partida_jugadores`, que la
  prueba no corre: **no comparado**. `PadSetVibration`/fundidos: app.
- Mutaciones: `ahu1` (botón sin BODY_ENDED), `ahu2` (espera), `ahu3` (PL_CAN_TAUNT; sobrevivirá).

## Player_StartDeath (player.c:265) — EFECTO-NO-COMPARADO
- Ramas: sin `ST_DIED` (vuelve 0, trivial) 0 de 49; muere 49 de 49 (golpe fuerte 37, de pie 12; con
  `PL_AIMING/SCOPE` que se quitan 1, `pot_12_2_202@1587`; `PL_MOUNTED` 0); suelta algo 49; marcador 38; grito (semilla) 49.
- Prueba `t9_partida::player_start_death`: vuelta, `respawnTime`, cuerpo, semilla, marcador, dueño y si suelta algo.
- Delegados: `Powerups_Pause(other)` **no se compara aquí** (la prueba `powerups_pause` prueba
  `DelJugador::pausar` suelta) y el rival tenía potenciadores corriendo en **1 de 49** (`pausa_12_5_2075@2075`, la
  carpeta nueva); `Player_ShowScore(other)`: presentación.
- Mutaciones: `ahd1` (pausa del rival; sobrevivirá), `ahd2` (soltar), `ahd3` (grito).

## PlayerBody_StartDeath (player.c:521) — POBRE-RAMA (POWER_AIR)
- Sin vectores propios en las pruebas (hay 2 llamadas en `toma_12_2_633` y `pausa_12_5_2075` que ninguna prueba lee);
  se prueba con `Player_StartDeath` (49) y paso a paso en `player_update_dead`.
- Ramas (trazas, `g2_traza.py`): golpe fuerte → derribado (`out.vy > 0`) 1 natural (`pot_12_1@3731`, 0x23) más el borde
  forzado a 1 y 0 en cada golpe fuerte de la prueba; lanzado atrás 0x25 ~40, delante 0x26 ~9; de pie DIE_1 4, DIE_2 9,
  DIE_3 5. **Lanzado con `POWER_AIR` 0 de 49** (`g2_aire.py`: ninguna traza muere lanzada con el bit 0x100).
- Mutaciones: `ahk1` (borde vy), `ahk2` (impulso), `ahk3` (aire; sobrevivirá), `ahk4` (DIE_3), `ahk5` (delante/atrás).

## PlayerBody_UpdateDead (player.c:604) — POBRE-RAMA (fin de pared)
- Sin vectores propios en las pruebas (15 llamadas en las carpetas nuevas, sin leer); `player_update_dead` compara
  `bodyAnim`, `BODY_ENDED`, `PL_FALL_SOUND` y la posición con la traza paso a paso.
- Transiciones en las trazas: en el suelo 0x25→0x23 22, 0x26→0x24 2, 0x27→0x24 7, 0x28→0x23 2; pared en el aire
  0x25→0x27 18, 0x26→0x28 7; caída de pie (PL_FALL_SOUND) DIE_1 4, DIE_2 7, DIE_3 5. **`BODY_ENDED` con pose 0x27/0x28
  → `*_WALL_END` 0**: en las 4 llamadas con 0x27/0x28 acabada, la pose (`sel->anim`) es 32/33, nunca 0x27/0x28;
  tampoco hay ningún 0x29/0x2A en ninguna traza. Raíz con vuelta al fotograma 0: no medido.
- Delegado: el sonido (`inl_Rand(2)`): la semilla no se compara en `player_update_dead`.
- Mutaciones: `ahb1`, `ahb2` (suelo), `ahb3` (DIE_1), `ahb4` (pared), `ahb5` (fin de pared; sobrevivirá), `ahb6` (raíz),
  `ahb7` (rand del sonido; probablemente sobrevive).
