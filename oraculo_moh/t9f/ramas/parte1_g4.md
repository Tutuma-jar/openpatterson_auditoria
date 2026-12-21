# Barrido de ramas, parte 1, grupo G4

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
