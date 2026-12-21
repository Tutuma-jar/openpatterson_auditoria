# T9: compara y arregla M08 y M09 (LEVEL2P), séptima ronda tras la sexta T9R

Las rondas anteriores están en `T9_1.md` a `T9_6.md`, y sus revisiones en `T9R_1.md` a `T9R_5.md` y `T9R.md`. La
sexta revisión dio SE REHACE con tres errores (E1-E3): partes de funciones «igual» con datos del nativo sin comparar
(11 mutaciones), ramas dadas por «no corre» que sí corren (9 mutaciones y 2 suyas) y `Player_DrawScope`, que no es
«sin ejecutar». Esta ronda corrige los tres, y al comparar lo que faltaba salen **dos fallos del port, arreglados**: el
retroceso del cohete sin la escala de su modelo y la granada colocada con el rayo al revés.

Hay 13 commits locales en `main`, de `f96255b` a `e4d6724`, sobre `014f3cd`. Sin atribución y sin push. Los datos
nuevos del nativo están en `oraculo_moh\vectores_t9` (apartado «Lo que añadió el sexto REHAZ de T9 (t9g)» de su
`LEEME.md`): 8 ventanas de pasos nuevas y los `jugadores.txt` de `modos_12_1..5` con el zum y su meta. Los guiones y registros de
trabajo están en `oraculo_moh\t9g`.

- **E1:** las 11 partes se comparan ahora con el código del port frente a los datos del nativo, y sus 11 mutaciones
  fallan con esos datos. `LoadExtraObjDefs` pierde la nota «Sin comparar» (age1 y agj2 mueren). Al buscar el dato de
  cada viva salieron cuatro más sin comparar, ya comparadas: el stick de andar como cabeceo (akw1), el stick en
  PlayerAxis (aka2), la meta del zum (ajc9) y la posición de la granada, que un `eprintln!` dejaba pasar (r7g).
- **E2:** las 9 ramas y r6s3 y r6s4 fallan con datos del nativo menos dos. **aku5** corre pero no tiene nada que marcar
  (el otro jugador nunca está en la mira con el zum). **ajk4** no tiene dato del nativo: el muerto solo cuenta cuando
  resuelve el jugador 1, y en las dos ventanas nuevas de `mata2_12_2` siempre está más lejos que el umbral. La mata
  `sim`, y la fila lo dice. `player_select_weapon` compara vars[16], zoom, flags, weapon, fireDelay y switching.
- **E3:** `Player_DrawScope` pasa a P, con sus 98 llamadas y la diferencia del port apuntada.
- **Dos arreglos del port**, cada uno con una prueba que falla sin él: el retroceso del cohete y la colocación de la
  granada.
- **Mutaciones:** las 340, con las cuatro t9 y `sim`, y las vivas repetidas a la HEAD final. Quedan 277 que fallan con
  datos del nativo, 12 solo por `sim` y 51 vivas, cada una con su razón medida en `oraculo_moh`.
- **CSV:** 19 filas T9 al día, el veredicto de T9 vacío y `comprobar_funciones.py` OK.
- **Verificación** completa a `e4d6724`: todo 0. Cada uno de los 13 commits pasa solo.

## Commits de esta ronda, en orden

| commit | título | qué |
|---|---|---|
| f96255b | sim: Saca trozos del jugador, las armas y la partida para compararlos | funciones públicas para que las pruebas corran el código del port en vez de rehacerlo; no cambia nada (con la escala 0x1_0000, `retrasar` da lo de antes) |
| d23a5e0 | game: El retroceso del cohete lleva la escala de su modelo | arreglo 1 |
| 4f999da | sim: La granada se coloca trazando desde atrás hacia la mano, como el C | arreglo 2, con las tres trazas de regresión que cambia |
| 20e8da9 | oraculo: Compara el retroceso, la granada, la caída y el empujón en T9 | E1 y E2 en `t9_partida` |
| 5545dcf | oraculo: Compara la voz de enfundar, el cabeceo con andar y los muertos | E1 y E2 en `t9_jugador` |
| 911e2e7 | oraculo: Compara el zum, la mira y lo que deja Player_SelectWeapon | E2 en `t9_level2p` |
| dd4766a | oraculo: Powerups_Update cierra el paso del jugador como el port | E2 en `t9_recogibles` |
| d8acdfc | oraculo: player_throw_grenade_colocar exige la posición del nativo | quita un `eprintln!` de depuración que dejaba vivir a r7g |
| 1b01b4d | oraculo: Compara la meta del zum en la partida a dos | ajc9 (`zoomGoal`) |
| c240df3 | sim: Saca el cabeceo del stick de andar para compararlo | `Jugador::cabeceo_del_andar`; no cambia nada |
| 77622b4 | oraculo: Compara el signo del stick de andar como cabeceo | akw1 |
| 432f471 | sim: Separa la lectura del eje de su paso para compararla | `EjeDigital::lectura`; el mismo cálculo |
| e4d6724 | oraculo: Compara el signo del stick fuera de la zona muerta en PlayerAxis | aka2 |

### Lo que saca f96255b (todo «Pública para las pruebas del oráculo»)

- `sim::Mundo::volver` (partida.rs): lo que hace la partida con el que vuelve (`SucesoJugador::Vuelve`): reinicia sus
  potenciadores, quita la burla al rival y, en el mapa de partida, elige el punto de salida. `Mundo::paso` lo llama.
- `sim::Mundo::cerrar_paso_jugador` (partida.rs): el final del paso de cada jugador (el sonido del salto con AIR,
  `Powerups_Update` y la cuenta del anuncio).
- `sim::mundo::sonidos_guardar_recargar`: las voces de guardar y de recargar el arma.
- `sim::proyectil::{colocar_granada, retrasar, a_la_mira, MODELO_COHETE}`: la colocación de la granada, el retroceso
  `WEAPON_PULL_BACK` (con `DefArma::escala_disparo`), el disparo a la mira de los modos de tiro libre y el modelo del
  cohete (que `app` también usa).
- `sim::armas::Armas::{retroceder, gatillo_granada}`: el retroceso y la carga de la granada de `Armas::antes`.
- `sim::jugador::{cabeceo_con_andar, muestra_caida, Jugador::empujon, Jugador::choca}`: el stick de andar como cabeceo,
  la muestra de la caída, el empujón del paso y si el jugador choca con el otro.
- `Mundo::choques` usa `Jugador::choca`.

## E1. Las 11 partes con datos del nativo que no se comparaban

Cada parte se compara ahora con el código del port (la función que saca `f96255b`, `c240df3` o `432f471`) frente a los
datos del nativo, y su mutación falla con ellos. En la tabla, «muere» es la primera prueba que falla y su mensaje
(`t9g\mutc\<id>.log`, o `mutv*` si se repitió a la HEAD final).

| id | parte | prueba que la compara | muere |
|---|---|---|---|
| agj1 | el retroceso `WEAPON_PULL_BACK` del cohete (Projectile_Create) | `t9_partida::projectile_create_retroceso`: la posición retrocedida de los 7 cohetes, exacta | azar_12_3 llamada 59, paso 1432 |
| ahb7 | la muestra de la caída (PlayerBody_UpdateDead) | `t9_partida::player_body_update_dead_caida`: `muestra_caida` con la semilla del nativo frente a la voz que suena (ventanas `caida_*`) | caida_12_2_1418 paso 1418 |
| ahn2 | el punto de salida de la vida nueva (Player_NewLife) | `t9_partida::player_respawn`, por `Mundo::volver` | azar_12_1 llamada 3, paso 2524: pos |
| ahw1 | los potenciadores al volver (Player_Respawn) | `t9_partida::player_respawn`, por `Mundo::volver` | mata2_12_2 llamada 1, paso 1713 |
| ahu3 | la burla del rival al volver (Player_UpdateDead) | `t9_partida::player_respawn`: `PL_CAN_TAUNT` del rival, buscado por su puntero de `Player_Init` (10 que se la quitan) | cambio_12_2 llamada 1, paso 1661 |
| akt1 | los hijos de cada nodo del árbol (ObjDef_InitFromTSP) | `t9_partida::obj_def_init_from_tsp`: los hijos frente a la mem de la llamada (32461) | apuntar_level2p_12_1 llamada 1: el hijo 0 |
| akw3 | el stick de andar como cabeceo según el modo (PlayerAxisWithFlag) | `t9_jugador::player_axis_with_flag`: `cabeceo_con_andar`; si no lo lee, *v a 0 (26 llamadas) | las 26 llamadas sin leer |
| ajn6 | el disparo a la mira de los modos de tiro libre (Player_Fire) | `t9_partida::projectile_create_a_la_mira`: `a_la_mira` frente a alt y noCollide (2498 llamadas) | apuntar_level2p_12_1 llamada 33, paso 806 |
| akh2 | la voz de enfundar (Player_HolsterWeapon) | `t9_jugador::player_holster_weapon`: la voz del bit nuevo de `g_KeyOnMask` (126 de 145 con la muestra escrita) | apuntar_level2p_12_1 llamada 1, paso 744 |
| ajm4 | dónde se coloca la granada (Player_ThrowGrenade) | `t9_partida::player_throw_grenade_colocar`: pos y prevPos de las 15 granadas, exactas | azar_12_1 llamada 294, paso 2413: pos.y |
| ajc11 | la carga de la granada, throwCharge (Player_Update) | `t9_partida::player_update_retroceso_y_carga`: `Armas::gatillo_granada` paso a paso (795 pasos con la carga subiendo) | azar_12_1 paso 2364 |

`LoadExtraObjDefs` pierde la nota «Sin comparar»: age1 y agj2 mueren en `t9_level2p::partida_dos_jugadores`
(centro_12_1 paso 36, ctl.pitch; dig_12_1 paso 147, health).

Otras partes que salieron al buscar el dato de cada mutación viva:

- **PlayerAxisWith (akw1):** la prueba saltaba las llamadas con el stick de andar. `c240df3` saca
  `Jugador::cabeceo_del_andar` y `77622b4` compara su signo con *v cuando el original lo lee (level2p_12_1, paso 308);
  la magnitud es la curva del mando, divergencia declarada. Se quita la nota desfasada «El port no tiene el respaldo».
- **PlayerAxis (aka2):** con stick no se comparaba nada. `432f471` separa `EjeDigital::lectura` del paso del eje (el
  mismo cálculo) y `e4d6724` compara el signo cuando el original no da 0, fuera de la zona muerta de la curva: 4 de 19
  llamadas con stick. aka2 falla en azar_12_5, paso 969.
- **Player_Update (ajc9):** el zum nunca llega a su meta en los datos (como mucho 1024 en las 85 trazas), así que
  comparar el zum no veía la meta. `1b01b4d` compara `armas.zoom_meta` con `ctl.zoomGoal` (1003 pasos de los
  `jugadores.txt` de modos_12_1..5, regenerados con `zoomGoal`). ajc9 falla en modos_12_2, paso 57.
- **Player_ThrowGrenade (r7g):** un `eprintln!` de depuración dejaba pasar la diferencia de la posición; `d8acdfc` la
  exige (falla sin el arreglo 2: azar_12_2 llamada 139, paso 3199, pos.x).

## E2. Las ramas dadas por «no corre» que sí corren

