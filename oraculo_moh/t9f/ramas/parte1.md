# Barrido de ramas, parte 1 (69 funciones de `parte1_filas.tsv`)

Solo lectura del repo y del decomp; sin cargo. Recuentos con `vec.py` sobre las carpetas de `vectores_t9` (ya incluyen
`toma_12_2_633` y `pausa_12_5_2075`, copiadas desde `t9f\ven`; `vec.py` no las cuenta dos veces). «Comparadas» =
llamadas de los vectores que la prueba compara después de sus filtros. Scripts: `vec.py`, `chk_mut.py`, `g1_*.py` …
`g4_*.py`. Mutaciones: `mut1.py` (198: G1 `ag*` 36, G2 `ah*` 49, G3 `aj*` 66, G4 `ak*` 47; `chk_mut.py mut1.py`: cada
OLD aparece una vez exacta en HEAD, 0 mal). Ninguna mutación se compiló ni se corrió: «sobrevive esperado» es una
predicción a partir de los recuentos.

Avisos para todo el barrido:
- Tope de 300 llamadas distintas: en las funciones que corren en cada paso (PlayerScale, PlayerPitch,
  PlayerAxisWithFlag, inl_Rival, Radar_Draw…) las llamadas guardadas se acaban hacia el paso 75-150 en casi todas las
  carpetas. Lo que pasa más tarde no está en los vectores.
- Las funciones sin argumentos (p. ej. SoundQueue_Update) o con los mismos argumentos (SetPushDir) pierden por
  deduplicación justo las llamadas no triviales: hace falta `--vectores-pasos` de un paso.
- `partida_dos_jugadores` no compara `ctl.pitch` ni `numPowerups`/`powerFlags`, aunque `jugadores.txt` los trae, y en
  sus 62416 pasos de jugador comparados no baja nunca la salud.

## Veredictos (25 OK, 28 POBRE-RAMA, 16 EFECTO-NO-COMPARADO; si hay dos, cuenta el primero)

