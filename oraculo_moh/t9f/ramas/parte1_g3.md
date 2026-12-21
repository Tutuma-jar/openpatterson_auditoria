# Barrido de ramas, parte 1, grupo G3 (player.c: PlayerApplyOptions … Player_SelectWeapon)

Cuentas con `vec.py` (todas las carpetas de `vectores_t9`; `toma_12_2_633` y `pausa_12_5_2075` ya están copiadas
ahí y `vec.folders()` no las cuenta dos veces: lo que solo sale en ellas se dice). «Comparadas» = llamadas que la
prueba no salta. Scripts: `g3_*.py`. Mutaciones: `mut1_g3.py` (66, `chk_mut.py`: 0 mal). «sobrevive esperado» en la
descripción de la mutación = rama sin llamadas comparadas o efecto que la prueba no mira.

---

## PlayerApplyOptions (player.c:818) — POBRE-RAMA

Prueba `t9_jugador::player_apply_options`: no da entradas al port; compara lo que deja el nativo con constantes del
port (`RANGO_MIRA_2P`, `ZOOM_AIM`, esquema 5/1, espera 30, `eyeHeightGoal`). 16 llamadas (4 carpetas), todas en los
pasos 0 y 1; la cobertura da 4 llamadas por corrida en las 52 corridas: no corre nunca más.

| rama | tipo | comparadas |
|---|---|---|
| `DROP_COMBO` mantenido → `Player_DropPowerup` | no trivial | 0 de 16 |
| `optionsWait != 0` → para y descuenta, vuelve | no trivial | 0 de 16 |
| `pad != 0` (opciones del jugador 2) | no trivial | 8 (mismas opciones que el 1) |
| `zoomAim` → crossRange 0xD0/0x2B y `PL_ZOOM_AIM` | no trivial | 0 (todas sin ZOOM AIM) |
| sin zoomAim | no trivial | 16 |
| `slowAim` / `!slowAim` | no trivial | 16 / 0 |
| `padType == 0` (esquema 5) / analógico (esquema de opciones) | no trivial | 8 / 8 |
| `crouch` → `Player_SetCrouching` | no trivial | 0 de 16 |

Delegados: `Player_DropPowerup` no se alcanza; `Player_SetStanding` sí (se mira `eyeHeightGoal`).
El port no modela `optionsWait`, `DROP_COMBO` ni el cambio de esquema después del arranque (mundo.rs:289).
Sin datos nativos para las ramas que faltan (la función solo corre en los pasos 0 y 1 de todas las corridas).
Mutaciones: aja1, aja2.

## Player_NextSlot (player.c:903) — POBRE-RAMA

Prueba `t9_level2p::player_next_slot`: `Armas::siguiente` con munición y ranura de la llamada; compara la vuelta.
307 llamadas.

| rama | comparadas |
|---|---|
| vuelve `slot+1` | 257 |
| da la vuelta (`i >= g_SlotCount` → 0) | 50 |
| salta una ranura sin arma (`ammo[i] == -1`) | **0** |
| ninguna → −1 | **0** |

En las trazas solo hay `ammo[3]=-1` en el paso 1 de `mata2_12_6` (antes de repartir las armas); los juegos de armas
de LEVEL2P llenan las 4 ranuras: no hay dato nativo para las dos ramas. Mutaciones: ajb1 (sobrevive esperado),
ajb2, ajb3 (sobrevive esperado).

## Player_Update (player.c:1029) — POBRE-RAMA (y EFECTO-NO-COMPARADO)

Sin vectores. Lo compara `t9_level2p::partida_dos_jugadores`: el juego completo frente a `jugadores.txt` (pos, yaw,
health, maxHealth, height, kills, slot, ojo; y `girando` del primero en los modos 0/1) hasta `acuerdo.txt`.
`g3_update.py` (jugadores.txt, 73316 pasos-jugador comparados en 33 carpetas) y `g3_traza.py`/`g3_granada.py`
(trazas, mismos pasos) cuentan lo que pasa en los pasos comparados:

| rama (game logic) | pasos-jugador comparados | ¿lo ve la comparación? |
|---|---|---|
| caída mortal `pos.y > 5000` → `Obj_Hurt` 10000 | **0** | sí (health) |
| `ST_DIED` → `Player_StartDeath` | 6 muertes (solo `pausa_12_5_2075`, 1236/2074/3527) | sí |
| apuntar (`PL_AIMING`) | 2957 | sí (modo → giro/pos) |
| francotirador: `PL_SCOPE`, `zoomGoal` 0x98F | 98 (`modos_12_2`) | no (`zoom` no se compara) |
| cambio de arma (`PVAR_NEXT_WEAPON`, holster) | 83 cambios de ranura | sí (slot) |
| granada sin ninguna → siguiente ranura | **0** (`throwCharge` nunca ≠ 0 en los pasos comparados con traza; dig_* sin traza) | sí (slot) |
| acción con `POWER_BLINK` → `Player_PickSpawnPoint` | **0** (BLINK puesto 1930 pasos en pausa, pero ningún transporte) | sí (pos) |
| burla (`PL_CAN_TAUNT`) | 334 con la bandera | no (animación) |
| salto | 138 | sí (pos.y) |
| salto con `POWER_AIR` (vel >> 2) | **0** | sí (pos.y) |
| agacharse / levantarse | 33 / 29 | sí (ojo, height) |
| ojo hacia `eyeHeightGoal` (pasos de 0x14, vaivén) | 580 | sí (ojo) |
| empujón `knockFrames` | 589 (solo `pausa_12_5_2075`, desde el 584) | sí (pos) |
| empujón cortado agachado | **0** | sí |
| retroceso (`recoil`) | **0** (siempre 0 en los pasos comparados) | indirecto |
| recarga automática (clip 0, ammo ≠ 0) | sí ocurre | **no** (ammo no se compara) |
| `hurtAccum >>= 1` al final | 792 pasos con hurtAccum ≠ 0 (pausa) | no aquí; sí en `player_on_damage_herida` |
| `Powerups_Update(obj, 0)` al final | 9 cambios de `numPowerups` (pausa) | **no**: `jugadores.txt` trae `ctl.numPowerups` y `ctl.powerFlags`, la prueba no los compara |

Dónde hay datos nativos de lo que falta: caída mortal — ninguna traza la tiene en un paso comparado; `POWER_AIR` y
`POWER_BLINK` con acción — `pausa_12_5_2075` lleva BLINK desde el 1237 sin pulsar acción; granadas lanzadas —
`dig_12_1` (granada en el 2413, antes del acuerdo 2508; sin traza). Mutaciones ajc1–ajc15.

## Player_UseWeapon (player.c:1350) — POBRE-RAMA

Prueba `t9_jugador::player_use_weapon`: `Armas::usar` con el estado de la llamada; compara clip, autoFire,
fireWait, recoilAdd, throwTimer, throwDelay, `PVAR_FIRE`, `PVAR_EMPTY`, `animIdx`, `PL_FIRED`. Salta `ST_DIED`.
10691 llamadas (300 distintas por carpeta, todas al principio de la partida).

| rama | comparadas |
|---|---|
| `ST_DIED` (no se compara salvo PVAR_FIRE) | 0 |
| granada → `Player_ThrowGrenade` | **0** (armas vistas: 8, 6, 12, 4, 2, 5, 11, 1) |
| saludo con `PVAR_FIRE` | **0** (el arma 7 no sale en ningún dato nativo) |
| otra con cargador → `Player_Fire` | 10691, 172 con `PVAR_FIRE` (161 pistola 8, 11 Thompson) |

Delegado `Player_Fire`: su efecto sí se compara (comparar_armas). Delegado `Player_ThrowGrenade`: 0 llamadas.
Datos nativos: `Player_ThrowGrenade` corre en `centro_12_2` desde el paso 186, `mira0_12_2` (186), `pot_12_5` (498),
`azar_12_5` (507): sacar `Player_UseWeapon` con `--vectores-pasos` ahí. Muerto: `Player_StartDeath` en
`toma_12_2_633`/`expira_12_2_*` (633), `pot_12_5_205` (671). Mutaciones: ajd1, ajd2 (sobreviven esperado), ajd3, ajd4.