| id | rama | prueba | muere |
|---|---|---|---|
| ajc12 | el retroceso del paso (recoil, recoilAdd) | `t9_partida::player_update_retroceso_y_carga` (14513 pasos con retroceso) | azar_12_1 paso 886: recoil |
| ajc14 | los potenciadores al final del paso del jugador | `t9_recogibles::powerups_update`, por `Mundo::cerrar_paso_jugador` | expira_12_2_1292 llamada 9, paso 1292 |
| ajc6 | el empujón de pie | `t9_partida::player_update_empujon` (`Jugador::empujon`: 8 empujones, 1847 pasos de pie) | empujon_12_2_553 paso 555: move |
| ajc7 | el empujón agachado | `t9_partida::player_update_empujon` (4 pasos agachado) | caduca_12_1_301 paso 2455: knockFrames |
| ajc9 | la meta del zum | `t9_level2p::partida_dos_jugadores` (`zoomGoal`, `1b01b4d`) | modos_12_2 paso 57 |
| aku5 | PL_ON_ENEMY con el zum | `t9_level2p::partida_dos_jugadores` compara PL_ON_ENEMY en los 98 pasos con zum | **vive**: no hay nada que marcar con el zum (el otro jugador a 1° y 3471 de la mira, PL_ON_ENEMY 0 antes del zum: `t9g\aku5.py`) |
| ajo2 | lo que deja Player_SelectWeapon | `t9_level2p::player_select_weapon`: vars[16], vars[17], zoom, weapon, fireDelay, switching y PL_SCOPE, PL_SMOOTH_ZOOM y PL_AIMING (547 llamadas) | apuntar_level2p_12_1 llamada 1, paso 0: obj.vars[16] |
| ahm1 | el empuje por encima del tope (inl_MinOf con a > b) | `t9_jugador::player_on_touch` en `toque_12_4_6665` | toque_12_4_6665 llamada 12, paso 6665: obj.move |
| ajk4 | los muertos no chocan | `t9_jugador::player_on_touch` (80 llamadas con un muerto) | **solo `sim`** (`objetos::tests::un_jugador_muerto_no_aparta`), ver abajo |
| r6s3, r6s4 | el zum de la mira | `t9_level2p::partida_dos_jugadores` y `player_select_weapon` | modos_12_2 paso 123: ctl.zoom |

**ajk4, por qué no se puede con datos del nativo.** El chequeo `!(obj->flags & OBJ_DEAD) && !(other->flags & OBJ_DEAD)`
solo lo hace el jugador 1 (`obj != g_pPlayerObj2`). Saqué dos ventanas nuevas de `mata2_12_2` con un muerto pegado al
otro: `toque_12_2_1663` (pasos 1658-1670: el muerto es el jugador 1, a 16-169, pero la llamada es la del 2, que sale
antes) y `toque_12_2_4657` (pasos 4655-4715: el muerto es el 2 y resuelve el 1). En las 56 llamadas de la segunda están
a 307 o más por `inl_ApproxLen2`, y el umbral es 300 (0x012C0000): con o sin el chequeo, no se separan. En los 536
pasos de los 52 `jugadores.txt` de `oraculo_moh` con el 2 muerto y el 1 vivo, los tres más cerca dan 275, 276 y 282 al
final del paso, pero en las llamadas de ese paso ya pasan de 300 (`t9g\ajk4.py`, `t9g\ajk4_tr.py`). La mutación la
mata `sim::objetos::tests::un_jugador_muerto_no_aparta`; la fila lo dice en sus notas.

`player_select_weapon` compara ahora todo lo que pedía la revisión (vars[16], zoom, flags, weapon, fireDelay y
switching).

## E3. Player_DrawScope

`t9g\sin_ejecutar.txt` (`t9r6\sin_ejecutar.py`, el guion de la revisión, sobre las 301 coberturas de `oraculo_moh` sin
worktrees ni targets; 295 de LEVEL2P): `Player_DrawScope` tiene 98 llamadas (52 en `t9b\modos\modos_12_2`, primera en
el paso 57; 46 en `modos_12_3`, paso 60). La fila deja de ser «sin ejecutar»: queda P, como las demás de dibujo de T9,
con su ejecución y la diferencia del port en la excepción y en las notas: «el port no dibuja los dos rectángulos ni la
cruz central de media pantalla» (`crates/app/src/hud.rs`, `mascara_mira`). Las otras 32 «sin ejecutar» siguen sin
ninguna llamada en las 295 coberturas LEVEL2P.

## Los dos arreglos del port

**1. El retroceso del cohete lleva la escala de su modelo (`d23a5e0`).** `WEAPON_PULL_BACK` retrasa el punto de
salida multiplicando por la escala del modelo del proyectil (`ObjDef 0x9EED43D5`, `scale[2]`); el port usaba 1.
`escenario.rs` toma ahora `bsd.obj_def(MODELO_COHETE).scale[2]`. Sin el arreglo falla
`t9_partida::projectile_create_retroceso` (los 7 cohetes, empezando por azar_12_3 llamada 59, paso 1432).

**2. La granada se coloca trazando desde atrás hacia la mano (`4f999da`).** `World_TraceLine(&grenade->pos, &pos)` va
del punto de atrás a la mano (player.c:2347 en LEVEL2P, 1603 en LEVEL); el port trazaba al revés, y en azar_12_2 paso
3199 el rayo da en un triángulo que mira hacia atrás. Sin el arreglo falla `t9_partida::player_throw_grenade_colocar`
(azar_12_2 llamada 139, paso 3199, pos.x). Cambia tres trazas de regresión (`combate_1_1`, `combate_dos_jugadores_1_1`
y `piloto_dos_jugadores_1_1`), regeneradas en el mismo commit según el README de `grabaciones`; sin el arreglo las 20
grabaciones pasaban, con él cambian esas tres, y regeneradas son 20 de 20 iguales. Las de antes están en
`t9g\trazas_antes`.

## Mutaciones

`t9g\mut.py` aplica las 340 mutaciones de la tanda (las de `t9f\ramas\mut1-3.py`, las `r6*` y `r7*` de la revisión y
las de esta ronda), cada una en un worktree (`worktrees\T9G_mut`, `_mutb`, `_mutc`), y corre sus pruebas y después
**todas** las demás: las cuatro t9 y `sim` (`-p sim`, con sus pruebas unitarias). Para en la primera que falla. Las que
vivían o solo morían por `sim`, y las de los commits de después (r7g, ajc9, akw1, ajm4, aka2), se repitieron a la HEAD
final, `e4d6724` (`t9g\mutv1..3`). `t9g\tabla.py` hace la tabla con el último resultado de cada una.

**Resultado: 277 FALLA con datos del nativo, 12 solo por `sim` y 51 PASA**, todas con su razón medida: «no corre» (la
condición no se da en ningún dato LEVEL2P de `oraculo_moh`), «corre, pero da lo mismo con los datos» (ajo1, ahe1),
«equivalente con cualquier dato» (akt3, m3e, agv1), «sin dato del nativo» (akt2) o, en aku5, nada que marcar. Para cada
viva y cada «solo sim» se buscó su dato en todas las carpetas de `oraculo_moh`: las razones vienen de
`t9r6\agente2\informe.md` (la búsqueda de la revisión, todas «sí») o de los guiones de esta ronda (`t9g\aku5.py`,
`ajk4.py`, `ajk4_tr.py`, `pwr.py`, `akk1.py`, `akk1_tr.py`, `bgr7.py`, `r6xo.py`), recogidas en `t9g\razones.py`. Las
mutaciones que viven no son partes de filas «igual» o «arreglado» con datos sin comparar: o la rama no corre, o corre y
da lo mismo.