| función | veredicto | lo que falta (y dónde hay datos nativos) |
|---|---|---|
| inl_LadderCheck | OK | |
| CtlDigitalSetButtons | OK | sin ramas |
| CtlAxisSetStick | OK | sin ramas |
| CtlLoadSchemeAltered | POBRE-RAMA (menor) | efecto 2 solo con strafeAxis=2 (2 llamadas: recoger_12_2@1417, pausa_12_5_2075@2075); lateral en eje 3 y ejes 0/1: 0; no hay más barajados en ninguna corrida |
| LoadExtraObjDefs | EFECTO-NO-COMPARADO | solo la ruta; g_NumExtraObjDefs (en `mem`) y los índices de `anadir_extra` no |
| Match_CharacterName | EFECTO-NO-COMPARADO | la prueba indexa la tabla ella misma; la elección del port (`app` `cargar`) no entra |
| Match_WeaponSet | OK | sin ramas |
| Obj_Hurt | POBRE-RAMA | DAMAGE_UP 0/256, DAMAGE_DOWN 0/256, invulnFrames>0 0/256; la prueba no corre `danar_jugador`/`dano_del_autor`. Datos: DAMAGE_DOWN en toma_12_2_633/expira_12_2_* pasos 633-1292, Obj_Hurt en 943, 1066, 1185, 1236 (`--vectores-pasos 940-1240`) |
| Obj_UpdateBounds | EFECTO-NO-COMPARADO | ninguna prueba lee sus vectores (8536 llamadas); `bound` calculado sin comparar; boundJoint≠-1: 0 |
| Obj_ApproxDistXZ | OK | |
| SetPushDir | POBRE-RAMA | solo InitLevel (34, 0 sobre 0); la no trivial (mata2_12_2@2913, Powerup_Expire) se perdió por deduplicación (`--vectores-pasos 2913-2913`) |
| Pose_Blend | OK | |
| Pose_SlerpQuarter | OK | |
| Projectile_Create | EFECTO-NO-COMPARADO | solo daño, vida y velocidad; la marca del dueño y el retroceso WEAPON_PULL_BACK (en las 2519 llamadas) no |
| SoundQueue_Push | OK | sin ramas |
| SoundQueue_Update | POBRE-RAMA | solo el paso 0 (deduplicación); tocar la voz: 0 comparadas. Pasa ~paso 25 de cada corrida y en el 3600 de mata2_12_2/mata2_12_5/recoger_12_2 (`--vectores-pasos 25-25`) |
| SpawnEntityPickup | OK | |
| Player_PickSpawnPoint | POBRE-RAMA | far==0 (el primero) 0/44; found==0 0; sin datos nativos |
| ResetLevelStats | POBRE-RAMA | 0/14 cambian memoria; LEVEL2P nunca suma estadísticas: sin datos posibles |
| Player_Restart | EFECTO-NO-COMPARADO | munición, ammoMax, cargador, ranura y salud en los vectores sin comparar; CHEAT_AMMO y first==-1: 0 |
| Player_NewLife | OK (nota) | la prueba llama a `reaparecer`/`elegir_salida` directamente; `partida_jugadores` no corre |
| Decals_Reset | POBRE-RAMA | 0/14 con calcomanías antes; una vez por corrida, en la carga: sin datos |
| Player_Respawn | OK (nota) | como Player_NewLife; g_LevelFlags no modelado |
| Match_ReadLimits | POBRE-RAMA | las 34 dan (-1, 3600); la rama sin opción del port nunca se compara |
| Match_ShowResults | EFECTO-NO-COMPARADO (+POBRE) | solo el número de voces; gana P1 0/27, límite de bajas 0 |
| Pickup_FindKind | OK | |
| Pickup_Create | POBRE-RAMA | edef->offscreen 0/1152; ninguna entidad del mapa 12 lo lleva (no modelado) |
| Pickup_CreateForEntity | OK | |
| inl_DistV | OK | |
| inl_ApproxLen2 | OK | |
| inl_MinOf | POBRE-RAMA | a>b 0/4144; la prueba compara el `min` de Rust, no `objetos::separar` |
| inl_ToSV | OK | |
| Player_SetStanding | EFECTO-NO-COMPARADO | port<0 (94) filtradas; PL_CROUCHED, escala de ejes y bodySpeedFactors sin comparar; jugador sintético; ojo contra la constante OJO |
| Player_SetCrouching | POBRE-RAMA + EFECTO | montado (hParent≠0) 0/287, ninguna traza; escala de ejes sin comparar |
| Player_UpdateDead | EFECTO-NO-COMPARADO (+POBRE) | quitar PL_CAN_TAUNT al otro (17 casos) sin comparar (`partida_jugadores` no corre); side<0 0/1192 |
| Player_StartDeath | EFECTO-NO-COMPARADO | pausar los potenciadores del rival no se compara; solo 1/49 con rival con potenciadores (pausa_12_5_2075@2075) |
| PlayerBody_StartDeath | POBRE-RAMA | POWER_AIR 0/49; ninguna traza |
| PlayerBody_UpdateDead | POBRE-RAMA | BODY_ENDED → *_WALL_END nunca (pose 32/33, nunca 0x27/0x28) |
| PlayerApplyOptions | POBRE-RAMA | DROP_COMBO, optionsWait≠0, ZOOM AIM, agachado: 0/16; solo corre en los pasos 0-1; la prueba no alimenta el port |
| Player_NextSlot | POBRE-RAMA | saltar ranura con munición -1 0/307, devolver -1 0; ranuras siempre llenas |
| Player_Update | POBRE-RAMA (+EFECTO) | caída pos.y>5000, salto POWER_AIR, BLINK, granada vacía, retroceso: 0 pasos comparados; zoom, recarga y Powerups_Update final sin comparar |
| Player_UseWeapon | POBRE-RAMA | granada, saludo y muerto 0/10691. Granada: Player_ThrowGrenade en centro_12_2/mira0_12_2 desde 186, pot_12_5 498, azar_12_5 507; muerto: toma_12_2_633@633, pot_12_5_205@671 |
| Player_GetCtlMode | POBRE-RAMA (menor) | solo etiquetas de case (pistola 0 apuntando, 7, 9): armas que no salen en ningún dato |
| Player_AimCamera | POBRE-RAMA | pitch=0 en las 4247; el pitch cambia en apuntar_level2p_12_1@210, centro_12_1@31, level2p_12_1@228, azar_12_1@262 (sin vectores de la función allí) |
| inl_ResetPlayer | POBRE-RAMA | pitch≠0 0/37; Player_Reset lo tiene en azar_12_1@2524, azar_12_2@3303, azar_12_5@2633 |
| Player_Reset | EFECTO-NO-COMPARADO | Powerups_Resume del rival (12 llamadas) sin comparar; expirar uno en marcha solo expira_12_2_1292@1291 |
| inl_SetupPlayer | OK | sin ramas |
| Player_Init | EFECTO-NO-COMPARADO | solo salud y maxHealth; crossX/Y, lives, ctlMode, pitchOff/yawOff no |
| Player_OnTouch | POBRE-RAMA (+EFECTO) | tope de 50 nunca (máx ≈38), Obj_Collide=1 nunca; la prueba calcula OBJ_DEAD y «es el 2» ella misma (choques del port sin correr) |
| Player_OnDamage | EFECTO-NO-COMPARADO | knock (con `empujon()` de la prueba), knockFrames y temblor contra constantes, PART_NORMAL del otro, proyectil propio→0 (1809) sin correr el port |
| Player_ThrowGrenade | POBRE-RAMA (+EFECTO) | granada alemana 0 (modos_12_2/12_5 la llevan sin lanzarla); `colocar_granada` sin comparar |
| Player_Fire | POBRE-RAMA | 80 disparos, todos pistola 8: cadencia 0 (mata2_12_2 tiene el bit desde 4658 sin disparar), cargador≤0 0, alt=0 0, escopeta/bazuca/francotirador/Garand 0 (bazuca en trazas: azar_12_3 desde 1432) |
| Player_SelectWeapon | EFECTO-NO-COMPARADO | ignora `ctl.slot`: arma, fireDelay, PVAR_EMPTY, zoom, apuntar sin comparar |
| Player_UpdateAim | EFECTO-NO-COMPARADO | blanco y origen de la bala (World_TraceLine, cerca/lejos) sin comparar; ON_ENEMY solo por el giro de modos≥2 (18 pasos) |
| Player_CenterCrosshair | OK | bordes inalcanzables con las opciones de serie |
| PlayerAxis | OK | rama del stick declarada no modelada |
| PlayerAxisWith | POBRE-RAMA | cabeceo digital≠0 0/232; nativo: apuntar_level2p_12_1 pasos 201-240 (`--vectores-pasos 201-240`) |
| PlayerAxisWithFlag | OK | rama del stick declarada no modelada |
| PlayerScaleAim | POBRE-RAMA | PL_ENEMY_FAR 0/3746; nativo: pot_12_3_303 6219-6230 |
| PlayerScale | POBRE-RAMA | SCOPE con giro 0/10863; ningún dato (hace falta grabar girando con el francotirador apuntando) |
| PlayerPitch | OK | |
| PlayerPitchCenter | OK | |
| Player_Control | POBRE-RAMA (+EFECTO) | POWER_SLOW/FREEZE 0 pasos comparados (lento_12_2 desde 1673, parado_12_2 desde 1659, acuerdo 121); scope girando 0; modos 0/1 con ON_ENEMY 0 (pot_12_3_303 6219+); todo el cabeceo sin comparar |
| Player_AddKills | POBRE-RAMA | espera tras negativo, límite de bajas, resta sin negativo: 0/187; sin datos (vectores completos) |
| Player_HolsterWeapon | EFECTO-NO-COMPARADO | sonido de guardar en g_Voices (145) sin comparar; el port lo hace en `mundo.rs` |
| inl_Rival | OK | |
| Radar_Draw | OK | solo el anillo de salud es lógica comparada; Radar_DrawBlip presentación |
| ObjDef_InitFromTSP | EFECTO-NO-COMPARADO | solo vuelta, numVerts, numNormals; árbol de nodos, tspColors, texturas animadas no |
| Compartment_LoadNow | OK | |


---

# Grupo G1 (18 funciones)

Recuentos con `vec.py` sobre las 68 carpetas de `vectores_t9` (ya incluyen `toma_12_2_633` y `pausa_12_5_2075`, que se
copiaron allí desde `t9f\ven`; `vec.py` no las cuenta dos veces). Scripts: `g1_*.py`. Mutaciones: `mut1_g1.py`
(36, `chk_mut.py`: 0 mal). «Comparadas» = llamadas de los vectores que la prueba compara (tras sus filtros).

---

