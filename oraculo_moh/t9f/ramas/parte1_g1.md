# Barrido de ramas, parte 1, grupo G1 (18 funciones)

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