| función | id | cambio | resultado | por qué |
|---|---|---|---|---|
| 63ee0eb | e0m | el desvío solo en el modo 1 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Announce B1 | ban1 | con inList, 11 por potenciador en vez de 10 | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B1/B2 | ban2 | inList al reves | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B3 | ban3 | sin voz aunque announceSnd >= 0 | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B4 | ban4 | tono de las clases 0-2 0x10001 | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B5 | ban5 | tono de los potenciadores 0x8001 | FALLA | falla `t9_recogibles::powerup_announce` |
| Arreglo t9g | r7c | el retroceso del cohete sin la escala de su modelo | FALLA | falla `t9_partida::projectile_create_retroceso` |
| Arreglo t9g | r7g | la granada traza de la mano hacia atrás | FALLA | falla `t9_partida::player_throw_grenade_colocar` |
| CanTake B1 | bct2 | el vivo no puede coger | FALLA | falla `t9_recogibles::powerup_can_take` |
| CanTake B2 | bct1 | el muerto tambien puede coger | FALLA | falla `t9_recogibles::powerup_can_take`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_swap_ammo` |
| Compartment_LoadNow | akl1 | el archivo del compartimento siguiente | FALLA | falla `t9_partida::load_extra_obj_defs`, `t9_partida::match_show_results`, `t9_partida::decals_reset`, `t9_partida::obj_def_init_from_tsp`, `t9_partida::player_add_kills`, `t9_partida::compartment_load_now`, `t9_partida::obj_hurt`, `t9_partida::inl_setup_player`, `t9_partida::inl_reset_player`, `t9_partida::player_drop_powerup`, `t9_partida::player_new_life`, `t9_partida::player_pick_spawn_point`, `t9_partida::player_reset`, `t9_partida::player_start_death`, `t9_partida::player_respawn`, `t9_partida::player_update_dead`, `t9_partida::player_fire`, `t9_partida::player_on_damage`, `t9_partida::reset_level_stats`, `t9_partida::sound_queue_update`, `t9_partida::projectile_create`, `t9_partida::projectile_create_a_la_mira`, `t9_partida::projectile_create_retroceso`, `t9_partida::player_update_empujon`, `t9_partida::player_update_retroceso_y_carga`, `t9_partida::inl_ladder_check`, `t9_partida::player_throw_grenade_colocar`, `t9_partida::player_on_damage_herida` |
| CtlAxisSetStick | agc6 | el esquema 1 con el cabeceo y el giro cambiados de stick; esperado mata (efectos 0 y 1) | FALLA | falla `t9_recogibles::ctl_axis_set_stick` |
| CtlLoadSchemeAltered efecto 1 | agc3 | el cabeceo sin invertir (flip false); esperado mata (mata2_12_5 paso 2905) | FALLA | falla `t9_recogibles::ctl_axis_set_stick`, `t9_recogibles::ctl_digital_set_buttons` |
| CtlLoadSchemeAltered efecto 2 | agc1 | lateral con el eje 3 da L1/R1 en vez de arriba/abajo; esperado vive (strafeAxis 3 en 0 de 2 barajados) | PASA | no corre en ningún dato LEVEL2P: efecto 2 (POWER_RANDOM) con strafeAxis 3: 2 llamadas con efecto 2: partb_recoger_12_2@1417 y pausa_12_5_2075@2075, ambas strafeAxis 2. Las otras 2 llamadas sin vectores (expira_12_2_1292@1237) son un REV (nombre «REV» en la traza): efecto 1 (t9r6/agente2, «sí») |
| CtlLoadSchemeAltered efecto 2 | agc2 | lateral con los ejes 0/1 da izquierda/derecha en vez de L1/R1; esperado vive (strafeAxis 0/1 en 0 de 2) | PASA | no corre en ningún dato LEVEL2P: efecto 2 con strafeAxis 0/1: ídem: 0 (t9r6/agente2, «sí») |
| CtlLoadSchemeAltered efecto 2 | agc4 | la cruceta de los ejes verticales/horizontales al revés; esperado mata | FALLA | falla `t9_recogibles::ctl_digital_set_buttons` |
| CtlLoadSchemeAltered efecto 2 | agc5 | el cabeceo puede repetir el eje lateral; esperado mata si alguna semilla repite (sticks y semilla de después) | FALLA | falla `t9_recogibles::ctl_load_scheme_altered`, `t9_recogibles::ctl_digital_set_buttons`, `t9_recogibles::ctl_axis_set_stick`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| DropPowerup | bdp8 | hPlayer del recogible es el que muere | FALLA | falla `t9_partida::player_drop_powerup` |
| DropPowerup B1 | bdp1 | rand() & 0x0F en vez de & 0x1F | FALLA | falla `t9_partida::player_drop_powerup` |
| DropPowerup B2 | bdp2 | sin truco suelta otra clase | FALLA | falla `t9_partida::player_drop_powerup`, `t9_partida::player_start_death` |
| DropPowerup B3 | bdp3 | el dueno no alterna | FALLA | falla `t9_partida::player_drop_powerup`, `t9_partida::player_start_death` |
| DropPowerup B4 | bdp4 | el primer dueno es el que muere | FALLA | falla `t9_partida::player_drop_powerup`, `t9_partida::player_start_death` |
| DropPowerup B5 | bdp5 | el modelo del otro dueno | FALLA | falla `t9_partida::player_drop_powerup` |
| DropPowerup B6 | bdp6 | la municion del DropCtl + 1 (ammo + clip) | FALLA | falla `t9_partida::player_drop_powerup` |
| DropPowerup B7/B8 | bdp7 | las ranuras vacias con 1 de municion | PASA | no corre en ningún dato LEVEL2P: menos de 4 armas en la partida (cola `repeat`): g_SlotCount = 4 en todas las trazas. Solo hay 5 juegos de armas, todos de 4 (t9r6/agente2, «sí») |
| E1 | pwd | Powerups_Update descuenta 2 | FALLA | falla `t9_recogibles::powerups_update` |
| E1 | pwr | Powerups_Update con remove | FALLA (solo sim) | la mata solo `sim::partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco`, sin datos del nativo: no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, t9g/pwr.py), y con dos el orden de quitarlos da lo mismo |
| E1 | pwt | Powerups_Update sin flag | FALLA | falla `t9_recogibles::powerups_update` |
| E1 mía | r6pd | Powerups_Pause deja el tiempo en -t-1 | FALLA | falla `t9_partida::player_start_death`, `t9_partida::powerups_pause` |
| E1 mía | r6pr | Player_StartDeath pausa al que muere y no al rival | FALLA | falla `t9_partida::player_start_death` |
| E1 propia | pwe | Powerups_Update no llama a Powerup_Expire | FALLA | falla `t9_recogibles::powerups_update` |
| E1 propia | pwk | el que pasa al hueco no se mira en la misma vuelta (sin i--) | FALLA (solo sim) | la mata solo `sim::partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco`, sin datos del nativo: no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, t9g/pwr.py) |
| E1 propia | pwp | con flag también descuenta y quita los pausados | FALLA | falla `t9_partida::player_respawn`, `t9_partida::player_reset` |
| E1 propia | pwz | se acaba al llegar a 1 | FALLA | falla `t9_recogibles::powerups_update` |
| E2 | hgj | danar_jugador pasa g.pos y no g.previo | FALLA | falla `t9_partida::player_on_damage_herida` |
| E2 | hgm | entre jugadores, previo = pos de ahora del atacante | FALLA | falla `t9_partida::player_on_damage_herida` |
| E2 mía | r6da | AIR dura 0x4AF | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_air` |
| E2 mía | r6dd | DAMAGE_DOWN dura 0x4B1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 mía | r6dm | DAMAGE_DOWN va al dueño (no es malo) | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 mía | r6dp | DAMAGE_DOWN con el parámetro + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 propia | hge | con explosión, danar_jugador no llama a sumar_herida | FALLA | falla `t9_partida::player_on_damage_herida` |
| E2 propia | hgv | entre jugadores, previo = dónde estaba la víctima al empezar el paso | FALLA | falla `t9_partida::player_on_damage_herida` |
| E3 mía | r6xa | al acabarse RANDOM no vuelven los mandos (REVERSE sí) | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| E3 mía | r6xo | FORCE se apaga aunque el otro lo tenga | PASA | no corre: los dos nunca tienen el empujón a la vez (0 líneas de 7206 con alguien con él en las 94 trazas LEVEL2P, t9g/r6xo.py); el único Powerup_Expire del empujón (mata2_12_2 paso 2913) lo apaga, 4 -> 0 |
| E3 mía | r6xr | al acabarse REVERSE no vuelven los mandos (RANDOM sí) | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| E3 mía | r6xs | Powerups_Update solo llama a Powerup_Expire con flag | FALLA | falla `t9_recogibles::powerups_update` |
| E4 de T9R3 | e1c | girando sin el modo 1 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Expire B1 | bex1 | REVERSE/RANDOM no devuelven los mandos | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| Expire B2 | bex2 | FORCE solo deja g_PushDir a 1 | FALLA | falla `t9_recogibles::powerup_expire` |
| Expire B3 | bex3 | FORCE no mira si el otro tiene FORCE | PASA | no corre en ningún dato LEVEL2P: FORCE que acaba mientras el otro tiene AIR y no FORCE: 2 finales de FORCE (mata2_12_2@2913 p0), con el otro sin ningún potenciador (t9r6/agente2, «sí») |
| Grant B1 | bgr1 | los buenos van al rival | FALLA | falla `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_ricochet` |
| Grant B1/B2 | bgr16 | el dueno es el que lo toca y no hPlayer | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse` |
| Grant B2 | bgr2 | los malos van al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_reverse` |
| Grant B3 | bgr3 | el de una clase que ya tiene va a una ranura nueva | PASA | no corre en ningún dato LEVEL2P: renovar una clase que ya tiene: 20 de 20 llamadas con vectores, 0 renovaciones. En la traza, 0 renovaciones (t9r6/agente2, «sí») |
| Grant B4 | bgr4 | el nuevo entra el primero en vez de al final | FALLA | falla `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| Grant B5 | bgr5 | NULL ya con 2 ocupadas | FALLA (solo sim) | la mata solo `sim::partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro`, sin datos del nativo: no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, t9g/pwr.py), así que ninguno de clase nueva llega con dos ocupadas |
| Grant B6 | bgr6 | con uno muerto no empieza en pausa | FALLA | falla `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_ricochet` |
| Grant B6' | bgr7 | con los dos vivos empieza en pausa | FALLA (solo sim) | la mata solo `sim::partida::tests::con_el_rival_muerto_se_pausan,partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro`, sin datos del nativo: no corre: ningún potenciador se da con los dos vivos (lo suelta el que muere y se coge antes de que vuelva); los 15 tiempos que escriben los Powerup_Grant de oraculo_moh son negativos, y en las 94 trazas LEVEL2P ningún powerups[i].time pasa a 600, 1200 o 1800 en positivo salvo por la cuenta atrás o al quitar la pausa (t9g/bgr7.py) |
| Grant DAMAGE_DOWN | bgr10 | damageDownShift + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| Grant DAMAGE_UP | bgr9 | damageUpShift + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_grant` |
| Grant FIRE_RATE | bgr8 | fireShift + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_grant` |
| Grant FORCE | bgr14 | SetPushDir((rand() & 3) + 3) | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_force` |
| Grant RANDOM | bgr13 | mandos al reves sin rand | FALLA | falla `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| Grant RANDOM | bgr15 | gasta el rand de los mandos al azar pero deja los mandos al reves | FALLA | falla `t9_recogibles::powerup_grant` |
| Grant REVERSE | bgr12 | CtlLoadSchemeAltered(1) deja los mandos normales | FALLA | falla `t9_recogibles::powerup_grant` |
| Grant SLOW | bgr11 | slowShift + 1 | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_slow` |
| InitAchilles | biac1 | dura 0x4B1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitAmmo B1 | bia1 | el arma de u.ammo es la siguiente | FALLA | falla `t9_level2p::recogibles_de_la_escena` |
| InitAmmo B1 | bia2 | u.ammo.count + 1 | FALLA | falla `t9_recogibles::powerup_init_ammo`, `t9_recogibles::powerup_on_touch_ammo` |
| InitAmmo B1 life=-1 | bia4 | la municion caduca (vida 900) | FALLA | falla `t9_recogibles::pickup_create` |
| InitAmmo B2 | bia3 | la municion de un arma que no esta tambien se crea | PASA | no corre en ningún dato LEVEL2P: munición de un arma que no está en la partida (life 0): 0 en 427 llamadas con vectores. Las corridas sin vectores usan los mismos juegos de armas (escenario 0–5, armas 0) (t9r6/agente2, «sí») |
| InitBlink | bibl1 | dura 0x4B0 en vez de 0x708 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitDamageUp | bidu1 | dura 0x4B1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitFireRate | bif1 | dura 0x4B1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitForce | bifo1 | dura 0x4B1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitFreeze | bifz1 | dura 0x4B0 en vez de 0x258 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitHealth B1 | bih1 | 0x200000 >> (9 - param) | FALLA | falla `t9_level2p::powerup_init_health` |
| InitHealth life=-1 | bih2 | la salud caduca (vida 900) | FALLA | falla `t9_recogibles::pickup_create` |
| InitRandom | birn1 | dura 0x4B0 en vez de 0x258 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitReverse | birv1 | dura 0x4B0 en vez de 0x258 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitRicochet | biri1 | dura 0x4B0 en vez de 0x708 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitSlow | bisl1 | dura 0x4B1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitSwapAmmo | bisw1 | el cambio de municion dura 1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| InitWeaponAmmo B1 | biw1 | g_Weapons[w].ammo + 1 | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Init{FireRate,DamageUp,Slow,Force} | bip1 | u.fx.param + 1 | FALLA | falla `t9_level2p::powerup_init_potenciadores` |
| LoadExtraObjDefs | age1 | las animaciones de las ObjDef añadidas sin correr el índice; esperado vive en load_extra_obj_defs (solo compara la ruta) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| LoadExtraObjDefs | m3f | el .BSD con una ObjDef menos | FALLA | falla `t9_partida::load_extra_obj_defs`, `t9_partida::player_start_death`, `t9_partida::player_update_dead` |
| Match_CharacterName | agw2 | los dos jugadores con el nombre del personaje 0; esperado vive (la prueba indexa la tabla ella misma; app no entra en ninguna prueba) | FALLA | falla `t9_jugador::match_character_name` |
| Match_CharacterName | m3a | el personaje del otro jugador (nombre_personaje) | FALLA | falla `t9_jugador::match_character_name` |
| Match_ReadLimits | ahq1 | el limite de tiempo de la opcion siguiente (g_TimeLimits[g_MultLimit]) | FALLA | falla `t9_level2p::match_read_limits` |
| Match_ReadLimits | ahq2 | sin opcion (rama del port), 3600 pasos en vez de sin limite | PASA | no corre en ningún dato LEVEL2P: sin opción de límite (k ≥ 8): límites (−1, 3600) en todas las trazas; la rama no existe en C (t9r6/agente2, «sí») |
| Match_ShowResults | aho1 | gana el jugador 1, el locutor dice las voces al reves | PASA | no corre en ningún dato LEVEL2P: gana el jugador 1 (bajas(0) > bajas(1)): 45 finales de partida en las trazas: 13 gana el jugador 2, 32 empates, 0 gana el 1 (las 11 corridas sin vectores de MSR tienen traza y están contadas) (t9r6/agente2, «sí») |
| Match_ShowResults | aho2 | gana el jugador 2, el locutor dice las voces al reves | FALLA | falla `t9_partida::match_show_results` |
| Match_WeaponSet | agw1 | el juego de armas siempre el 0 al cargar; esperado: match_weapon_set vive (compara la grabación con la vuelta), load_extra_obj_defs mata (modos_12_2..4) | FALLA | falla `t9_jugador::player_holster_weapon`, `t9_jugador::player_throw_grenade`, `t9_jugador::player_use_weapon` |
| Muestra | ppn | Powerups_Pause no hace nada | FALLA | falla `t9_partida::player_start_death`, `t9_partida::powerups_pause` |
| Muestra | pps | Powerups_Pause pone el tiempo a 0 en vez de negarlo | FALLA | falla `t9_partida::player_start_death`, `t9_partida::powerups_pause` |
| ObjDef_InitFromTSP | akt1 | los hijos de los nodos interiores en orden inverso | FALLA | falla `t9_partida::obj_def_init_from_tsp` |
| ObjDef_InitFromTSP | akt2 | una hoja con una cara menos (child[0] de la hoja a sus caras) | PASA | sin dato del nativo: el nativo no escribe numFaces de las hojas; la mata crates/assets/tests/disco.rs, sin el nativo |
| ObjDef_InitFromTSP | akt3 | una normal menos (numNormals) | PASA | equivalente con cualquier dato: numNormals ≠ 0: los 220 .TSP del disco (ISO leído entero, `tsp_disco.py`) tienen numNormals = 0, y `saturating_sub(1)` de 0 da 0: equivalente con cualquier dato del juego (t9r6/agente2, «sí (universal)») |
| Obj_ApproxDistXZ | agd1 | resta la mitad del mayor; esperado mata | FALLA | falla `t9_level2p::obj_approx_dist_xz` |
| Obj_ApproxDistXZ | agd2 | dx sin valor absoluto; esperado mata (dx<0 en 5342) | FALLA | falla `t9_level2p::obj_approx_dist_xz` |
| Obj_Hurt | agh1 | sin POWER_DAMAGE_UP; esperado vive (0 de 256 llamadas con causante con DAMAGE_UP) | PASA | no corre en ningún dato LEVEL2P: causante con DAMAGE_UP: 0 de 249 llamadas con vectores. En las 5 corridas sin vectores (dig_12_1/2/4/5, pila_12_5s7: 73 pasos con Obj_Hurt), ningún jugador lleva DAMAGE_UP/DOWN en esos pasos. Los 2 heridos con potenciador propio (herida_12_2_943 @943 y @1066) los causa el jugador 2, que no lo lleva (t9r6/agente2, «sí») |
| Obj_Hurt | agh2 | POWER_DAMAGE_DOWN un bit de más; esperado vive (0 de 256) | PASA | no corre en ningún dato LEVEL2P: causante con DAMAGE_DOWN: ídem: 0 (t9r6/agente2, «sí») |
| Obj_Hurt | agh3 | invulnFrames > 1 en vez de > 0; esperado vive (invulnFrames > 0 en 0 de 256) | PASA | no corre en ningún dato LEVEL2P: invulnFrames > 0: 0 en las trazas y en los vectores (t9r6/agente2, «sí») |
| Obj_Hurt | agh4 | la salud no se queda en 0 al morir; esperado mata (49 muertes) | FALLA | falla `t9_partida::obj_hurt` |
| Obj_Hurt | agh5 | matarse a sí mismo suma una baja en vez de quitarla (danar_jugador); esperado vive en obj_hurt (la prueba calcula la baja ella misma), quizá mata player_add_kills/partida | FALLA | falla `t9_partida::player_on_damage_herida` |
| Obj_Hurt | agh6 | el daño del autor sin sus potenciadores (dano_del_autor); esperado vive (obj_hurt llama a dano_con_potenciadores directamente y no hay potenciadores de daño) | PASA | no corre en ningún dato LEVEL2P: causante con algún potenciador de daño: ídem que agh1: 0 (t9r6/agente2, «sí») |
| Obj_UpdateBounds | agb1 | el centro de la esfera por debajo de los pies; esperado mata (player_set_crouching/standing comparan boundLocal.vy con el centro de limites) | FALLA | falla `t9_level2p::partida_dos_jugadores`, `t9_level2p::player_set_standing` |
| OnTouch potenciador B2 (Grant NULL) | brf1 | se da por cogido | PASA | no corre en ningún dato LEVEL2P: Grant devuelve NULL → ShowRefused: Powerup_ShowRefused con 0 llamadas en todas las coberturas (t9r6/agente2, «sí») |
| OnTouch* | btk1 | no llaman a Powerup_Taken (el recogible se queda a la vista) | FALLA | falla `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_swap_ammo`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_health` |
| OnTouchAchilles B1 | bac1 | ACHILLES va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_grant` |
| OnTouchAmmo B1 | bam1 | da 1 de municion de mas | FALLA | falla `t9_recogibles::powerup_on_touch_ammo` |
| OnTouchBlink B1 | bbl1 | BLINK va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_grant` |
| OnTouchDamageUp B1 | bdu1 | DAMAGE_UP va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_grant` |
| OnTouchDrop B1 | bdr1 | el truco no cambia a quien se anuncia ni de quien se mira la muerte | PASA | no corre en ningún dato LEVEL2P: truco y dueño ≠ el que lo toca: 178 llamadas, todas con vectores: 176 las corta CanTake (quien lo toca está muerto) y 2 se cogen con dueño = el que lo toca (suelta_12_2@1660, suelta_12_5_3528@3528) (t9r6/agente2, «sí») |
| OnTouchDrop B2 | bdr2 | con el dueno muerto tambien se coge | PASA | no corre en ningún dato LEVEL2P: dueño muerto pasada CanTake: ShowRefused 0 en todas las coberturas (t9r6/agente2, «sí») |
| OnTouchDrop B3 | bdr3 | Player_AddAmmo da 1 de mas por arma | FALLA | falla `t9_recogibles::powerup_on_touch_drop` |
| OnTouchDrop B4 | bdr4 | se anuncia al que lo toca aunque haya truco | PASA | no corre en ningún dato LEVEL2P: ídem bdr1 (dueño ≠ el que lo toca): 0 (t9r6/agente2, «sí») |
| OnTouchFireRate B1 | bfr1 | FIRE_RATE va al rival del dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_fire_rate` |
| OnTouchForce B1 | bfo1 | FORCE va al dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_force` |
| OnTouchFreeze B1 | bfz1 | FREEZE va al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_grant` |
| OnTouchHealth B1 | bhe1 | suma 1.0 de salud menos | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchHealth B2 | bhe2 | tope 1.0 por encima de la salud llena | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchHealth rechazo | bhe3 | con la salud llena tambien la coge | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchRandom B1 | brn1 | RANDOM va al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| OnTouchReverse B1 | brv1 | REVERSE va al dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_reverse` |
| OnTouchRicochet B1 | bri1 | RICOCHET va al rival del dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_ricochet` |
| OnTouchSlow B1 | bsl1 | SLOW va al dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_slow` |
| OnTouchSwapAmmo | bsw6 | se anuncia al que lo toca en vez de a me | PASA | no corre en ningún dato LEVEL2P: dueño ≠ el que lo toca, con truco: se coge 1 vez, en cambio_12_2@1608, con dueño = el que lo toca. Las 38 de dig_12_4 sin vectores (1651–1688) las toca el jugador 2 muerto (el 1 está a unos 4000): CanTake=1 cada paso, pero no hay Taken ni ShowRefused (t9r6/agente2, «sí») |
| OnTouchSwapAmmo B1 | bsw1 | el truco no hace al dueno el que se queda con lo mayor | PASA | no corre en ningún dato LEVEL2P: ídem: 0 (t9r6/agente2, «sí») |
| OnTouchSwapAmmo B2 | bsw2 | con me muerto tambien se coge | PASA | no corre en ningún dato LEVEL2P: «me» muerto pasada CanTake: ShowRefused 0 en todas (t9r6/agente2, «sí») |
| OnTouchSwapAmmo B3 | bsw3 | se queda con el cargador menor | FALLA | falla `t9_recogibles::powerup_on_touch_swap_ammo` |
| OnTouchSwapAmmo B4 | bsw4 | se queda con la reserva menor | FALLA | falla `t9_recogibles::powerup_on_touch_swap_ammo` |
| OnTouchSwapAmmo B5/B6 | bsw5 | no guarda el arma al quedarse sin municion (-1) | PASA | no corre en ningún dato LEVEL2P: ammo[slot] = −1 tras el cambio: `ctl.ammo[i] = -1` no sale nunca en las trazas (t9r6/agente2, «sí») |
| Pause B1 | bpa1 | no pausa los que corren | FALLA | falla `t9_partida::player_start_death`, `t9_partida::powerups_pause` |
| Pause delegada de Player_StartDeath | bpa2 | empezar_muerte no pausa al rival | FALLA | falla `t9_partida::player_start_death` |
| Pickup_Create | ahp1 | con suelo debajo se posa a 5 del suelo y no a 6 | FALLA | falla `t9_recogibles::pickup_create` |
| Pickup_Create | ahp2 | sin ENTITYDEF_RESPAWNS reaparece a los 0 pasos (respawn -1) | FALLA | falla `t9_recogibles::pickup_create` |
| Pickup_Create | ahp3 | la municion de un arma que no esta en la partida se crea (life 0 -> NULL) | PASA | no corre en ningún dato LEVEL2P: munición de un arma ausente: ídem bia3: 0 (t9r6/agente2, «sí») |
| Pickup_CreateForEntity | ahg1 | var5 == 100 no cuenta como de todos los juegos de armas | FALLA | falla `t9_recogibles::powerup_init_weapon_ammo` |
| Pickup_CreateForEntity | ahg2 | el juego de armas sin el +1 | FALLA | falla `t9_recogibles::pickup_create_for_entity`, `t9_recogibles::powerup_update_falling_partida`, `t9_recogibles::spawn_entity_pickup` |
| Pickup_FindKind | ahf1 | el indice de la clase uno menos | FALLA | falla `t9_level2p::pickup_find_kind`, `t9_level2p::recogibles_de_la_escena` |
| PlayerApplyOptions | aja1 | crossRangeY de la pantalla partida 0xF -> 0x10 (rama sin ZOOM AIM) | FALLA | falla `t9_jugador::player_apply_options` |
| PlayerApplyOptions | aja2 | rama ZOOM AIM encendida (ZOOM_AIM = true) | FALLA | falla `t9_jugador::player_apply_options`, `t9_jugador::player_axis` |
| PlayerAxis | aka1 | el control digital acelera al doble | FALLA | falla `t9_jugador::player_axis`, `t9_jugador::player_axis_with`, `t9_jugador::player_axis_with_flag` |
| PlayerAxis | aka2 | con el digital a 0 no se lee el stick (CtlAxisValue) | FALLA | falla `t9_jugador::player_axis` |
| PlayerAxisWith | akw1 | el stick de andar como cabeceo va al revés (CtlAxisValueWith) | FALLA | falla `t9_jugador::player_axis_with` |
| PlayerAxisWith/WithFlag | akw2 | el cabeceo digital acelera al doble | FALLA | falla `t9_jugador::player_axis_with`, `t9_jugador::player_axis_with_flag` |
| PlayerAxisWithFlag | akw3 | el stick de andar como cabeceo sin apuntar en vez de apuntando | FALLA | falla `t9_jugador::player_axis_with_flag` |
| PlayerBody_StartDeath | ahk1 | derribado solo con out.vy > 1 | FALLA | falla `t9_partida::player_start_death` |
| PlayerBody_StartDeath | ahk2 | el impulso del lanzado con tope 999 | PASA | no corre en ningún dato LEVEL2P: lanzado con distancia ≥ 1000 (d = 0): 54 lanzados en las trazas (37 con vectores), ninguno con impulso horizontal 0 (t9r6/agente2, «sí») |
| PlayerBody_StartDeath | ahk3 | con POWER_AIR la velocidad vertical a la mitad y no a la cuarta parte | PASA | no corre en ningún dato LEVEL2P: lanzado con AIR: 0 de 54 (t9r6/agente2, «sí») |
| PlayerBody_StartDeath | ahk4 | muerte de pie, 20..29 da BANIM_DIE_1 en vez de DIE_3 | FALLA | falla `t9_partida::player_start_death`, `t9_partida::player_update_dead` |
| PlayerBody_StartDeath | ahk5 | lanzado hacia delante y hacia atras cambiados | FALLA | falla `t9_partida::player_start_death`, `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb1 | el lanzado hacia delante cae derribado hacia atras | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb2 | el lanzado hacia atras cae derribado hacia delante | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb3 | BANIM_DIE_1 suena un fotograma mas tarde (0x31) | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb4 | el lanzado que choca con una pared no pasa a la animacion de pared | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb5 | BODY_ENDED con la pose 0x27 no pasa a BANIM_BLOWN_BACK_WALL_END | PASA | no corre en ningún dato LEVEL2P: en el aire con BODY_ENDED y `sel[0].anim` = 0x27: `body.sel[0].anim` no vale nunca 0x27/0x28 en ninguna traza (los lanzados contra pared tienen sel.anim 0x20/0x21) (t9r6/agente2, «sí») |
| PlayerBody_UpdateDead | ahb6 | la raiz de cada fotograma suma la mitad en x (root.x << 11) | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb7 | el sonido de la caida sin inl_Rand(2) | FALLA | falla `t9_partida::player_body_update_dead_caida` |
| PlayerPitch | akp1 | el cabeceo resta el eje entero en vez de su mitad | FALLA | falla `t9_jugador::player_pitch` |
| PlayerPitch | akp2 | el tope de arriba una unidad menos | FALLA | falla `t9_jugador::player_pitch` |
| PlayerPitchCenter | akq1 | cerca, 5/8 en vez de 3/4 | FALLA | falla `t9_level2p::player_pitch_center`, `t9_level2p::partida_dos_jugadores` |
| PlayerPitchCenter | akq2 | lejos, 3/4 en vez de 7/8 | FALLA | falla `t9_level2p::player_pitch_center`, `t9_level2p::partida_dos_jugadores` |
| PlayerScale | aks1 | con PL_SCOPE_MASK el giro a 1/4 en vez de 1/8 | PASA | no corre en ningún dato LEVEL2P: PL_SCOPE_MASK con giro v ≠ 0: SCOPE_MASK solo en modos_12_2/3 (sale 9 veces en las trazas). 53 llamadas con vectores con la máscara, todas con v = 0 (t9r6/agente2, «sí») |
| PlayerScale/ScaleAim | aks2 | PL_ON_ENEMY con PL_ENEMY_FAR a 1/8 en vez de 1/4 | FALLA | falla `t9_jugador::player_scale_aim`, `t9_jugador::player_scale` |
| PlayerScale/ScaleAim | aks3 | PL_ON_ENEMY cerca sin frenar | FALLA | falla `t9_jugador::player_scale`, `t9_jugador::player_scale_aim` |
| PlayerScaleAim | aks4 | el giro a 9/16 (FAST AIM) en vez de 3/8 (PL_SLOW_AIM) | FALLA | falla `t9_jugador::player_scale_aim` |
| Player_AddKills | akk1 | en la espera la baja deja killsBlockUntil en tick+1 | FALLA (solo sim) | la mata solo `sim::partida::tests::las_bajas_y_el_limite`, sin datos del nativo: no corre: ninguna baja cae en la espera; en las 94 trazas LEVEL2P la espera empieza 32 veces y killsBlockUntil nunca vuelve a bajar sin llegar a 0, que es lo que escribe una baja en la espera (t9g/akk1_tr.py); en los vectores, de las 15 bajas positivas sobre 0, las 3 que no cuentan son con la partida acabada (killsBlockUntil 0, t9g/akk1.py) |
| Player_AddKills | akk2 | una baja positiva no da PL_CAN_TAUNT | FALLA | falla `t9_partida::player_add_kills` |
| Player_AddKills | akk3 | por debajo de 0 la espera es de 151 | FALLA | falla `t9_partida::player_add_kills` |
| Player_AddKills | akk4 | el límite de bajas se alcanza con una más (> en vez de >=) | FALLA (solo sim) | la mata solo `sim::partida::tests::las_bajas_y_el_limite`, sin datos del nativo: no corre: sin límite de bajas en ningún dato; Match_ReadLimits deja g_MatchKillLimit en −1 en las 71 llamadas de oraculo_moh (mem «10 -> -1»), y 173 vectores lo leen −1 |
| Player_AddKills | akk5 | suma bajas con la partida acabada | FALLA | falla `t9_partida::player_add_kills` |
| Player_AimCamera | ajf1 | d 100 en vez de 200 (solo cuenta con cabeceo != 0) [sobrevive esperado en player_aim_camera] | FALLA | falla `t9_partida::player_aim_camera` |
| Player_CenterCrosshair | akx1 | aimYaw a 3/8 en vez de 3/4 | FALLA | falla `t9_jugador::player_center_crosshair` |
| Player_CenterCrosshair | akx2 | aimPitch a 3/8 en vez de 3/4 | FALLA | falla `t9_jugador::player_center_crosshair` |
| Player_CenterCrosshair | akx3 | crossX en el borde derecho una unidad más | PASA | no corre en ningún dato LEVEL2P: desvío > 0 (borde derecho): 86 de 86 llamadas con vectores, 0 con borde derecho (t9r6/agente2, «sí») |
| Player_Control | akc1 | POWER_SLOW no frena el andar (sin lento) | PASA | no corre en ningún dato LEVEL2P: SLOW con el jugador vivo: 0 (pila lento p0: SLOW en 1673, pero ya muerto) (t9r6/agente2, «sí») |
| Player_Control | akc2 | POWER_FREEZE no para al jugador | PASA | no corre en ningún dato LEVEL2P: FREEZE con el jugador vivo: 0 (t9r6/agente2, «sí») |
| Player_Control | akc3 | al dejar de apuntar no vuelve a aimAnchor | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control | akc4 | apuntando, asomarse con v en vez de v*2 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control modos 0/1 | akc5 | con la mira en el borde la vista gira la mitad | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control modos 0/1 | akc6 | con la mira en el borde de arriba/abajo el cabeceo va al revés | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control modos 0/1 | akc9 | al cambiar de modo no se borra el desvío de la mira | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control modos >=2 | akc7 | el giro sin PlayerScale | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Control modos >=2 con L3 | akc8 | el cabeceo no vuelve al centro (PlayerPitchCenter) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Fire | ajn1 | cadencia con espera larga >> (k+1) [sobrevive esperado: 0 disparos con cadencia] | PASA | no corre en ningún dato LEVEL2P: disparo con FIRE_RATE (espera larga): 2510 pasos con FIRE_RATE, 0 disparos (no baja el cargador) en las 85 trazas (t9r6/agente2, «sí») |
| Player_Fire | ajn2 | cadencia con espera corta positiva autoFire 2 [sobrevive esperado] | PASA | no corre en ningún dato LEVEL2P: ídem (espera corta): 0 (t9r6/agente2, «sí») |
| Player_Fire | ajn3 | tope del retroceso de los subfusiles 0x20000 | FALLA | falla `t9_jugador::player_use_weapon` |
| Player_Fire | ajn4 | dispara con el cargador a 0 [sobrevive esperado: 0 llamadas] | FALLA (solo sim) | la mata solo `sim::armas::pruebas::sin_balas_no_dispara`, sin datos del nativo: no corre en ningún dato LEVEL2P: fuego ≠ 0 con cargador 0: 0 de 116 llamadas con vectores con cargador 0 (todas sin fuego). En 41 corridas sin vectores de Player_Fire no se puede ver, porque en C la llamada vuelve sin cambiar nada (t9r6/agente2, «sí, con reserva (cerrarlo necesita extraer Player_Fire de esas corridas)») |
| Player_Fire | ajn5 | no pone PVAR_EMPTY al vaciar el cargador | FALLA | falla `t9_jugador::player_use_weapon` |
| Player_Fire | ajn6 | el modo 8 (AUTOMATICA) no dispara a la mira (alt 0) [player_fire no lo compara] | FALLA | falla `t9_partida::projectile_create_a_la_mira` |
| Player_GetCtlMode | aje1 | silenciada apuntando no es APUNTAR_TIRO [sobrevive esperado: arma 9 nunca] | PASA | no corre en ningún dato LEVEL2P: apuntando con la silenciada (9): solo hay 5 juegos de armas, (12,1,4,10) (12,5,11,3) (4,11,2,3) (8,5,6,10) (8,6,2,3), y ninguno lleva la 9 (t9r6/agente2, «sí») |
| Player_GetCtlMode | aje2 | saludo apuntando no es APUNTAR_LANZAR [sobrevive esperado: arma 7 nunca] | PASA | no corre en ningún dato LEVEL2P: apuntando con el saludo (7): ninguno lleva la 7 (t9r6/agente2, «sí») |
| Player_GetCtlMode | aje3 | francotirador apuntando da APUNTAR_COHETE | FALLA | falla `t9_level2p::player_get_ctl_mode` |
| Player_GetCtlMode | aje4 | automáticas sin apuntar dan TIRO | FALLA | falla `t9_level2p::player_get_ctl_mode` |
| Player_HolsterWeapon | akh1 | no pone switching | FALLA | falla `t9_jugador::player_holster_weapon` |
| Player_HolsterWeapon | akh2 | no suena el arma al guardarla (holsterSnd) | FALLA | falla `t9_jugador::player_holster_weapon` |
| Player_Init | aji1 | salud de la partida una unidad menos | FALLA | falla `t9_level2p::player_init`, `t9_level2p::partida_dos_jugadores` |
| Player_Init | aji2 | crossY de la partida distinto [sobrevive esperado en player_init: no se compara] | FALLA | falla `t9_level2p::player_init`, `t9_level2p::partida_dos_jugadores` |
| Player_Init | m3d | crossX dos más a la derecha | FALLA | falla `t9_level2p::player_init` |
| Player_Init | m3e | crossRangeY de la partida a dos, 0x2C | PASA | equivalente con cualquier dato: ZOOM_AIM: `ZOOM_AIM: bool = false` es constante (jugador.rs:131): la rama está apagada en el port para cualquier dato (y p1/p2ZoomAim = 0 en todas las trazas) (t9r6/agente2, «sí (universal)») |
| Player_NewLife | ahn1 | la vida nueva con una unidad de salud menos (obj->health = maxHealth) | FALLA | falla `t9_partida::player_new_life`, `t9_partida::player_respawn` |
| Player_NewLife | ahn2 | con respawn, no se elige punto de salida en el mapa de partida (Player_PickSpawnPoint) | FALLA | falla `t9_partida::player_new_life`, `t9_partida::player_respawn` |
| Player_NextSlot | ajb1 | no salta las ranuras sin arma (ammo -1) [sobrevive esperado: 0 llamadas] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_NextSlot | ajb2 | no da la vuelta (se queda en la última) | FALLA | falla `t9_level2p::player_next_slot`, `t9_level2p::partida_dos_jugadores` |
| Player_NextSlot | ajb3 | sin ninguna, 0 en vez de -1 [sobrevive esperado: 0 llamadas] | FALLA (solo sim) | la mata solo `sim::armas::pruebas::partida_nueva_con_el_garand_vacio`, sin datos del nativo: no corre en ningún dato LEVEL2P: ninguna ranura con munición ≠ −1: 0 pasos en las 85 trazas (no hay ni una munición −1). Con vectores, 357 llamadas, ninguna −1 (t9r6/agente2, «sí») |
| Player_OnDamage | ajl1 | sus propias balas le dan [player_on_damage no llama al port en esa rama] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_OnDamage | ajl2 | lastHitBy con el tipo + 1 | FALLA | falla `t9_partida::player_on_damage` |
| Player_OnDamage | ajl3 | knock x90 en vez de x96 [player_on_damage usa empujon() de la prueba] | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl4 | knockFrames 9 (constante) | FALLA | falla `t9_partida::player_on_damage`, `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl5 | PL_HURT_HARD con el doble de herida | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl6 | la explosión divide por 2 cada 256 y no cada 128 | FALLA | falla `t9_partida::player_on_damage_explosion` |
| Player_OnDamage | ajl7 | la pieza del otro jugador queda gastada y no normal [la prueba solo mira el nativo] | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl8 | el empujón no dura (knockFrames 0) [la prueba compara la constante] | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnTouch | ajk1 | tope del empujón 51 en vez de 50 [sobrevive esperado: el tope nunca se alcanza] | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk2 | separa hasta 600 en vez de 300 | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk3 | con dx/dz <= 0 el empujón con el signo de dx > 0 | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk4 | los muertos siguen chocando (OBJ_DEAD) [sobrevive esperado en player_on_touch: la prueba hace la condición] | FALLA (solo sim) | la mata solo sim (objetos::tests::un_jugador_muerto_no_aparta), sin datos del nativo: el chequeo solo cuenta cuando resuelve el jugador 1 con el 2 muerto, y en las 56 llamadas así (toque_12_2_4657) están a 307 o más por inl_ApproxLen2, con el umbral en 300; en los 536 pasos de los 52 jugadores.txt con el 2 muerto, ninguna llamada más cerca (t9g/ajk4.py, ajk4_tr.py) |
| Player_PickSpawnPoint | agk1 | sin la rama far==0 (ninguno lejos: el primero); esperado vive (far>0 en las 44 llamadas) | PASA | no corre en ningún dato LEVEL2P: ningún punto lejos (far == 0): 75 reapariciones en las trazas, todas con far ≥ 1 aun contando solo los puntos de salida vistos (cota inferior) (t9r6/agente2, «sí») |
| Player_PickSpawnPoint | agk2 | lejos de uno de los dos jugadores basta; esperado mata si alguna llamada tiene un punto lejos de uno y cerca del otro | FALLA | falla `t9_partida::player_pick_spawn_point`, `t9_partida::player_new_life`, `t9_partida::player_respawn` |
| Player_PickSpawnPoint | agk3 | sin posarlo en el suelo; esperado mata (39 de 44 cambian la altura) | FALLA | falla `t9_partida::player_pick_spawn_point`, `t9_partida::player_new_life`, `t9_partida::player_respawn` |
| Player_Reset | ajg1 | no reanuda los potenciadores pausados del rival [sobrevive esperado: rival no comparado] | FALLA | falla `t9_partida::player_reset` |
| Player_Reset | ajg2 | no reanuda los suyos pausados | FALLA | falla `t9_partida::player_reset`, `t9_partida::player_respawn` |
| Player_Reset | ajg3 | Powerups_Update sin flag (no acaba los que corren) | FALLA | falla `t9_partida::player_reset` |
| Player_Reset | ajg4 | no esconde el marcador | FALLA | falla `t9_partida::player_reset` |
| Player_Respawn | ahw1 | la vuelta de la partida no reinicia los potenciadores (Player_Reset en Player_NewLife) | FALLA | falla `t9_partida::player_respawn` |
| Player_Restart | ahr1 | el cargador de cada ranura empieza en 1 (ctl->clip[i] = 0) | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | ahr2 | alt == -1, la primera de ultimo recurso queda con 1 bala y no con 0 | PASA | no corre en ningún dato LEVEL2P: alt == −1: first/alt = (0,0) siempre (t9r6/agente2, «sí») |
| Player_Restart | ahr3 | first == -1, la ranura 0 queda con 5 y no con 0 | FALLA (solo sim) | la mata solo `sim::armas::pruebas::sin_balas_no_dispara,armas::pruebas::partida_nueva_con_el_garand_vacio,recogible::tests::la_municion_se_suma_hasta_el_tope`, sin datos del nativo: no corre en ningún dato LEVEL2P: first == −1: ídem (t9r6/agente2, «sí») |
| Player_Restart | ahr4 | CHEAT_AMMO al reves (municion llena sin el truco) | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | ahr5 | WEAPON_NO_CLIP, el maximo de un arma sin cargador no se pone a 0 | PASA | no corre en ningún dato LEVEL2P: arma WEAPON_NO_CLIP en el juego: la única NO_CLIP es el saludo (7), y no está en ningún juego (t9r6/agente2, «sí») |
| Player_Restart | m3b | el cargador a 1 en vez de vacío | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | m3c | ammoMax 1 para las armas sin cargador | PASA | no corre en ningún dato LEVEL2P: ídem: ídem (t9r6/agente2, «sí») |
| Player_SelectWeapon | ajo1 | al salir de la mira, zum a la mitad [sobrevive esperado: zoom no comparado] | PASA | corre, pero da lo mismo con los datos: cambiar de arma con la mira y zoom ≥ 800: la rama corre 4 veces (modos_12_2/3 @123 y @379), siempre con zoom 408: 408>>2 y 408>>1 quedan en 400 (t9r6/agente2, «sí (corre, equivalente solo con estos datos)») |
| Player_SelectWeapon | ajo2 | PVAR_EMPTY al revés [sobrevive esperado: vars no comparadas] | FALLA | falla `t9_level2p::player_select_weapon` |
| Player_SelectWeapon | ajo3 | agachado toma la altura del modelo | FALLA | falla `t9_level2p::player_select_weapon` |
| Player_SelectWeapon | ajo4 | daño del culatazo + 1 | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::player_select_weapon` |
| Player_SelectWeapon | ajo5 | no quita PL_AIMING [sobrevive esperado: flags no comparadas] | FALLA | falla `t9_level2p::player_select_weapon`, `t9_level2p::partida_dos_jugadores` |
| Player_SetCrouching | ahc1 | montado en algo (hParent) tambien cambia la altura | PASA | no corre en ningún dato LEVEL2P: montado (hParent ≠ 0): 252 llamadas, hParent = 0 siempre (también en las trazas) (t9r6/agente2, «sí») |
| Player_SetCrouching | ahc2 | los ejes a la mitad y no a la cuarta parte (SET_SHR 2) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetCrouching | ahc3 | sin padre, el centro de la esfera no baja a los pies | FALLA | falla `t9_level2p::player_set_crouching` |
| Player_SetStanding | ahs1 | la meta del ojo de pie una unidad mas abajo (eyeHeightGoal -0xF0) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | ahs2 | los ejes de andar y de lado no vuelven a su escala (CtlAxisSetScale SET_RESET) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | ahs3 | no se quita PL_CROUCHED | FALLA | falla `t9_level2p::player_set_standing`, `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | m3g | sigue agachado (PL_CROUCHED) | FALLA | falla `t9_level2p::partida_dos_jugadores`, `t9_level2p::player_set_standing` |
| Player_StartDeath | ahd1 | no pausa los potenciadores del rival (Powerups_Pause(other)) | FALLA | falla `t9_partida::player_start_death` |
| Player_StartDeath | ahd2 | no suelta su recogible (Player_DropPowerup) | FALLA | falla `t9_partida::player_start_death` |
| Player_StartDeath | ahd3 | el grito sin inl_Rand(2) | FALLA | falla `t9_partida::player_start_death` |
| Player_ThrowGrenade | ajm1 | alemana larga throwDelay 0x10 [sobrevive esperado: 0 lanzamientos con la alemana] | PASA | no corre en ningún dato LEVEL2P: lanzar la alemana (larga): throwDelay solo vale 0 u 8 en todas las trazas (la alemana daría 0xF/0x12). Con vectores, 16 lanzamientos, todos con el arma 3 (t9r6/agente2, «sí») |
| Player_ThrowGrenade | ajm2 | alemana corta throwDelay 0x13 [sobrevive esperado] | PASA | no corre en ningún dato LEVEL2P: ídem (corta): 0 (t9r6/agente2, «sí») |
| Player_ThrowGrenade | ajm3 | siempre lanzamiento corto | FALLA | falla `t9_jugador::player_throw_grenade` |
| Player_ThrowGrenade | ajm4 | granada bajo el suelo sube 16 y no 32 [colocar_granada no se compara] | FALLA | falla `t9_partida::player_throw_grenade_colocar` |
| Player_ThrowGrenade | ajm5 | no vuelve al punto de atrás si hay un objeto en el tramo [colocar_granada no se compara] | PASA | no corre: 0 de las 15 granadas con alguien entre el punto de atrás y la mano (pos ≠ punto de atrás en las 15, player_throw_grenade_colocar) |
| Player_ThrowGrenade | ajm6 | la granada sale un paso tarde | FALLA | falla `t9_jugador::player_throw_grenade` |
| Player_Update | ajc1 | caída mortal por debajo de 5000 desactivada [sobrevive esperado en t9] | FALLA (solo sim) | la mata solo `sim::jugador::tests::muere_al_caer_del_mundo_y_reaparece`, sin datos del nativo: no corre en ningún dato LEVEL2P: pos.y > 5000: pos.y máxima 0xd210000 < 0x13880000 (t9r6/agente2, «sí») |
| Player_Update | ajc10 | la granada sin ninguna no pasa a la siguiente ranura [sobrevive esperado] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Update | ajc11 | la carga de la granada sube de 2 en 2 | FALLA | falla `t9_partida::player_update_retroceso_y_carga` |
| Player_Update | ajc12 | retroceso baja 0x7FF0 [sobrevive esperado: recoil siempre 0] | FALLA | falla `t9_partida::player_update_retroceso_y_carga` |
| Player_Update | ajc13 | sin recarga automática con el cargador vacío [ammo no comparado] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Update | ajc14 | Powerups_Update del final no corre | FALLA | falla `t9_recogibles::powerups_update` |
| Player_Update | ajc15 | hurtAccum a la cuarta parte por paso | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_Update | ajc2 | salto a la mitad | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Update | ajc3 | salto con POWER_AIR a la mitad y no a la cuarta parte [sobrevive esperado] | PASA | no corre en ningún dato LEVEL2P: salto con AIR: AIR con el jugador vivo en 1568 pasos (pila_12_4@6688–, pila_12_5s7 p1@2849–), sin un solo cambio de vel.y ni de onGround: 0 saltos (t9r6/agente2, «sí») |
| Player_Update | ajc4 | al agacharse, otra meta del ojo | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Update | ajc5 | el ojo se acerca de 22 en 22 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_Update | ajc6 | el empujón no suma knock.x | FALLA | falla `t9_partida::player_update_empujon` |
| Player_Update | ajc7 | agachado no corta el empujón [sobrevive esperado: 0 pasos] | FALLA | falla `t9_partida::player_update_empujon` |
| Player_Update | ajc8 | la acción con POWER_BLINK no transporta [sobrevive esperado: 0 pasos] | PASA | no corre en ningún dato LEVEL2P: acción con BLINK (→ PickSpawnPoint): en las 61 corridas, PickSpawnPoint = NewLife − 2: ninguna llamada desde Player_Update (player.c:1136). Con vectores, las 39 vienen de NewLife (t9r6/agente2, «sí») |
| Player_Update | ajc9 | zum del francotirador distinto [sobrevive esperado: zoom no comparado] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim | aku1 | PL_ON_ENEMY con lo que no marca la mira en vez del jugador | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim | aku2 | PL_ENEMY_FAR al revés (cerca en vez de lejos) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim | aku3 | el objeto más cercano no acorta el blanco (best != dlen) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim | aku4 | blanco cerca/lejos al revés (aimFrom ojo o boca) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim | aku5 | con mucho zum (>=0x191) la mira sigue marcando enemigos | PASA | corre (98 pasos con el zum de la mira) sin nada que marcar: el otro está a 3471 unidades en la línea de la mira y el nativo no lo marca en el paso anterior, que sí busca (PL_ON_ENEMY a 0); con la mutación el port vuelve a buscar en los 98 y da lo mismo (t9g/aku5.py) |
| Player_UpdateAim | aku7 | el rayo de la mira no choca con el escenario (World_TraceLine) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateAim PL_ANIM_NO_AIM modos 0/1 | aku6 | spin.y sin el cambio del desvío de la mira | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UpdateDead | ahu1 | vuelve antes con un boton aunque el cuerpo no haya acabado (BODY_ENDED) | FALLA | falla `t9_partida::player_update_dead` |
| Player_UpdateDead | ahu2 | la espera de respawnTime un paso mas larga | FALLA | falla `t9_partida::player_update_dead` |
| Player_UpdateDead | ahu3 | al pedir la vida nueva el otro no pierde PL_CAN_TAUNT | FALLA | falla `t9_partida::player_respawn` |
| Player_UseWeapon | ajd1 | a Player_ThrowGrenade sin PVAR_FIRE [sobrevive esperado: 0 llamadas con granada] | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_UseWeapon | ajd2 | saludo con la condición al revés [sobrevive esperado: saludo nunca] | PASA | no corre en ningún dato LEVEL2P: usar el saludo: el 7 no está en ningún juego (t9r6/agente2, «sí») |
| Player_UseWeapon | ajd3 | a Player_Fire sin PVAR_FIRE | FALLA | falla `t9_jugador::player_use_weapon` |
| Player_UseWeapon | ajd4 | no borra PVAR_FIRE | FALLA | falla `t9_jugador::player_use_weapon` |
| Pose_SlerpQuarter | agq1 | casi iguales copia b en vez de a con un cuarto; esperado mata (1612 cuaterniones) | FALLA | falla `t9_jugador::pose_blend`, `t9_jugador::pose_slerp_quarter` |
| Pose_SlerpQuarter | agq2 | lineal con coseno negativo sin cambiar el signo de b; esperado mata (360) | FALLA | falla `t9_jugador::pose_blend`, `t9_jugador::pose_slerp_quarter` |
| Pose_SlerpQuarter | agq3 | umbral lineal 100 en vez de 140; esperado mata si algún coseno cae entre 0xF74 y 0xF9C | FALLA | falla `t9_jugador::pose_blend`, `t9_jugador::pose_slerp_quarter` |
| Pose_SlerpQuarter | agq4 | slerp con coseno negativo sin negar kb; esperado mata (536) | FALLA | falla `t9_jugador::pose_blend`, `t9_jugador::pose_slerp_quarter` |
| Powerup_Announce | m3h | el texto baja 0xB por cada otro de la lista | FALLA | falla `t9_recogibles::powerup_announce` |
| Powerup_Update B1 | bpu1 | la vida descuenta 2 por paso | FALLA | falla `t9_recogibles::powerup_update` |
| Powerup_Update B2 | bpu2 | Powerup_Taken al llegar a 1 en vez de a 0 | FALLA | falla `t9_recogibles::powerup_update` |
| Powerups_Update B1 | bus1 | descuenta 2 | FALLA | falla `t9_recogibles::powerups_update` |
| Powerups_Update B2 | bus4 | el hueco se cierra corriendo la lista (no el ultimo al hueco) | FALLA (solo sim) | la mata solo `sim::partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco`, sin datos del nativo: no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, t9g/pwr.py), y con dos, correr la lista y llevar el último al hueco dan lo mismo |
| Powerups_Update B2 | bus5 | no llama a Powerup_Expire | FALLA | falla `t9_recogibles::powerups_update` |
| Powerups_Update B2a | bus2 | no quita el que llega a 0 | FALLA | falla `t9_recogibles::powerups_update` |
| Powerups_Update B2b | bus3 | flag no quita los que corren | FALLA | falla `t9_recogibles::powerups_update` |
| Projectile_Create | agj1 | WEAPON_PULL_BACK retrocede la mitad en vez de tres cuartos; esperado vive en projectile_create (solo compara daño, vida y rapidez) | FALLA | falla `t9_partida::projectile_create_retroceso` |
| Projectile_Create | agj2 | todo proyectil es del jugador 0 (OBJ2_PLAYER1/2 heredado); esperado vive en projectile_create | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Radar_Draw | akr1 | los segmentos perdidos (1,1,2) en vez de (1,1,1) | FALLA | falla `t9_level2p::radar_draw` |
| Radar_Draw | akr2 | degradado de la primera mitad con g+2 | FALLA | falla `t9_level2p::radar_draw` |
| Radar_Draw | akr3 | degradado de la segunda mitad con g-4 | FALLA | falla `t9_level2p::radar_draw` |
| ResetLevelStats | ahe1 | no se ponen a cero las estadisticas con dos jugadores | PASA | corre, pero da lo mismo con los datos: estadísticas ≠ 0 al reiniciar: corre 898 veces, pero los g_Level* no valen nunca ≠ 0 en ninguna traza (ni con miles de disparos) (t9r6/agente2, «sí (corre, equivalente en los datos)») |
| Resume B1 | bre1 | no reanuda los pausados | FALLA | falla `t9_recogibles::powerups_resume` |
| Resume delegada de Player_Reset | bre2 | no reanuda los del rival | FALLA | falla `t9_partida::player_reset` |
| SelectWeapon mía | r6s1 | no borra switching (cambiando) | FALLA | falla `t9_level2p::player_select_weapon`, `t9_level2p::partida_dos_jugadores` |
| SelectWeapon mía | r6s2 | PVAR_NEXT_WEAPON a 1 | FALLA | falla `t9_level2p::player_select_weapon`, `t9_level2p::partida_dos_jugadores` |
| SelectWeapon mía | r6s3 | no sale de la mira telescópica (PL_SCOPE) | FALLA | falla `t9_level2p::partida_dos_jugadores`, `t9_level2p::player_select_weapon` |
| SelectWeapon mía | r6s4 | al salir de la mira el zum no baja | FALLA | falla `t9_level2p::player_select_weapon` |
| SetPushDir | agp1 | el empujón de Powerup_Grant 1 a 4 en vez de 2 a 5; esperado: set_push_dir vive (solo las de InitLevel, 0 sobre 0); powerup_grant quizá | FALLA | falla `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_grant` |
| ShowList B1 | bsh1 | gris 0x21 | FALLA | falla `t9_recogibles::powerups_show_list` |
| ShowList B2 | bsh2 | los que se acaban no se apagan (f=0) | FALLA | falla `t9_recogibles::powerups_show_list` |
| ShowList B3 | bsh3 | claro 0xC7 | FALLA | falla `t9_recogibles::powerups_show_list` |
| SoundQueue_Push | agv1 | la cola da la vuelta en 16 en vez de 8; esperado vive (cola máxima 6: no puede dar la vuelta en ninguna corrida) | PASA | equivalente con cualquier dato: cola que pasa de 7: máximo 6 empujes por corrida (cola 0→6), así que en C nunca da la vuelta. En el port `cola` solo se usa con `&7`, y `&15` da lo mismo con cualquier dato (t9r6/agente2, «sí (universal en el port)») |
| SoundQueue_Push | agv2 | la voz en la entrada siguiente; esperado mata | FALLA | falla `t9_recogibles::sound_queue_push` |
| SoundQueue_Update | agu1 | toca un paso tarde (<= en vez de <); esperado vive (solo se compara la llamada del paso 0) | FALLA | falla `t9_partida::sound_queue_update` |
| SoundQueue_Update | agu2 | retardo de la primera voz uno más; esperado mata (paso 0) | FALLA | falla `t9_partida::sound_queue_update` |
| SoundQueue_Update | m3i | la cola ve acabada la voz un paso antes | FALLA | falla `t9_partida::sound_queue_update` |
| SpawnEntityPickup | agn1 | los recogibles de cualquier juego de armas (var5 100) dejan de salir; esperado mata si hay entidades con var5 100 | FALLA | falla `t9_recogibles::powerup_init_weapon_ammo` |
| SpawnEntityPickup | agn2 | el recogible sin los ángulos de su entidad; esperado mata | FALLA | falla `t9_recogibles::spawn_entity_pickup` |
| Taken B1 | bta1 | sin reaparicion tampoco se borra (se esconde 1) | FALLA | falla `t9_recogibles::powerup_taken`, `t9_recogibles::powerup_update` |
| Taken B2 | bta2 | escondido un paso mas que respawn | FALLA | falla `t9_recogibles::powerup_taken`, `t9_recogibles::powerup_on_touch_health` |
| UpdateFalling | bpf1 | busca suelo en los pasos de resto 1 (no en los multiplos de 32) | FALLA | falla `t9_recogibles::powerup_update_falling`, `t9_recogibles::powerup_update_falling_partida` |
| UpdateFalling B1 | bpf2 | se posa a 5 sobre el suelo en vez de a 6 | FALLA | falla `t9_recogibles::powerup_update_falling`, `t9_recogibles::powerup_update_falling_partida` |
| UpdateFalling B1 | bpf3 | al posarse sigue cayendo (onUpdate no pasa a Powerup_Update) | FALLA | falla `t9_recogibles::powerup_update_falling`, `t9_recogibles::powerup_update_falling_partida` |
| UpdateHidden B1 | bph1 | la reaparicion descuenta 2 | FALLA | falla `t9_recogibles::powerup_update_hidden` |
| UpdateHidden B2 | bph2 | al volver, timer = 1 en vez de life | FALLA | falla `t9_recogibles::powerup_update_hidden` |
| inl_ApproxLen2 | aha1 | siempre la mitad de z (rama m = x) | FALLA | falla `t9_jugador::inl_approx_len2`, `t9_jugador::player_on_touch` |
| inl_ApproxLen2 | aha2 | x sin valor absoluto | FALLA | falla `t9_jugador::inl_approx_len2`, `t9_jugador::player_on_touch` |
| inl_DistV | ahv1 | no se intercambia con z (solo se ordenan los dos primeros) | FALLA | falla `t9_jugador::inl_dist_v` |
| inl_DistV | ahv2 | x<y no se intercambia (solo se ordenan los dos ultimos) | FALLA | falla `t9_jugador::inl_dist_v` |
| inl_LadderCheck | agl1 | sin la condición de altura (pos.y >= top); esperado mata (42 llamadas dentro del radio y por encima del tope) | FALLA | falla `t9_partida::inl_ladder_check` |
| inl_LadderCheck | agl2 | radio al revés (<); esperado mata (264 dentro) | FALLA | falla `t9_partida::inl_ladder_check` |
| inl_MinOf | ahm1 | el empuje de Player_OnTouch sin tope (a > b) | FALLA | falla `t9_jugador::player_on_touch` |
| inl_ResetPlayer | ajh1 | el cabeceo no vuelve a 0 al reaparecer | FALLA | falla `t9_partida::inl_reset_player`, `t9_partida::player_reset` |
| inl_Rival | akv1 | el rival es él mismo | FALLA | falla `t9_level2p::inl_rival` |
| inl_SetupPlayer | ajj1 | eyeHeightGoal inicial distinto | FALLA | falla `t9_partida::inl_setup_player` |
| inl_ToSV | aht1 | y >> 15 en vez de >> 16 | FALLA | falla `t9_jugador::inl_to_sv` |
| propia | e0g | en el modo 0 sin el giro de la vista | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| propia | e0p | en el modo 0 el desvío del cabeceo y no el de la guiñada | FALLA | falla `t9_level2p::partida_dos_jugadores` |