## inl_LadderCheck (builtin.c:48) — OK
Prueba `t9_partida::inl_ladder_check`: todas las llamadas; compara radio y tope del LadderCtl con la escalera del port y
`ladderTop` después con `sim::jugador::alcanza` (entrada tomada de la llamada: pos de la escalera y del jugador).
- radio >= Obj_DistXZ && pos.y >= top -> `ladderTop = top` (no trivial): **264 de 2400**.
- dentro del radio pero por encima del tope (rechazo por altura): 42 de 2400 (azar_12_1@2094, azar_12_3@93).
- fuera del radio: ~2077 (trivial).
Delegado: Obj_DistXZ, cubierto por `alcanza` (distancia_xz) y el resultado.
Mutaciones: agl1 (quita la condición de altura), agl2 (radio al revés).

## CtlDigitalSetButtons (control.c:56) — OK (sin ramas)
Tres asignaciones, sin ramas. Prueba `t9_recogibles::ctl_digital_set_buttons`: 24 llamadas (6 esquemas x 4), compara
los argumentos (btnNeg, btnPos, invert) con `MandosCambiados::botones`/`inv`/`flip` del port; la escritura en
`g_CtlDigital` no se compara (el port no tiene esa tabla: aplica los mandos al comando). invert=1 en 7 de 24.
Las ramas que deciden los argumentos son de CtlLoadSchemeAltered (abajo). Mutación: agc4 (cruceta al revés), agc1/agc2.

## CtlAxisSetStick (control.c:183) — OK (sin ramas)
Dos asignaciones. Prueba `ctl_axis_set_stick`: 24 llamadas, compara (stick, invert) con `MandosCambiados::sticks` e
inv/flip. Mutación: agc6 (sticks del esquema 1), agc3.

## CtlLoadSchemeAltered (control.c:514) — POBRE-RAMA (menor)
Ramas: effect==2 (barajado: 4 bucles do-while sin repetir y 3 switch de botones) / effect==1 (flip=!flip, inv=1) /
switch(scheme) con 0,1,2,3,4,5,-1 (-1 llama a CtlLoadScheme).
Prueba `ctl_load_scheme_altered` (+ las dos de arriba, que comparan los argumentos de las 4+4 llamadas que hace):
vuelta 0, scheme==1, flip==0 en las no barajadas, semilla de después en las barajadas.
- effect 0: 2 de 5 (mata2_12_5@3516, recoger_12_2@2028). effect 1: **1 de 5** (mata2_12_5@2905). effect 2: **2 de 5**
  (recoger_12_2@1417, pausa_12_5_2075@2075, esta solo en la carpeta nueva).
- En los barajados: moveAxis 0 (recoger) y 1 (pausa): las dos ramas del switch de andar; turnAxis 3 y 0: las dos;
  **strafeAxis 2 en los dos: las ramas strafeAxis==3 (arriba/abajo) y 0/1 (L1/R1) tienen 0 llamadas**; inv del
  barajado = 0 en las dos (flip = 1 en las dos).
- scheme != 1: 0 (el port solo tiene el esquema 1: no modelado, listado sin mutación; -1 -> CtlLoadScheme igual).
Nativo con más barajados: ninguno a la vista en las 68 carpetas (solo 2 llamadas con effect 2); haría falta otra
corrida con el potenciador de mandos al azar (Powerup_OnTouchRandom) para una semilla con strafeAxis 0, 1 o 3.
Mutaciones: agc1 (strafe 3, vive), agc2 (strafe 0/1, vive), agc3 (flip del revés), agc4, agc5 (bucle sin repetir).

## LoadExtraObjDefs (load_scene.c:465) — EFECTO-NO-COMPARADO
Ramas: `off != 0` (anims) y el bucle de ObjDef_Relocate sobre n defs (n = 2, 2, 9 en todas: g_NumExtraObjDefs 0->2->4->13
en las `mem`). Prueba `load_extra_obj_defs`: 102 llamadas (3 por carpeta), compara **solo la ruta** (arg `path`) con
`game::nivel::extras_partida`. Ni el número de defs añadidas (g_NumExtraObjDefs, que está en las `mem`) ni lo que hace
`Bsd::anadir_extra` (índices corridos de anims/huesos/mallas) se compara.
Mutación: age1 (anims sin correr: vive en esta prueba).

## Match_CharacterName (load_scene.c:860) — EFECTO-NO-COMPARADO (la elección del port no entra)
Ramas: `(u8)player == 0` -> g_MatchChar1, si no g_MatchChar2. 52 llamadas: player 0 en 26, player !=0 en 26; en las 26
carpetas los dos nombres son distintos (las dos ramas se distinguen). Pero la prueba hace ella misma
`char_names[personajes[k]]`; el código del port que elige (`app::Visor::cargar`, `o.personajes[k % 2]`) no lo llama
ninguna prueba. Mutación: agw2 (vive).

## Match_WeaponSet (load_scene.c:868) — OK (sin ramas)
Devuelve g_MatchWeaponSet. 34 llamadas comparadas, ret != 0 en 4 (modos_12_2..4: 1,2,3,4). La prueba compara la opción
de la grabación con la vuelta (tautológica para el port); lo que el port hace con el juego de armas lo compara
`load_extra_obj_defs` (ruta del .BSD de armas). Mutación: agw1 (mata en load_extra_obj_defs, vive en match_weapon_set).

## Obj_Hurt (obj_collide.c:159) — POBRE-RAMA
Ramas: invulnFrames>0 return; causante OBJ_PLAYER / OBJ2_PLAYER1 / OBJ2_PLAYER2 / ninguno; DAMAGE_UP (dmg<<=);
DAMAGE_DOWN (dmg>>=); health<=0 y no OBJ_DEAD -> Player_AddKills (+1 al otro / -1 a sí mismo), ST_DIED, OBJ_DEAD;
health=0; OBJ_HIT_COUNTED -> Player_CountHit.
Prueba `obj_hurt`: llamadas con obj jugador (256 de los vectores).
- invulnFrames>0: **0 de 256** (rechazo; en ninguna traza hay invulnFrames != 0).
- causante OBJ_PLAYER 48, P1 95, P2 113, ninguno 0.
- **DAMAGE_UP en el causante: 0 de 256; DAMAGE_DOWN: 0 de 256** (daño efectivo == dmg en todas las no mortales).
- muere: 49 (todas con causante P1/P2); de ellas -1 (a sí mismo) 31 y +1 18 (Player_AddKills desde Obj_Hurt).
- ya muerto (OBJ_DEAD antes): 0. OBJ_HIT_COUNTED: 48 (Player_CountHit: SIN_PRUEBA, sin equivalente).
Delegados: Player_AddKills sí se compara (la llamada del nativo en ese paso), pero **a quién suma la baja lo calcula
la prueba** (`if a == k {-1} else {+1}`), no `Mundo::danar_jugador` (proyectil.rs:2743); el daño con potenciadores lo
calcula `dano_con_potenciadores` llamado desde la prueba, no `dano_del_autor`.
Dónde hay nativo: la traza tiene DAMAGE_DOWN en `jugador` en toma_12_2_633 / expira_12_2_1292 / expira_12_2_1891
(pasos 633–1292) con Obj_Hurt en los pasos 943, 1066, 1185, 1236 (`.llamadas.txt`; quién dispara no se sabe sin
vectores): `--vectores-pasos 940-1240`. DAMAGE_UP en mata2_12_5 (4594–5816) y recoger_12_3/radar_12_3 (4937–fin): 0
Obj_Hurt en esos tramos.
Mutaciones: agh1 (sin DAMAGE_UP, vive), agh2 (DOWN, vive), agh3 (invuln, vive), agh4 (salud a 0, mata), agh5 (baja
propia en danar_jugador, vive en obj_hurt), agh6 (dano_del_autor, vive).