## Player_GetCtlMode (player.c:1596) — POBRE-RAMA (solo etiquetas de case)

Prueba `t9_level2p::player_get_ctl_mode`: `Jugador::modo` con ranura y apuntar de la llamada. Todas las vueltas
(0, 1, 2, 5, 6, 7, 8, 9) salen; por arma × apuntar:
pistola 0 apuntando **0**; saludo 7 **0** (los dos); silenciada 9 **0** (los dos); el resto con llamadas
(p. ej. francotirador apuntando 51, granada alemana apuntando 44, Garand apuntando 6). Las armas 7 y 9 no están en
ningún juego de armas de los datos (ni en las trazas). Mutaciones: aje1, aje2 (sobreviven esperado), aje3, aje4.

## Player_AimCamera (player.c:1643) — POBRE-RAMA

Prueba `t9_partida::player_aim_camera`: comprueba que la llamada trae `d` 200 y `lookHeight` ojo+2 (calculado en la
prueba) y compara `lookGoal.y` con `proyectil::altura_mira_camara(pitch)`. 4247 llamadas (16 carpetas).

| rama | comparadas |
|---|---|
| `lookGoal.x < 0` / `lookGoal.z < 0` (abs) | 0 / 0 (siempre (0, 200); la prueba lo calcula ella, el port usa 200 fijo) |
| cabeceo ≠ 0 (el término `d·rsin/rcos`) | **0 de 4247**: `ctl.pitch` vale 0 en todas |

El cabeceo cambia en las trazas: `apuntar_level2p_12_1` paso 210, `centro_12_1` 31, `level2p_12_1` 228,
`azar_12_1` 262, `pot_12_2_202` 423… pero esas carpetas no tienen vectores de `Player_AimCamera`. Mutación: ajf1
(sobrevive esperado en player_aim_camera).

## inl_ResetPlayer (player.c:1669) — POBRE-RAMA

Sin ramas. Prueba `t9_partida::inl_reset_player`: `reaparecer` con el `pitch` de la llamada; compara pitch, rot.x
(contra 0) y lookGoal.y. 37 llamadas: `pitch ≠ 0` antes **0**, `aimPitch ≠ 0` 0, `rot.x ≠ 0` 9, `pitchOff ≠ 0` 9.
El efecto de verdad (poner el cabeceo a 0) no se ejercita aquí; sí en `player_reset` (15 llamadas de `Player_Reset`
con pitch ≠ 0: `azar_12_1`@2524, `azar_12_2`@3303, `azar_12_5`@2633: ahí hay `inl_ResetPlayer` con pitch ≠ 0 que se
puede sacar con `--vectores-pasos`). Mutación: ajh1 (la mata player_reset, no inl_reset_player).

## Player_Reset (player.c:1679) — EFECTO-NO-COMPARADO

Prueba `t9_partida::player_reset`: `reaparecer` + `reiniciar_potenciadores`; compara lastHitBy, boundRadius, slot,
pitch, scoreShown y la lista de potenciadores **propia**. 233 llamadas.

| rama | comparadas |
|---|---|
| pad 1 (flags2 del jugador 2) | 118 (flags2 no se compara) |
| full ≠ 0 (SetStanding con ejes) | 139 |
| potenciador que corre → `Powerup_Expire` | 1 (`expira_12_2_1292`@1291, clase 7) |
| propio pausado → `Powerups_Resume` | 3 |
| `Powerups_Resume(rival)` | 12 llamadas cambian `obj[…].ctl.powerups[i].time` del rival en `mem` — **no se compara** |
| scoreShown → HideScore | 34 |
| slot ≠ 0 / pitch ≠ 0 / lastHitBy ≠ −1 | 17 / 15 / 139 |
| flags con bits que se borran | 45 (flags no se compara) |

Delegados: `Powerups_Update(obj,1)` → `Powerup_Expire`: solo la lista propia (el `powerFlags` lo deriva el port de la
lista); `Powerups_Resume(rival)`: no comparado. Mutaciones: ajg1 (sobrevive esperado), ajg2, ajg3, ajg4.

## inl_SetupPlayer (player.c:1861) — OK