## Filas que cambian (motivos fila a fila en el CSV)

`t9g\csv\act.py` sobre la copia de antes (`t9g\csv\funciones_antes.csv`; no toca `revision_excepcion` ni
`revisada_por`). 19 filas T9 cambian; el veredicto de T9 en `tandas.csv` queda vacío. `comprobar_funciones.py`: OK.

| función | resultado | qué cambia |
|---|---|---|
| Projectile_Create | arreglado | prueba `projectile_create_retroceso` y `_a_la_mira`, commits d23a5e0 y 20e8da9; sin la nota «Sin comparar» |
| Player_Fire | igual | prueba `projectile_create_a_la_mira`; sin la nota |
| Player_ThrowGrenade | igual → **arreglado** | el arreglo 2 (4f999da), `player_throw_grenade_colocar` (d8acdfc); en las notas lo que no tiene dato: la vuelta al punto de atrás con alguien entre medias (ajm5, 0 de 15) |
| PlayerBody_UpdateDead | arreglado | prueba `player_body_update_dead_caida`; sin la nota |
| Player_NewLife, Player_Respawn | igual | por `Mundo::volver` en `player_respawn`; sin la nota |
| Player_UpdateDead | arreglado | la burla del rival en `player_respawn`; sin la nota |
| ObjDef_InitFromTSP | igual | los hijos de cada nodo; en las notas lo que no tiene dato: numFaces (akt2, el nativo no lo escribe; lo compara `crates/assets/tests/disco.rs`) |
| PlayerAxis | igual | el signo del stick fuera de la zona muerta (432f471, e4d6724) |
| PlayerAxisWith | igual | el signo del stick de andar como cabeceo (c240df3, 77622b4); se quitan la nota «Sin comparar» y la desfasada «El port no tiene el respaldo» |
| PlayerAxisWithFlag | arreglado | el stick de andar como cabeceo con `cabeceo_con_andar`; sin la nota |
| Player_HolsterWeapon | igual | la voz de enfundar; sin la nota |
| Player_Update | arreglado | retroceso, carga, empujón, cierre del paso, zum, PL_SCOPE y zoomGoal (1b01b4d); sin la nota |
| LoadExtraObjDefs | igual | sin la nota «Sin comparar» |
| Player_UpdateAim | arreglado | PL_ON_ENEMY con el zum |
| Player_SelectWeapon | arreglado | todo lo que deja la llamada |
| Player_OnTouch | igual | muertos y empuje por encima del tope, las ventanas `toque_*`; en las notas por qué el muerto no tiene dato (ajk4) |
| inl_MinOf | igual | con a > b en `toque_12_4_6665` |
| Player_DrawScope | (P) | ejecución con las 98 llamadas; la excepción P con la diferencia del port |