## Obj_UpdateBounds (obj_collide.c:1266) — EFECTO-NO-COMPARADO
Ramas: boundsStamp == stamp -> -1; boundJoint == -1 con OBJ_PLAYER (matriz sin cabeceo) / sin él (obj->m) /
boundJoint != -1 (Obj_JointPos); numParts == 0 -> -0x7FFF; jugador: Obj_CalcHitPoints del cuerpo y sella.
En los vectores (8536 llamadas): -1 en 86, jugador 2745, no jugador 5705, boundJoint != -1 en 0, -0x7FFF en 5702.
**Ninguna prueba lee los vectores de Obj_UpdateBounds**: la fila apunta a `player_set_crouching`, que compara
`boundLocal.vy` (la entrada) con el centro de `sim::objetos::limites`; `bound` (lo que calcula) no se compara en
ninguna de las 8536. El port no tiene el giro (rot.z del jugador) ni las piezas.
Mutación: agb1 (centro restado: mata por set_crouching/standing). La parte girada no tiene código en el port.

## Obj_ApproxDistXZ (objects.c:1977) — OK
Ramas: dx<0 (abs), dz<0 (abs), min = dz si |dz|<|dx| si no dx. Prueba `obj_approx_dist_xz`: todas (10684).
dx<0 5342, dz<0 5342, min=dz 4918, min=dx 5766. Mutaciones: agd1 (max en vez de min), agd2 (sin abs).

## SetPushDir (objects.c:2042) — POBRE-RAMA (sin ramas; datos triviales)
Sin ramas: `g_PushDir = dir`, devuelve el anterior. Prueba `set_push_dir` filtra `desde == InitLevel`: 34 llamadas,
**todas dir=0 sobre 0 (vuelta 0)**. La única con valor (mata2_12_2@1660, Powerup_Grant, dir=4, vuelta 0) se salta
aquí (la compararía `powerup_grant`). La de Powerup_Expire de mata2_12_2@2913 (dir=0 sobre 4: la única con vuelta !=0)
**no está en los vectores**: tiene los mismos argumentos que la de InitLevel y la deduplicación (hash de argumentos)
la quita; se sacaría con `--vectores-pasos 2913-2913` en mata2_12_2.
Mutación: agp1 (rango del empujón: vive en set_push_dir).

## Pose_Blend (pose.c:45) — OK
`Pose_SlerpQuarter(…, count & 0xFF)`: count siempre 5 (count > 255: 0, trivial). Mismos recuentos que abajo (8868
llamadas). Mutaciones: las de Pose_SlerpQuarter (mismo `slerp`).

## Pose_SlerpQuarter (pose.c:492) — OK
Ramas por cuaternión: casi iguales (copia pa) / lineal pos / lineal neg / slerp pos / slerp neg (kb=-kb). Prueba
`pose_slerp_quarter`: 8869 llamadas, 44345 cuaterniones: iguales 1612, lineal pos 33613, lineal neg 360 (se comparan
con tolerancia ±1 por el opuesto), slerp pos 8224, slerp neg 536.
Mutaciones: agq1 (iguales), agq2 (lineal neg), agq3 (umbral lineal), agq4 (slerp neg).

## Projectile_Create (projectile.c:1033) — EFECTO-NO-COMPARADO
Ramas: modelHash == -1 (sin modelo) / con modelo; shooter OBJ2_PLAYER1 / PLAYER2 (el proyectil hereda el dueño);
shooter OBJ_PLAYER con WEAPON_PULL_BACK (retrocede 3/4 de la distancia boca-cuerpo); hash 0 o -1 sin render de piezas.
En los vectores (2519 de jugador): sin modelo 2498, con modelo 21; P1 1015, P2 1504; balas 2498, granadas 15, cohetes 6.
Prueba `projectile_create`: compara **solo los argumentos** daño, vida y rapidez (lo que decide quien llama) con las
constantes del port; nada de lo que hace Projectile_Create (flags2 del dueño, `*vuelve.pos` con el retroceso,
flags) se compara, aunque está en las 2519 llamadas (`*vuelve.flags2`, `*vuelve.pos`).
Delegados: Projectile_Aim y Obj_UpdateBounds, no comparados.
Mutaciones: agj1 (retroceso 1/2, vive en esta prueba), agj2 (dueño siempre el 0, vive). Render/hash: no modelado.

## SoundQueue_Push (sound.c:502) — OK (sin ramas)
Sin ramas; la cola circular `& 7`. Prueba `sound_queue_push`: 147 llamadas, compara cola nueva y las palabras de la
entrada. Cola de antes 0..5 (AnnounceMatchStart 0,1,2; AnnounceLeader 3,4,5 en mata2_12_2, mata2_12_5, recoger_12_2
@3600): **la vuelta de 7 a 0 no ocurre nunca** (como mucho 6 voces por corrida; cobertura: 6 en todas), así que no
hay datos posibles. Mutaciones: agv1 (`& 15`, vive necesariamente), agv2 (entrada equivocada, mata).