Sin ramas. 28 llamadas; compara eyeHeightGoal (port `ojo_meta`) y crossRange (`RANGO_MIRA_2P`). `lives` no se
compara (el port no lleva vidas en la partida). Delegado `PlayerApplyOptions`: ver arriba. Mutaciones: ajj1 (y aja1).

## Player_Init (player.c:1871) — EFECTO-NO-COMPARADO

Prueba `t9_level2p::player_init`: solo health y maxHealth. 106 llamadas.

| rama | comparadas |
|---|---|
| jugador 2 (pad 1) | 53 |
| `ctlMode < AIM_SNIPER` (pitchOff/yawOff con aim) | 106 (ctlMode antes siempre 0) / la otra 0 |
| `ctlMode == AIM_ROCKET` (crossX 0x10E) | 0 (inalcanzable al empezar: ctlMode 7 en todas) |

No se comparan: crossX/crossY (0x100/0x47), lives, pad, ctlMode, pitchOff/yawOff, zoom. Delegados `Player_Reset` e
`inl_SetupPlayer` tienen su prueba. Mutaciones: aji1, aji2 (sobrevive esperado en player_init).

## Player_OnTouch (player.c:1948) — POBRE-RAMA (y EFECTO-NO-COMPARADO)

Prueba `t9_jugador::player_on_touch`: solo con el otro jugador (tipo 1); la condición de `g_pPlayerObj2` y
`OBJ_DEAD` la calcula la prueba, el port solo pone `objetos::separar`. 6001 llamadas, 4528 con el otro jugador.

| rama | comparadas |
|---|---|
| obj es el jugador 2 → nada | 2273 |
| alguno `OBJ_DEAD` → nada | 13 (solo `pausa_12_5_2075`, 2075–) — pero la prueba no llama al port en esa rama |
| d > 300 → 0 | 822 |
| separa | 1433 (dx>0 1135, dx≤0 298, dz>0 816, dz≤0 617) |
| empujón recortado a 50 (`inl_MinOf`) | **0** (máximo 0x2638FD ≈ 38) |
| soldado/perro opaco | 0 (no hay en LEVEL2P) |
| `Obj_Collide` (recogibles 101, 5107, 49) | 1473 sin comparar; **0** con vuelta 1 |

El tope de 50 solo sale con los jugadores a menos de ~200 de frente; no se sabe si hay llamadas así más allá de las 300
distintas por carpeta (`pot_12_3_203` tiene 2460 llamadas, `pot_12_7_307` 1283). La rama `OBJ_DEAD` del port
(`mundo.rs` choques, `j.muerte <= 1`) no la ejercita la prueba. Mutaciones: ajk1 (sobrevive esperado), ajk2, ajk3,
ajk4 (sobrevive esperado en player_on_touch).

## Player_OnDamage (player.c:2029) — EFECTO-NO-COMPARADO

Pruebas `player_on_damage`, `player_on_damage_explosion`, `player_on_damage_herida`. 2324 llamadas.

| rama | comparadas |
|---|---|
| arma fija / soldado-perro | 0 (inalcanzables en LEVEL2P) |
| su propio proyectil → vuelve 0 | 1809 (la prueba no llama al port: solo mira que el nativo no cambie la salud) |
| proyectil de otro | 58 |
| explosión (daño >> dist/128) | 66 (dist>>7 = 0:1, 1:4, 2:2, 3:38, 4:21) |
| explosión con `hit == 0` | 0 (la prueba pone `max(1)`) |
| otro jugador | 391 (48 con daño) |
| pierde salud | 172 / no pierde 343 |
| hurtAccum > 0x5FFFF (`PL_HURT_HARD`) / `PL_HURT` | 92 / 80 |

Efectos: lastHitBy y boundRadius van por `Jugador::perdio_vida` (port) — comparados; hurtAccum y PL_HURT_HARD por
`sumar_herida` — comparados; hitFrom por el camino del juego (`danar_jugador`) — comparado. **No comparados del port**:
`knock` (la prueba lo calcula con su `empujon()`), `knockFrames` y la sacudida (contra las constantes
`PASOS_EMPUJE`/`SACUDIDA`, no contra lo que deja `danar_jugador`), la pieza del otro jugador a `PART_NORMAL` (solo se
mira el valor nativo), y la rama de su propio proyectil (`proyectil.rs:3610`). `partida_dos_jugadores` ve el empujón
solo en `pausa_12_5_2075`. Mutaciones: ajl1–ajl8.