## Decisiones tomadas sin preguntar

- **ajk4 se queda con la prueba de `sim`.** Saqué dos ventanas para buscarle un dato del nativo y no lo hay (ver E2); la
  fila lo dice. No quité el chequeo de la prueba de oráculo: sigue comparando las 80 llamadas con un muerto.
- **akw1 y aka2: se compara el signo del stick, no su magnitud.** La magnitud sigue la curva del mando
  (`g_CtlStickCurve`), divergencia declarada; con el signo las dos mutaciones fallan con datos del nativo. En PlayerAxis
  solo cuando el nativo no da 0, porque la zona muerta de la curva da 0 donde el port da un poco (apuntar_level2p_12_1
  llamada 23, stick 28).
- **ajc9 con zoomGoal.** El zum no llega nunca a la meta en los datos, así que añadí `zoomGoal` a los `jugadores.txt`
  de modos_12_1..5 (`t9g\jugadores.py`; solo se añade el campo, comprobado contra las copias de `t9g\jugadores_antes`).
- **Las «FALLA (solo sim)».** 12 mutaciones las mata solo una prueba unitaria de `sim`. Para cada una busqué su dato
  en todo `oraculo_moh` y la tabla dice por qué no lo hay (pwr, pwk, bus4, bgr5: nunca tres potenciadores; akk1: ninguna
  baja en la espera; akk4: sin límite de bajas; bgr7: ningún potenciador con los dos vivos; los demás, de agente2).