## SoundQueue_Update (sound.c:532) — POBRE-RAMA
Ramas: head != tail && voice < 0 (si no, nada); waiting == 0 -> empieza a esperar (time = tick + delay); waiting y
tick >= time -> Sound_Play, avanza la cabeza, waiting = 0, y si la siguiente tiene delay < 0 suena sin esperar.
Prueba `sound_queue_update`: solo las llamadas del paso 0 (14, una por carpeta con este vector): **solo la rama
«empieza a esperar»** (waiting 0->1, time 0->25). La función no tiene argumentos: la deduplicación deja una llamada
por corrida (y las dos de pausa/toma, pasos 2068 y 625, no cambian nada y no se comparan).
- Tocar la voz (Sound_Play, cabeza, waiting=0): **0 comparadas**; pasa en todas las corridas a ~25 pasos del inicio
  (AnnounceMatchStart, retardo 0x19) y a los 3600 en mata2_12_2/mata2_12_5/recoger_12_2 (AnnounceLeader): se sacaría
  con `--vectores-pasos` de un paso (la primera llamada del tramo), p. ej. 25-25 o 26-26.
- delay < 0: no lo empuja nadie (todas las voces con retardo 25 o 0): no ocurre en ningún nativo.
Delegado: Sound_Play, no comparado.
Mutaciones: agu1 (un paso tarde, vive), agu2 (retardo +1, mata).

## SpawnEntityPickup (spawn.c:111) — OK
Ramas: Pickup_CreateForEntity NULL -> 0 / creado -> Obj_PlaceAtEntity, ENT_SPAWNED, Msg_Initialize, 0.
Prueba `spawn_entity_pickup`: 2795 llamadas (todas en el paso 0): no se crea 2300, se crea 495 (todos cayendo,
`Powerup_UpdateFalling`). Compara si se crea, posición, ángulos y si cae. ENT_SPAWNED y la lista no (sin equivalente).
Delegados: Pickup_CreateForEntity y Obj_PlaceAtEntity: comparados por el resultado.
Mutaciones: agn1 (var5 100), agn2 (sin los ángulos).

## Player_PickSpawnPoint (spawn.c:433) — POBRE-RAMA
Ramas: found == 0 -> Player_PlaceAtStart; far > 0 -> uno al azar de los lejanos / far == 0 -> el primero libre;
suelo encontrado (y != -0x7FFF) -> pos.y y **escribe ent->def->pos.vy** / sin suelo.
Prueba `player_pick_spawn_point`: 44 llamadas; compara pos, rot.y, ctl.pitch y la semilla de después.
- found == 0: 0 (y el port no hace PlaceAtStart: `elegir_salida` vuelve sin moverlo si no hay salidas; no modelado).
- far > 0: en las 44 el destino está a >= 2000 de donde estaba y hay puntos conocidos lejos (con los puntos de salida
  vistos por nivel); **far == 0: 0 de 44** (no hay nativo a la vista; no se puede saber sin las entidades).
- suelo que cambia la altura: 39 de 44 (escrituras `ram:801F…` = def.pos.vy). La escritura en la entidad no la tiene
  el port ni se compara.
Delegados: Coll_WorldFloorAt (comparado por pos.y), inl_Rand (por la semilla).
Mutaciones: agk1 (sin far==0, vive), agk2 (all->any), agk3 (sin suelo, mata).

---

# Grupo G2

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

---

# Grupo G3 (player.c: PlayerApplyOptions … Player_SelectWeapon)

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

---

# Grupo G4

16 funciones: Player_UpdateAim, Player_CenterCrosshair, PlayerAxis, PlayerAxisWith, PlayerAxisWithFlag, PlayerScaleAim,
PlayerScale, PlayerPitch, PlayerPitchCenter, Player_Control, Player_AddKills, Player_HolsterWeapon, inl_Rival,
Radar_Draw, ObjDef_InitFromTSP, Compartment_LoadNow.

Scripts (en esta carpeta): `g4_lib.py` (lee solo `vectores_t9`), `g4_small.py` (Scale, ScaleAim, Pitch,
CenterCrosshair, PitchCenter), `g4_scope.py`, `g4_cap.py` (llamadas guardadas frente al tope de 300), `g4_ejes2.py`
(PlayerAxis*: digital o stick según `<g>.entrada.txt`), `g4_ctl.py` (Player_Control y Player_UpdateAim en los pasos
que compara `partida_dos_jugadores`: `jugadores.txt` con paso < `acuerdo.txt`), `g4_traza.py` (la traza del primer
jugador en todas las corridas, para encontrar datos del nativo), `g4_kills.py`, `g4_rival.py`, `g4_radar.py`.
Mutaciones: `mut1_g4.py` (47, `chk_mut.py`: 0 mal).

Notas generales:
- `toma_12_2_633` y `pausa_12_5_2075` ya están copiadas en `vectores_t9` (idénticas a las de `t9f\ven`): todos los
  recuentos de aquí las incluyen una sola vez (67 carpetas). `vec.calls(f)` con `ven=True` las cuenta dos veces.
- Tope de 300 llamadas distintas: en las funciones de cada paso las llamadas guardadas acaban hacia el paso 75-150
  (`g4_cap.py`): PlayerScale 35 de 38 carpetas cortadas, PlayerPitch y PlayerAxisWithFlag 33, inl_Rival 34,
  Radar_Draw 27 (radar_12_* son de `--vectores-pasos`). Lo que pasa más tarde en la partida no está en los vectores.
- Las llamadas «distintas» se cuentan por argumentos y lo que señalan: en PlayerAxis* (`pad`, `axis`, `*v`) casi
  todo se repite, y quedan 873 / 222 llamadas de PlayerAxis / PlayerAxisWith en todo el corpus.
- `partida_dos_jugadores` compara pos, `ctl.yaw`, salud, salud llena, altura, bajas, ranura y ojo; no `ctl.pitch`,
  aunque `jugadores.txt` lo trae. Pasos de jugador comparados (paso < acuerdo): 62416; en 0 de ellos baja la salud.

---

## Player_CenterCrosshair (player.c:2936) — `t9_jugador::player_center_crosshair`

Ramas C: aimYaw a 3/4 y crossX = t+0x100 si |t| <= crossRangeX [no trivial]; si no, borde por aimYaw>0 / <0 [no
trivial]; lo mismo con aimPitch / crossY (centro 0x47).
Prueba: todas las llamadas, sin filtro; compara aimYaw, aimPitch, crossX, crossY de después.
Recuento (86 llamadas, 3 carpetas): aimYaw != 0 en 30, aimPitch != 0 en 30 (todas en apuntar_level2p_12_1, pasos
301-330); crossX o crossY en el borde: 0 de 86.
Los bordes no se alcanzan en la práctica: Player_Control deja |aimYaw| <= crossRangeX·max/256 (y aimPitch igual con
60), así que 3/4 de él da siempre |t| <= 3/4 del margen; solo cambiando crossRange o el tope del eje entre dos pasos.
Efectos delegados: ninguno.
Mutaciones: akx1 (aimYaw), akx2 (aimPitch), akx3 (borde derecho; se espera que sobreviva).
Veredicto: **OK** (las ramas alcanzables, comparadas; los bordes, inalcanzables con las opciones de serie).