## Player_ThrowGrenade (player.c:2235) — POBRE-RAMA (y EFECTO-NO-COMPARADO)

Prueba `t9_jugador::player_throw_grenade`: `Armas::lanzar`; compara clip, autoFire, fireWait, throwTimer, throwDelay,
vars, animIdx. 2500 llamadas.

| rama | comparadas |
|---|---|
| arranca (soltado, clip ≠ 0, timer 0) | 15 (corto 3, largo 12) |
| granada alemana (throwDelay 0x12 / 0xF) | **0** / **0** |
| en marcha, espera | 90 |
| sale la granada | 15 |
| soltado sin granada / con lanzamiento en marcha | 0 / 0 (triviales) |

Delegado `Grenade_Create` + colocación (bajo el suelo, rayo hacia atrás, objeto en el tramo: `proyectil::colocar_granada`):
**no se compara** (la prueba solo cuenta `Some`). La granada alemana la llevan `modos_12_2` y `modos_12_5` (103
llamadas de `Player_GetCtlMode`) pero no la lanzan: sin datos nativos. Mutaciones: ajm1, ajm2 (sobreviven esperado),
ajm3, ajm4, ajm5 (no comparado), ajm6.

## Player_Fire (player.c:2402) — POBRE-RAMA

Prueba `t9_partida::player_fire`: `Armas::disparar` con el arma de la ranura; compara clip, autoFire, fireWait,
recoilAdd. 4264 llamadas, 80 disparos, todos con la pistola 8 y sin cadencia. Por `player_use_weapon` (que también
llama a `disparar`): 161 de pistola 8 y 11 de Thompson (10 con recoilAdd > 0).

| rama | comparadas (fire + use_weapon) |
|---|---|
| fire 0 / clip ≤ 0 | 4184 / **0** |
| modo alt = 0 (no a la mira) | **0** (y alt no se compara: va a la dirección del proyectil) |
| subfusiles: recoilAdd y tope 0x10000 | 0 en player_fire; 11 (10 con tope) en player_use_weapon |
| escopeta, bazooka, francotirador, Garand | **0** (daño/vida en `projectile_create`) |
| con mira (sin fogonazo) | 0 (presentación, sin mutación) |
| vacía el cargador → PVAR_EMPTY | 8 (comparado en use_weapon) |
| cadencia (`POWER_FIRE_RATE`): larga / corta + / corta − | **0 / 0 / 0** |

En las trazas solo `mata2_12_2` tiene `powerFlags` con el bit 3 (paso 4658) y no dispara después: sin datos de
cadencia. Disparos de bazooka en las trazas: 25 (`azar_12_3`@1432/j1). Mutaciones: ajn1, ajn2, ajn4 (sobreviven
esperado), ajn3, ajn5, ajn6.

## Player_SelectWeapon (player.c:2554) — EFECTO-NO-COMPARADO

Prueba `t9_level2p::player_select_weapon`: `Armas::reiniciar` sobre las armas del port (no usa la ranura de la
llamada); compara `parts[0].damage/baseDamage` y la altura. 547 llamadas.

| rama | comparadas | efecto comparado |
|---|---|---|
| con mira → zoom/4 (mín. 400) | 4 (`modos_12_2`@123…) | no (zoom) |
| quita PL_AIMING | 52 | no |
| clip de la nueva 0 → PVAR_EMPTY 1 | 415 | no (vars) |
| agachado → height 0x96 | 168 | sí |
| arma cambia (weapon, aimZoom, fireDelay) | 520 | no (la prueba ignora `ctl.slot`) |
| granada → armFrame 0 | 72 | no (presentación) |
| culatazo 0x80000 | 547 | sí |

Mutaciones: ajo1, ajo2, ajo5 (sobreviven esperado), ajo3, ajo4.