- **Las trazas de regresión** que cambia el arreglo 2 van en el mismo commit, regeneradas como dice el README.
- **El orden de los commits:** las extracciones de `sim` van antes que sus pruebas, para que cada commit compile y pase
  solo (comprobado con `t9g\commits.sh`).

## Los commits uno a uno

Cada commit, por sí solo, en un worktree aparte (`t9g\commits.sh`, `worktrees\T9G_c`, su propio target): `cargo fmt
--check`, `clippy --workspace --all-targets -D warnings`, `clippy` para `wasm32-unknown-unknown`, `test -p sim -p game
-p assets` y las cuatro t9 (`t9_level2p`, `t9_jugador`, `t9_recogibles`, `t9_partida`). **Los 13 dan 0 en todo**
(`t9g\commits\estado.txt`; un registro por commit y paso en `t9g\commits\<commit>\`), y ninguno deja el árbol sucio.

Los commits de `sim` que solo sacan código (`f96255b`, `c240df3`, `432f471`) no cambian el comportamiento: a la HEAD
final las 20 grabaciones de regresión son iguales y las 30 del oráculo no cambian (ver «Verificación»). Los dos arreglos
fallan su prueba sin ellos (ver «Los dos arreglos del port»).

## Verificación

`bash t9c/verif_wt.sh e4d6724 t9g2 nativo`, en un worktree limpio a `e4d6724` con su propio target, sin nada más
compilando a la vez. Los registros están en `oraculo_moh\t9c\verif_t9g2` (`estado.txt`). **Todo da 0:**

- fmt, clippy (`--workspace --all-targets -D warnings`) y clippy de wasm32;
- pruebas del espacio: 326 pasan; `oraculo` (las de la biblioteca): 21;
- T1 a T8 con sus vectores;
- `t9_jugador` 21, `t9_level2p` 18, `t9_partida` 32 y `t9_recogibles` 37, ninguna «saltada»;
- `replay` de todas las grabaciones: 20, 0 distintas; `replay oraculo`: 30, 0 cambian respecto a su `.estado`;
- `comprobar_funciones.py`: OK, con el CSV nuevo;
- `tools/nativo`: fmt, clippy y test.

`app --lib` aparte, solo (`cargo test -p app --lib` en el mismo worktree y target): la primera vez se cayó con
STATUS_HEAP_CORRUPTION después de pasar todas las que llegó a mostrar (`t9g\app_lib.log`), el cuelgue intermitente de
`app` que ya apuntaron las rondas anteriores; repetida sola cinco veces seguidas, **33 de 33 las cinco**
(`t9g\app_lib_rep.log`). Las mismas 33 pasaron dentro de las pruebas del espacio de la verificación.

## Cómo comprobar cada error

Con las variables de siempre (`CARGO_TARGET_DIR`, `ORACULO_VECTORES=...\vectores_t9`, `OPENPATTERSON_DISC`):

- **E1:** `cargo test --profile pruebas -p oraculo --test t9_partida`, `--test t9_jugador`, `--test t9_level2p` y
  `--test t9_recogibles`: pasan, y cada una dice cuántas llamadas compara. Para ver que una parte se compara, aplicar
  su mutación (`python t9g\mut.py <id>`, en `worktrees\T9G_mut`) y ver que falla con el mensaje de la tabla de E1.
  `grep "Sin comparar" funciones.csv` no da ninguna fila T9.
- **E2:** igual con los id de la tabla de E2. `player_select_weapon` compara vars[16], vars[17], zoom, weapon,
  fireDelay, switching y las banderas (`t9_level2p.rs`). ajk4: `python t9g\ajk4.py` y `python t9g\ajk4_tr.py` dan
  las distancias.
- **E3:** `python t9g\..\t9r6\sin_ejecutar.py` (o `t9g\sin_ejecutar.txt`): Player_DrawScope con 98 llamadas; la
  fila es P con la diferencia del port en la excepción y las notas.
- **Los arreglos:** revertir `d23a5e0` o `4f999da` y correr `t9_partida`: fallan `projectile_create_retroceso` (azar_12_3
  paso 1432) y `player_throw_grenade_colocar` (azar_12_2 paso 3199).
- **La tabla de mutaciones:** `python t9g\tabla.py` la rehace desde los `resumen.txt` (`t9g\mut*`), con las razones
  de `t9g\razones.py`.

## Qué probar jugando

- **Disparar el bazuca de cerca contra una pared o el otro jugador:** el cohete sale un poco más atrás que antes (el
  retroceso lleva la escala del modelo, unas 1,8 veces).
- **Lanzar una granada pegado a una pared o a un borde:** no se queda al otro lado; sale delante de la mano.