## PlayerAxis (player.c:2996) — `t9_jugador::player_axis` (`ejes_jugando`)

Ramas C: *v = CtlDigitalUpdate [no trivial si != 0]; si 0 y analógico, CtlAxisValue (stick) [no trivial].
Prueba: juega la grabación y compara el `*v` de la última llamada de cada paso/mando/eje con `ejes[k].valor`; salta
las llamadas con stick (el port no lleva la curva del mando, divergencia declarada) y desde acuerdo o la primera muerte
distinta.
Recuento (por `<g>.entrada.txt`: mando sin stick = digital; antes de acuerdo): digital 585 + 180 de corridas sin
entrada (modos_, tipo_), con *v != 0: 270 (eje WALK 11, STRAFE 21, YAW 238); stick 184, con *v != 0 139, no
comparadas.
Efectos delegados: ninguno.
Mutaciones: aka1 (aceleración digital), aka2 (rama del stick; se espera que sobreviva: declarada).
Veredicto: **OK** (la rama del stick, declarada fuera).

## PlayerAxisWith (player.c:3005) — `t9_jugador::player_axis_with`

Ramas C: digital del cabeceo [no trivial si != 0]; si 0 y analógico, stick del cabeceo; si sigue 0, el stick de andar
con la configuración del cabeceo (CtlAxisValueWith) [no trivial].
Prueba: como PlayerAxis; además salta las llamadas con stick en andar.
Recuento: 232 llamadas comparables (digital 178 + 54 sin entrada); con *v != 0: **0**. Stick 43, con *v != 0: 1
(level2p_12_1@308), no comparada.
El nativo sí lo hace: el primer jugador mueve el cabeceo con botones en la mira móvil en apuntar_level2p_12_1, pasos
201-240 (traza: aimPitch cambia sin L3 en 40 pasos, mando 0 = 1012 sin stick, `g4_traza.py`). Como las llamadas se
deduplican por (pad, *v antes), hace falta `--vectores-pasos 201-240` (una por paso).
Efectos delegados: ninguno.
Mutaciones: akw2 (digital del cabeceo, compartida con WithFlag), akw1 (stick de andar; se espera que sobreviva).
Veredicto: **POBRE-RAMA** (digital distinto de 0: 0 de 232; datos en apuntar_level2p_12_1 201-240).

## PlayerAxisWithFlag (player.c:3016) — `t9_jugador::player_axis_with_flag`

Ramas C: digital [no trivial]; stick; stick de andar solo con PL_AIMING [no trivial].
Prueba: como PlayerAxisWith.
Recuento: digital 9468 + 2100 sin entrada; con *v != 0: 186 (todas sin PL_AIMING, centro_12_1 pasos 31+). Stick 674,
no comparadas; stick con PL_AIMING: 0.
Efectos delegados: ninguno.
Mutaciones: akw2 (digital), akw3 (PL_AIMING del stick de andar; se espera que sobreviva).
Veredicto: **OK** para lo digital; la rama propia de la función (stick de andar con PL_AIMING) tiene 0 llamadas y la
prueba la saltaría (stick, declarada).

## PlayerScaleAim (player.c:3027) — `t9_jugador::player_scale_aim`

Ramas C: PL_SLOW_AIM → 3/8, si no 9/16 [la de 9/16 no modelada: el port no tiene FAST AIM, la prueba exige SLOW_AIM];
PL_ON_ENEMY con flags<0 (PL_ENEMY_FAR) → >>2 [no trivial]; ON_ENEMY sin FAR → >>1 [no trivial].
Prueba: todas, con `escala_movil`.
Recuento (3746 llamadas): v != 0 en 1576 (todas SLOW_AIM); ON_ENEMY sin FAR y v != 0: 8 (tipo_12_1_301 728-741);
**ON_ENEMY con FAR: 0**; sin SLOW_AIM: 0.
El nativo sí lo hace: primer jugador en modo <2 con ON_ENEMY|ENEMY_FAR girando en pot_12_3_303, pasos 6219-6230 (9
pasos, traza). Nota: el port comparte `frenar` con PlayerScale, cuya prueba sí tiene 3 llamadas con FAR (aks2 caería
por ahí).
Efectos delegados: ninguno.
Mutaciones: aks4 (3/8), aks2 (FAR), aks3 (ON_ENEMY cerca).
Veredicto: **POBRE-RAMA** (ENEMY_FAR 0 de 3746; datos en pot_12_3_303 6219-6230).

## PlayerScale (player.c:3043) — `t9_jugador::player_scale`

Ramas C: PL_SCOPE_MASK → >>3 [no trivial]; ctlMode < 2 → PlayerScaleAim [inalcanzable: solo la llaman los modos >= 2,
player.c:3247/3269/3280]; ON_ENEMY con flags<0 → >>2, sin → >>1 [no triviales].
Prueba: todas, con `escala(modo, v)`.
Recuento (10863 llamadas): v != 0 en 2000; **SCOPE_MASK con v != 0: 0** (53 llamadas con SCOPE_MASK, en
modos_12_2/12_3, todas con v = 0); ON_ENEMY+FAR 3 (centro_12_1 36-38); ON_ENEMY sin FAR 11; sin ON_ENEMY 1986.
Ni en los vectores ni en `jugadores.txt` hay un paso con la mira telescópica girando (modos_12_2/3: 98 pasos con
SCOPE_MASK, 0 con ctl.yaw cambiando): hace falta una grabación nueva que gire con el francotirador apuntando.
Efectos delegados: ninguno.
Mutaciones: aks1 (SCOPE), aks2, aks3.
Veredicto: **POBRE-RAMA** (SCOPE_MASK con giro: 0 de 10863; sin datos en el nativo).

## PlayerPitch (player.c:3058) — `t9_jugador::player_pitch`

Ramas C: v != 0 [no trivial]: pitch − v/2; tope arriba; tope abajo.
Prueba: todas con `girar`; compara ctl.pitch y *v.
Recuento (10644): v != 0 en 186; tope arriba 29, tope abajo 31 (centro_12_1 57-61).
Efectos delegados: ninguno.
Mutaciones: akp1, akp2.
Veredicto: **OK**.

## PlayerPitchCenter (player.c:3076) — `t9_level2p::player_pitch_center`

Ramas C: |pitch>>2| <= 0x27FFFF → 3/4; si no → 7/8 [las dos no triviales].
Prueba: todas, con `cabeceo_al_centro`.
Recuento (263): pitch != 0 en 146; cerca 97, lejos 49 (centro_12_1 71+).
Efectos delegados: ninguno.
Mutaciones: akq1, akq2.
Veredicto: **OK** (la función pura; que `controlar` la llame en su sitio no lo compara nadie: ver Player_Control).

## Player_Control (player.c:3085) — `t9_level2p::partida_dos_jugadores`, `spin_y_por_modo`

Sin vectores. Lo compara la partida entera (pos, ctl.yaw, salud, altura, bajas, ranura, ojo) hasta acuerdo;
`spin_y_por_modo` solo mira la traza del nativo frente a `gira_con_la_mira` (no corre el port).
Ramas con efecto de juego, pasos de jugador comparados (de 62416) en que pasan (`g4_ctl.py`):
- sin apuntar, andar/lateral (PlayerAxis WALK/STRAFE): se mueve en 38737. Comparado (pos).
- deja de apuntar → pos = aimAnchor: 127; empieza a apuntar (ancla): 130. Comparado (pos).
- apuntando, asomarse (aimStrafe): pos cambia en 326. Comparado.
- **POWER_SLOW (v >>= slowShift): 0**; **POWER_FREEZE (quieto): 0**. En el nativo: lento_12_2 desde el paso 1673 y
  parado_12_2 desde el 1659, pero su acuerdo es 121; en las pot_* no hay `jugadores.txt`.
- modos 0/1, mira en el borde → yaw += v: 944 con ctl.yaw cambiando. Comparado.
- modos 0/1, borde de arriba/abajo → pitch −= v: **efecto no comparado** (ctl.pitch no se compara).
- modos >= 2: yaw += PlayerScale(v): 18644; con ON_ENEMY 18 (FAR 4, dig_12_2 1066-1162); **con SCOPE_MASK: 0**;
  modos 0/1 con ON_ENEMY girando: **0** (en el nativo, pot_12_3_303 6219-6230, sin `jugadores.txt`).
- modo de mira 1: PlayerAxisWithFlag → PlayerScale → PlayerPitch; con L3, PlayerPitchCenter; modos 0 y 2 de
  CtlGetAimMode y PL_PITCH_LOCK (el port solo tiene el 1): todo es cabeceo, **no comparado** (396 pasos comparados con
  ctl.pitch cambiando).
- cambio de modo (borra aimYaw, ON_ENEMY, spin; cruz de cohete): 277.
- modos 7/8 → Player_UpdateAim, si no rot = pitch/yaw: 15151 con yaw cambiando en 7/8.
Efectos delegados: Player_ClimbLadder (no es de este grupo; dig_12_3 corta en 627 justo en la escalera),
Player_AimCamera (cámara: ojo comparado), Player_UpdateAim (abajo), Player_CenterCrosshair (función pura comparada
aparte).
Mutaciones: akc1 (lento), akc2 (parado), akc3 (aimAnchor), akc4 (asomarse), akc5 (borde → yaw), akc6 (borde →
pitch, se espera que sobreviva), akc7 (PlayerScale), akc8 (PlayerPitchCenter en controlar, se espera que sobreviva),
akc9 (cambio de modo).
Veredicto: **POBRE-RAMA** (POWER_SLOW y POWER_FREEZE 0 pasos comparados; scope girando 0; modos 0/1 con ON_ENEMY 0)
y además **EFECTO-NO-COMPARADO** (todo el cabeceo: ctl.pitch está en `jugadores.txt` y la prueba no lo mira).

## Player_UpdateAim (player.c:2644) — `t9_level2p::partida_dos_jugadores`

Sin vectores. Port repartido: `mirar_enemigos`/`mira_cerca` (ON_ENEMY, FAR), `disparar` (blanco, aimFrom cerca/lejos),
`controlar` (girando ≈ spin.y), `app::personajes::sync` (giro del arma en pantalla, presentación).
Ramas con efecto de juego:
- zoom >= 0x191 sin SMOOTH_ZOOM → spin 0 y no marca: 98 pasos comparados con SCOPE_MASK (modos_12_2/3); su efecto
  (no frenar el giro por ON_ENEMY) no se ve: 0 pasos girando con la mira telescópica.
- PL_ANIM_NO_AIM, modos 0/1 → spin = yaw + aimYaw·8 …: 890 pasos; comparado como `girando` frente a spin.y != 0 en el
  modo 0 (y en el 1) del primer jugador.
- PL_ANIM_NO_AIM, modos 7/8: llega al ojo agachado (2405 pasos agachado con NO_AIM en 7/8, ojo comparado).
- World_TraceLine (blanco = choque o punto lejano), el objeto más cercano acorta el blanco (best != dlen), blanco cerca
  (PL_AIM_NEAR: aimFrom = ojo; 19811 pasos en modos 0/1/7/8) o lejos (aimFrom = boca o ojo con SMOOTH_ZOOM): solo
  cambian de dónde y hacia dónde sale la bala. 640 disparos (PL_FIRED) en pasos comparados, 309 con AIM_NEAR y 331 sin
  él, y **0 pasos comparados en que baje la salud**: ningún disparo comparado llega a dar. Las pruebas de Player_Fire y
  Projectile_Create no comparan origen ni dirección. **Efecto no comparado.**
- PL_ON_ENEMY / PL_ENEMY_FAR (otro jugador a 0x4B0 / 0xABE o más): se ve solo en el giro (PlayerScale): modos >= 2,
  18 pasos girando con ON_ENEMY, 4 con FAR (dig_12_2 1066-1162); modos 0/1: 0 comparados.
- pitchOff/yawOff: no comparados (presentación del arma).
Efectos delegados: Obj_TraceSphere, Obj_TraceLine, Obj_RayParts, Weapon_GetBarrelPoints (todo dentro de lo de arriba).
Mutaciones: aku1 (ON_ENEMY), aku2 (FAR), aku3 (best != dlen), aku4 (cerca/lejos), aku5 (zoom), aku6 (spin con
NO_AIM), aku7 (World_TraceLine). Se espera que aku3, aku4, aku7 sobrevivan.
Veredicto: **EFECTO-NO-COMPARADO** (blanco y aimFrom de la bala: ningún golpe en pasos comparados) y POBRE-RAMA en
ON_ENEMY de los modos 0/1.

## Player_AddKills (player.c:3414) — `t9_partida::player_add_kills`

Ramas C: g_MatchOver → nada [trivial]; kills == 0, en la espera y kills > 0 → killsBlockUntil = tick [no trivial]; si
no, suma: kills > 0 → PL_CAN_TAUNT [no trivial]; suma < 0 → kills 0 y espera 150 [no trivial]; límite de bajas →
Match_ShowResults [no trivial, delegado].
Prueba: todas; compara kills, killsBlockUntil, PL_CAN_TAUNT y si salen los resultados en esa llamada.
Recuento (187 llamadas: 138 con kills 0 desde Player_Restart, 31 con −1 y 18 con +1 desde Obj_Hurt): acabada 22;
**espera (bloqueo): 0**; +1 con PL_CAN_TAUNT: 15; −1 que deja < 0: 23; **−1 que deja >= 0: 0**; **límite de bajas:
0** (los 27 Match_ShowResults vienen de MainLoop, por tiempo).
Los vectores de AddKills están completos (ninguna carpeta llega a 300): ninguna corrida tiene un suicidio seguido de una
baja en menos de 150 pasos, ni límite de bajas. Hace falta grabarlo (partida con `limite` de bajas; suicidio con
granada y baja enseguida).
Efectos delegados: Match_ShowResults (resultados): se compara si salen, pero nunca salen desde aquí.
Mutaciones: akk1 (espera), akk2 (burla), akk3 (espera 150), akk4 (límite), akk5 (acabada).
Veredicto: **POBRE-RAMA** (espera 0/187, límite 0/187, resta sin quedar en negativo 0/187; sin datos en el nativo).

## Player_HolsterWeapon (player.c:3460) — `t9_jugador::player_holster_weapon`

Ramas C: Player_NextSlot == −1 → nada [trivial]; PL_HOLSTERING, holsterSnd >= 0 → Sound_Play (banco del arma o del
modelo) [no trivial], animación PANIM_HOLSTER, switching = 1 [no triviales].
Prueba: todas; compara PL_HOLSTERING, switching y chan[0].animIdx.
Recuento (145): guarda 145, switching 145, animIdx 145; NextSlot −1: 0 (trivial); las 145 dejan el sonido en
g_Voices (`mem g.g_Voices[k].snd/pitch/…`), que la prueba no mira. El port lo hace en `mundo.rs` (`guardada`,
`sonido_guardar`), fuera de `guardar`.
Efectos delegados: Sound_Play → **no comparado**; Obj_SetAnim → comparado (animIdx).
Mutaciones: akh1 (switching), akh2 (sonido; se espera que sobreviva).
Veredicto: **EFECTO-NO-COMPARADO** (el sonido de guardar el arma, en las 145 llamadas del nativo).

## inl_Rival (radar.c:78) — `t9_level2p::inl_rival`

Ramas C: obj == g_pPlayerObj → el 2; si no → el 1.
Recuento (10684): 5342 y 5342.
Mutaciones: akv1.
Veredicto: **OK**.

## Radar_Draw (radar.c:160) — `t9_level2p::radar_draw`

Ramas C: g_Paused → nada [trivial]; Radar_DrawBlip (cruz del rival, a 5120 en el borde, color por la altura)
[presentación]; anillo: 0x20 − salud segmentos (1,1,1) [no trivial], el resto en degradado, i < 16 sube / i >= 16 baja
[no triviales]; addPrim de los pares [presentación].
Prueba: los colores que cambian en `g_RadarRing` frente a `app::colores_anillo`.
Recuento (8657 llamadas): salud < 32 en 363, < 16 en 227; con palabras del anillo comparadas 64; negro comparado 10
(pausa_12_5_2075@2074, radar_12_2 1303+), negro en la segunda mitad 6; color de la primera mitad 54 y de la segunda 54.
No comparado (presentación, sin mutación): Radar_DrawBlip (posición del rival, recorte a 5120, color por altura) y el
encadenado de los pares; g_Paused.
Mutaciones: akr1 (negro), akr2 (primera mitad), akr3 (segunda mitad).
Veredicto: **OK** (el anillo; el radar en sí, presentación no comparada).

## ObjDef_InitFromTSP (tsp.c:327) — `t9_partida::obj_def_init_from_tsp`

Ramas C: tsp NULL → 0 [trivial]; tablas a punteros, TexAnim_Register; bucle de nodos: interior (tres hijos a puntero,
negativo → ninguno, mayor desplazamiento) [no trivial] u hoja (child[0] a sus caras, nodo corto) [no trivial];
Zone_Register falla → 0 [trivial].
Prueba: vuelve 1, numVerts y numNormals de después.
Recuento: 144 llamadas (4 por carpeta en 36), las 144 con vuelta 1; tsp NULL y Zone_Register fallido: 0 (triviales).
El árbol de nodos (interior/hoja, hijos negativos), tspColors y las texturas animadas no se comparan (los `mem` de la
llamada traen las escrituras de los hijos, cortadas a 300 líneas).
Efectos delegados: TexAnim_Register, Zone_Register → no comparados.
Mutaciones: akt1 (hijos de los interiores), akt2 (caras de la hoja), akt3 (numNormals). Se espera que akt1 y akt2
sobrevivan.
Veredicto: **EFECTO-NO-COMPARADO** (el árbol de nodos en las 144 llamadas).

## Compartment_LoadNow (tsp.c:455) — `t9_partida::compartment_load_now`

Ramas C: ObjDef_InitFromTSP == 0 → printf [trivial].
Prueba: la ruta del archivo frente a `ruta_compartimento`.
Recuento: 56 llamadas (14 carpetas), todas con la ruta comparada; el fallo, 0 (trivial).
Efectos delegados: ObjDef_InitFromTSP (numVerts/numNormals comparados en su prueba), InitRenderObject (presentación,
no comparado).
Mutaciones: akl1.
Veredicto: **OK**.

---

## Resumen G4

- OK (8): Player_CenterCrosshair, PlayerAxis, PlayerAxisWithFlag, PlayerPitch, PlayerPitchCenter, inl_Rival,
  Radar_Draw, Compartment_LoadNow.
- POBRE-RAMA (5): PlayerAxisWith, PlayerScaleAim, PlayerScale, Player_Control (también efecto), Player_AddKills.
- EFECTO-NO-COMPARADO (3): Player_UpdateAim (también ON_ENEMY de los modos 0/1), Player_HolsterWeapon,
  ObjDef_InitFromTSP.
