# T9: compara y arregla M08 y M09 (LEVEL2P), octava ronda tras la séptima T9R

Las rondas anteriores están en `T9_1.md` a `T9_7.md`, y sus revisiones en `T9R_1.md` a `T9R_6.md` y `T9R.md`. La
séptima revisión dio SE REHACE con dos errores de la misma clase: una parte de una fila «igual» con datos del nativo ya
sacados que ninguna prueba comparaba. E1: el muerto que no choca (ajk4). E2: el volumen de la voz de enfundar (q1). Esta
ronda corrige los dos y barre toda la tabla en busca de otros del mismo tipo, sobre todo en los campos de `g_Voices`. Al
comparar lo que faltaba salen **tres fallos del port, arreglados**:
1. la partida tomaba las armas de la tabla `g_Weapons` de LEVEL.BIN y no de la de LEVEL2P;
2. el quejido al recibir daño era el de la campaña;
3. las voces del locutor se perdían.

Hay 9 commits locales en `main`, de `8a4f32e` a `7322275`, sobre `e4d6724`. Sin atribución y sin push. No hay datos
nuevos del nativo: todo sale de `oraculo_moh\vectores_t9`. Los guiones y registros de trabajo están en
`oraculo_moh\t9h`.

- **E1:** `player_on_touch` compara la pareja con el jugador 0 muerto: resuelve el jugador 1 y el port no los separa.
  Son 24 llamadas, 19 a menos de 300. ajk4 falla con datos del nativo (pausa_12_5_2075, llamada 10, paso 2075). La
  fila `Player_OnTouch` pierde «Sin dato del nativo».
- **E2:** `player_holster_weapon` compara la voz entera, con `baseVolume` en 75 llamadas y el emisor en 142. q1, q2,
  h1 y h2 fallan; q3 vive con razón (las banderas son 0 en todos los datos).
- **Las dos observaciones, medidas y sin cambios en el port:**
  - q15 (el paso de la muerte): en los 4 pasos de muerte con choque, el golpe llega en la pasada de choques del paso
    anterior, y el port ya tiene muerte 2;
  - el `previo` del cohete tras el retroceso: el port no lo lee nunca, y en el C la traza de ese paso solo toca al
    tirador.
- **Barrido:** 25 funciones más con voces sin comparar, ahora campo a campo (unas 1500 voces), más el casquillo de
  `Player_Fire`. Lo que queda sin comparar está apuntado con su razón (apartado «Barrido»).
- **Tres arreglos del port**, cada uno con una prueba que falla sin él y su mutación (h3, h4-h5 y h6).
- **Mutaciones:** las 370 a la HEAD final: 300 fallan con datos del nativo, 11 solo por `sim` y 59 viven, todas con su razón medida (seis nuevas: q3, q4, q11, q12, h9 y h12).
- **CSV:** 27 filas T9 al día, el veredicto de T9 vacío y `comprobar_funciones.py` OK.
- **Verificación:** todo da 0 a `7322275` (fmt, clippy, wasm32, 326 pruebas del espacio, T1-T9, replay 20/0 y 30/0, `comprobar_funciones`, `tools/nativo`), y `app --lib` 33 de 33 cinco veces. Los 9 commits, cada uno por sí solo, dan 0.

## Commits de esta ronda, en orden

| commit | título | qué |
|---|---|---|
| 8a4f32e | oraculo: Compara la pareja con el muerto y la voz entera de enfundar | E1 y E2 en `t9_jugador` |
| 5d95517 | game: Las armas de la partida salen de la tabla de LEVEL2P | arreglo 1, con el `.estado` de `level2p_12_1` que cambia |
| f82293d | sim: Saca las voces de sacar el arma, del disparo y del cuerpo para compararlas | funciones públicas; no cambia nada |
| 0d63eff | oraculo: Compara las voces enteras de los recogibles y de sacar el arma | barrido en `t9_recogibles` y `t9_level2p` |
| 530cb4c | sim: El quejido de la partida sale del banco del jugador como en LEVEL2P | arreglo 2 |
| ea05e69 | sim: Las voces del locutor quedan en los sonidos del paso | arreglo 3, con el `.estado` de `level2p_12_1` que cambia |
| 9ab5835 | oraculo: Compara las voces enteras del disparo, el daño, la muerte y el locutor | barrido en `t9_partida` |
| cc0cb09 | sim: Saca si el disparo puede soltar casquillo para compararlo | `sim::proyectil::casquillo_al_disparar`; no cambia nada |
| 7322275 | oraculo: Compara el casquillo de Player_Fire con g_NumDelayedSounds | barrido en `t9_partida` |

### Lo que sacan f82293d y cc0cb09 (todo «Pública para las pruebas del oráculo»)

- `sim::mundo::sonido_sacar(d, h, pos)`: la voz de sacar el arma (`Player_SelectWeapon`), que también usa el cambio
  de arma del paso.
- `sim::proyectil::sonido_de_disparo(d, tipo, h, pos)`: la voz del disparo y de la granada. `Mundo::sonido_disparo` la
  usa.
- `sim::partida::sonido_cuerpo((n, v, azar), h, pos)`: las voces del cuerpo (caída, golpe contra el suelo). La usan
  `empezar_muerte` y el paso de los cuerpos de `Mundo::paso`.
- `sim::jugador::Jugador::paso_cuerpo`, antes privada.
- `sim::proyectil::casquillo_al_disparar(d, tipo)`: si el disparo puede soltar el ruido de los casquillos.

## E1. La pareja con el muerto (ajk4)

**El C.** `Player_StartDeath` pone `obj->onTouch = NULL` (player.c:286). `Obj_CollideAll` llama al `onTouch` de los dos
de la pareja, así que con el jugador 0 muerto solo queda la llamada del 1. `Player_OnTouch` solo resuelve cuando
`obj != g_pPlayerObj2`, y solo si nadie es `OBJ_DEAD`. Por eso, con el 0 muerto y el 1 vivo pegados, nadie los separa.

**El port.** `Mundo::choques` separa la pareja si los dos `Jugador::choca()` (`!vuelo && muerte <= 1 &&
camara.is_none()`). Para el muerto, `muerte` es 2 en la pasada de choques: el golpe que lo mata llega en
`Obj_CollideAll` del paso anterior (ver q15), y `muerte` pasa de 1 a 2 en el `Jugador::paso` siguiente.

**La prueba.** `t9_jugador::player_on_touch`, sobre `t9r7\r7_ajk4.rs` de la revisión. Toma la pareja de cada llamada:
- con `obj` el jugador 0, (`obj`, `other`);
- con `obj` el jugador 1 y el 0 muerto, (`other`, `obj`).

Al muerto le pone `muerte = 2` y aplica la decisión del port: los dos `choca()` y `separar` con sus posiciones del
nativo. Compara la vuelta y los `move` de después. Las llamadas con otros objetos (los tipos 101, 49 y 5107) tienen que
volver 0 sin tocar los `move`. Resultado: 4627 llamadas entre jugadores (1448 separándolos, 80 con un muerto, 24 del
jugador 1 con el 0 muerto, 19 de ellas a menos de 300) y 1475 con otros objetos. Se exigen 19 o más con el muerto
cerca y 1000 o más con otros. **ajk4 falla**: pausa_12_5_2075, llamada 10, paso 2075, vuelta port 1 y nativo 0.

## E2. La voz de enfundar entera

`t9_jugador::player_holster_weapon` saca la voz que escribe la llamada (`voz_escrita`: por el bit nuevo de
`g_KeyOnMask` o por el `snd` que cambia, con todos sus campos de la memoria). La compara campo a campo con el sonido
del port: `snd`, `bank`, `baseVolume`, `volRand`, `pitch`, `pitchRand`, `loop`, `range`, `flags` y el emisor (`obj`
frente al handle del jugador de la llamada).

No se comparan:
- `volume`, que es `baseVolume << 7` con tope (sound.c:301-304);
- `age`, `fadeN`, `fadeOut` y `fadeI`, que son de la voz y no del sonido;
- `x`, `y` y `z`, la posición del emisor (sound.c:323), que `Sound_Update` vuelve a tomar en cada paso.

Son 145 llamadas, con los campos `bank` 32, `baseVolume` 75, `flags` 8, `obj` 142, `pitch` 85, `pitchRand` 85,
`range` 10 y `snd` 126. Se exigen `snd` ≥ 10, `baseVolume` ≥ 70 y `obj` ≥ 100. **q1 falla** (volumen 0x1_0001), y
también q2 (otra variación de tono), h1 (alcance 1) y h2 (sin emisor). q3 (sin banderas) vive: las 8 llamadas con
`flags` lo tienen a 0, porque solo lo pone un arma silenciada, y ninguna está en los juegos de armas (apartado
«Mutaciones»).

## Las dos observaciones

**q15, el paso justo de la muerte.** Hay 4 pasos de muerte con choque en los datos: toque_12_2_1663 paso 1660,
pausa_12_5_2075 paso 2075, toma paso 633 y toque paso 4658 (`t9h\q15.py`, `q15.txt`). En todos, el `Obj_Hurt` que mata
llega en `Obj_CollideAll` del paso anterior, después de `Player_OnTouch`. Así que en la pasada de choques del paso de
la muerte el C ya ve `OBJ_DEAD` y el port ya tiene `muerte` 2: los dos dejan de separar en el mismo paso.

El port solo tendría `muerte` 1 en choques con una muerte dentro de `Player_Update`, la caída fuera del mundo. Ahí el C
no separa y el port sí. Pero hay 0 casos: 0 de 355107 pasos de `vectores_t9` y 0 de 1381647 de todo `oraculo_moh`
tienen un `Obj_Hurt` antes de `Obj_CollideAll` en el mismo paso (`t9h\caida_mundo.py`). Por eso q15 vive con la razón
«no corre», y no hay nada que arreglar.

**El `previo` del cohete tras el retroceso.** El C copia `prevPos` antes de retrasar el cohete (projectile.c:1002). El
port lo rehace después de `retrasar` (proyectil.rs:1552). Pero el cohete creado en `disparos` avanza en
`paso_proyectiles` del mismo paso, que pone `previo` antes de leerlo (proyectil.rs:1851): el valor de después de
`retrasar` no se lee nunca. En el C, la traza de la bala en el paso de creación (de la boca al punto retrasado,
objects.c:1378-1386) solo toca al tirador, y `Projectile_OnTouch` lo ignora (projectile.c:295). Lo he medido en
`cohete_12_3_1432` y `cohete_12_1_3435` (`oraculo_moh\t9g\ven`): el único objeto de la traza es el tirador,
obj[00050004]. No cambia nada, y no se toca.

## Los tres arreglos del port

**1. Las armas de la partida salen de la tabla de LEVEL2P (`5d95517`).** El port leía `g_Weapons` de LEVEL.BIN
(`assets::armas::G_WEAPONS`, 0x80093640) también para los mapas de partida. LEVEL2P tiene la suya en 0x8008F920
(`config/symbols.level2p.txt:375`), y la usa en `Player_Fire` (player.c:2387-2393, 2446 y 2508-2519) y en
`Player_AddAmmo`. Las dos tablas difieren en (desplazamiento: LEVEL → LEVEL2P):
- `fireSnd`/`fireBank` de las armas 4, 5, 6, 8, 9, 11 y 12 (en LEVEL2P casi todas del banco 2);
- `reloadSnd`/`reloadBank` de las mismas;
- `damage` de las armas 2, 3, 5, 10 y 11.

Las armas 0, 1 y 7 son iguales. Ahora `assets::dos_jugadores::Tables2p::weapons` lee la de LEVEL2P (con
`armas::weapon`, sin el texto de la munición), y `game::escenario::armas` la usa cuando el nivel es de partida.

Sin el arreglo fallan:
- `t9_partida::player_fire`: cambio_12_2, llamada 123, paso 62; la Colt (arma 8) suena `snd` 0 del banco del modelo y
  el nativo `snd` 2 del banco 2;
- `t9_recogibles::powerup_on_touch_ammo`: apuntar_level2p_12_1, llamada 1, paso 811; la recarga de las armas 6 y 8
  suena `snd` 1 del banco del modelo y el nativo `snd` 11 o 3 del banco 2.

La mutación h3 (la partida con la tabla de LEVEL) falla.

El daño de la tabla solo cuenta en las armas que el port no fija por el C (`Grenade_Create`, `Rocket_Create`, el
Garand de player.c:2457, el perdigón). Del francotirador y el BAR no hay disparos en ningún dato (los tipos que
disparan en `projectile_create` son 2, 3, 6 y 8), así que ese cambio no tiene dato del nativo. Los acuerdos de
`mata2_12_5` (paso 584) y `mata2_12_3` (paso 329) siguen ciertos con la tabla nueva: con el acuerdo corrido 40 pasos,
la primera diferencia es la misma, en el mismo paso y con los mismos valores.

La `replay oraculo` de `level2p_12_1` cambia, y su `.estado` va en el mismo commit: los sonidos iguales pasan de 1517
a 1574, y la primera diferencia de sonidos, del paso 1 al 26.

**2. El quejido de la partida (`530cb4c`).** En LEVEL2P, `Player_OnDamage` hace `Sound_Play(ctl->pad + 4, (rand() * 3)
>> 15, self, 0x10000, 0, 0x8000, 0x1999, …)` (player.c:2103): una de las tres primeras muestras del banco del jugador.
El port (`danar_jugador`) tocaba el de la campaña: banco 0, `DOLOR_A`/`B`, 0x20000, tono 0x8000 y 0x1000, una muestra
que en la partida no suena. Ahora, con `esc.partida.activa`, toca la del C. Sin el arreglo falla
`t9_partida::player_on_damage_voces`: azar_12_1, llamada 129, paso 2503, 2 voces en el nativo y 1 en el port. h4
(banco 4 para los dos) y h5 (variación 0x1998) fallan. El `.estado` no cambia.

**3. Las voces del locutor (`ea05e69`).** `Mundo::paso` llamaba a `partida_antes` (`SoundQueue_Update`, que toca la
voz con `sonar`) y justo después a `paso_sonidos`, que vacía `Mundo::sonidos`. Ninguna voz del locutor llegaba a la
aplicación. En el C, `SoundQueue_Update` es lo primero del paso (level2p/main_loop.c:206), y su voz es de ese paso.
Ahora `paso` guarda las voces que deja `partida_antes` y las pone delante tras `paso_sonidos`. Sin el arreglo falla
`t9_partida::sound_queue_update`: locutor_12_2_25, paso 25, la voz `snd` 5 del banco 4, que el port no tiene. h6 falla.

La `replay oraculo` de `level2p_12_1` cambia, y su `.estado` va en el mismo commit: el port pide 298 sonidos (antes
295), y en el paso 26 la voz del locutor sale «solo port» con `banderas=1`. El comparador de la presentación compara
el argumento `flags` de `Sound_Play`, que el C pasa a 0. El port pone en el sonido la bandera de voz plana, que es lo
que el C escribe en la voz (`VOICE_NOT_3D` sin objeto, sound.c:323-327) y lo que compara `sound_queue_update` (`flags`
1, igual). Hace lo mismo con las demás voces sin objeto (la alarma y el guion). Quitar la bandera haría que `sonar` la
apuntara como un ruido que oyen los soldados (`Oido`), así que no lo cambio. Es una diferencia del comparador y no del
juego.

## Barrido

He buscado en toda la tabla las filas T9 «igual» o «arreglado» con campos del nativo ya extraídos que ninguna prueba
nombra (`t9h\barrido.py` → `barrido.txt`, una línea por función con los campos sin nombrar) y, aparte, todas las que
encienden voz (`t9h\voces.py` → `voces.txt`).

Los campos de `g_Voices` estaban sin comparar en 25 funciones más la de E2. Ahora se comparan campo a campo, con las mismas reglas
que E2, en dos agentes de apoyo (uno por archivo) y revisados aquí:

| prueba | voces | campos con más datos |
|---|---|---|
| `t9_recogibles::powerup_announce` | 181 | `obj` 178, `snd` 176, `pitchRand` 172, `baseVolume` 143 |
| `t9_recogibles::powerup_on_touch_ammo` (recarga y anuncio) | 302 | `obj` 295, `snd` 287, `baseVolume` 257, `bank` 158 |
| `t9_recogibles::powerup_on_touch_health` | 10 | todos los que trae |
| `t9_recogibles`, los 14 `Powerup_OnTouch*` con anuncio (10 en `Drop`, con la recarga) | 25 | ídem |
| `t9_level2p::player_select_weapon` | 547 | `snd` 531, `obj` 527, `pitchRand` 413, `baseVolume` 405 |
| `t9_partida::player_fire` | 81 | `obj` 81, `snd` 63, `baseVolume` 62, `pitchRand` 62 |
| `t9_partida::player_throw_grenade_voz` (nueva) | 15 | `snd` 15, `bank` 15 |
| `t9_partida::player_on_damage_voces` (nueva) | 227 | `obj` 208, `pitchRand` 175, `snd` 158, `baseVolume` 153 |
| `t9_partida::player_start_death` | 49 | `obj` 49, `bank` 48 |
| `t9_partida::player_body_update_dead_caida` | 4 | todos los que trae |
| `t9_partida::player_update_dead` | 20 | `snd` 20, `obj` 19 |
| `t9_partida::sound_queue_update` | 3 | `snd` 3, `bank` 3 |

Cada prueba corre el código del port (las funciones que saca `f82293d`, o el camino del juego con la semilla de
`rand` de la llamada) y empareja cada voz del nativo con un sonido del port. El orden de las voces en `g_Voices` no es
el de los `Sound_Play`. Se exige un mínimo de voces y de campos por prueba. En `player_on_damage_voces`, con dos voces
no se compara la muestra de la segunda: el nativo gasta un `rand()` en el tono al azar de la primera (sound.c:268),
que el port pone en la aplicación (divergencia declarada «Dos generadores aleatorios»).

De aquí salen los arreglos 1 a 3. Además hay una diferencia de orden sin efecto: al morir, el port toca el grito antes
que `SND0_AIR` y el C al revés. Los campos son iguales, y la prueba empareja.

**El casquillo de `Player_Fire`** (`g_NumDelayedSounds`, 44 llamadas) tampoco se comparaba. `DelayedSound_Create(obj,
&obj->pos, 0x14000)` se hace si el arma no es el saludo ni silenciosa y `(rand() * 100) >> 15 > 0x32`
(player.c:2521-2524), con 5 como mucho a la vez. `player_fire` comprueba ahora:
- si el nativo lo crea, el disparo del port puede soltarlo (`casquillo_al_disparar`) y había menos de 5;
- con un arma que no puede, el nativo no lo crea nunca.

Hay 44 sueltos y 37 sin soltar pudiendo. La tirada no se compara, por la misma divergencia de los generadores (antes de
ella el nativo gasta el `rand()` del tono de la voz del disparo). Tampoco la espera, que es otra tirada. h13 (nunca
puede) falla. h14 (las silenciosas también) vive: no hay disparos con un arma silenciosa ni con el saludo en ningún
dato.

**Lo que queda sin comparar, con su razón:**
- `fadeOut`/`fadeOutLen` de `Player_NewLife`, `Player_Respawn`, `Player_Restart` y `Player_SelectWeapon`: son de
  `Sound_FadeOutObj(obj, 0xA)` al sacar el arma (player.c:2590). El port no apaga las voces del jugador al cambiar de
  arma, y es una divergencia declarada (`docs/divergencias.md:561`).
- Las voces de `Player_NewLife`, `Player_Respawn`, `Player_Restart`, `Player_Update` y `Player_UseWeapon`: son de las
  funciones anidadas (`Player_SelectWeapon`, `Player_Fire`, `Player_ThrowGrenade`, `Player_HolsterWeapon` y
  `Player_StartDeath`), que se comparan en su prueba.
- `volume`, `age`, `fadeN`, `fadeI` y `x`/`y`/`z` de todas: son de la voz y no del sonido (E2).
- `g_DynLight` de `Player_Fire`: es 1 sola llamada, la luz del fogonazo, que no es una voz ni una pareja.
- Las parejas de choque: `Player_OnTouch` compara ahora la pareja con el muerto y las de otros objetos (E1). Los
  `Powerup_OnTouch*` ya comparaban la vuelta y lo que cambia en el que toca.

## Mutaciones

`t9h\mut.py` aplica las 370 mutaciones de la tanda a la HEAD final, `7322275`: las 340 de la ronda anterior, las
q1-q16 de la revisión (`t9r7\mut.py`, con los textos de q1-q3 adaptados a `sonido_sacar`) y las h1-h14 de esta ronda
(`t9h\mias8.py`). Van en tres cadenas (`lista_1..3.txt`), cada una en su worktree (`worktrees\T9H_mut1..3`) y con su
target. Cada mutación corre primero sus pruebas y después **todas** las demás: las cuatro t9 y `sim` (`-p sim`, con
sus pruebas unitarias). Para en la primera que falla. Esta vez se repiten todas y no solo las vivas, porque la ronda
cambia el port en tres sitios. `t9h\tabla.py` hace la tabla con el resultado, y las razones están en
`t9h\razones.txt`.

**Resultado: 300 FALLA con datos del nativo, 11 solo por `sim` y 59 PASA.** Todas las vivas tienen su razón medida.
Las mutaciones que pide la revisión:

- **ajk4, q1, q2, h1 y h2 fallan** (`t9_jugador::player_on_touch` y `t9_level2p::player_select_weapon`).
- **De las de esta ronda fallan h3** (tabla de LEVEL), **h4-h5** (quejido), **h6** (locutor), **h7, h8, h10, h11**
  (tonos y volúmenes de las voces) **y h13** (casquillo nunca).
- **Viven con razón:** h14 (no hay disparos con armas silenciosas) y q15 (el paso de la muerte, medido).

Seis vivas no tenían razón y se la he dado:

- **q3, q4, q11 y q12:** las razones que la revisión ya dio por buenas (T9R.md), copiadas a `razones.txt`.
- **h12** (la variación de tono de `SND0_AIR`): no corre, porque el aire solo suena con el cuerpo lanzado con
  POWER_AIR, y eso pasa en 0 de 54 muertes (la misma razón que ahk3).
- **h9** (el tono de la recarga, en `recogible.rs:395`): esa línea es la recogida de **campaña**. La recarga de la
  partida es `dar_municion` (`recogible.rs:436`), y la misma mutación allí falla en `powerup_on_touch_ammo` y
  `powerup_on_touch_drop` (`t9h\h9b.log`). Queda fuera de T9.

Las vivas no son partes sin comparar de filas «igual» o «arreglado»: o la rama no corre, o da lo mismo, o (h9 y q12)
está fuera de lo que compara T9.

| función | id | cambio | resultado | por qué |
|---|---|---|---|---|
| 63ee0eb | e0m | el desvío solo en el modo 1 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Announce B1 | ban1 | con inList, 11 por potenciador en vez de 10 | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B1/B2 | ban2 | inList al reves | FALLA | falla `t9_recogibles::powerup_announce` |
| Announce B3 | ban3 | sin voz aunque announceSnd >= 0 | FALLA | falla `t9_recogibles::powerup_announce`, `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_swap_ammo`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_health` |
| Announce B4 | ban4 | tono de las clases 0-2 0x10001 | FALLA | falla `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_announce`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_health` |
| Announce B5 | ban5 | tono de los potenciadores 0x8001 | FALLA | falla `t9_recogibles::powerup_announce`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_swap_ammo` |
| Arreglo t9g | r7c | el retroceso del cohete sin la escala de su modelo | FALLA | falla `t9_partida::projectile_create_retroceso` |
| Arreglo t9g | r7g | la granada traza de la mano hacia atrás | FALLA | falla `t9_partida::player_throw_grenade_colocar` |
| CanTake B1 | bct2 | el vivo no puede coger | FALLA | falla `t9_recogibles::powerup_can_take` |
| CanTake B2 | bct1 | el muerto tambien puede coger | FALLA | falla `t9_recogibles::powerup_can_take`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_swap_ammo`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow` |
| Compartment_LoadNow | akl1 | el archivo del compartimento siguiente | FALLA | falla `t9_partida::decals_reset`, `t9_partida::obj_def_init_from_tsp`, `t9_partida::compartment_load_now`, `t9_partida::load_extra_obj_defs`, `t9_partida::player_add_kills`, `t9_partida::match_show_results`, `t9_partida::inl_setup_player`, `t9_partida::obj_hurt`, `t9_partida::player_body_update_dead_caida`, `t9_partida::inl_reset_player`, `t9_partida::player_drop_powerup`, `t9_partida::player_pick_spawn_point`, `t9_partida::player_new_life`, `t9_partida::player_reset`, `t9_partida::player_start_death`, `t9_partida::player_fire`, `t9_partida::player_respawn`, `t9_partida::player_update_dead`, `t9_partida::player_on_damage_voces`, `t9_partida::player_on_damage`, `t9_partida::player_update_empujon`, `t9_partida::sound_queue_update`, `t9_partida::reset_level_stats`, `t9_partida::projectile_create`, `t9_partida::projectile_create_retroceso`, `t9_partida::player_update_retroceso_y_carga`, `t9_partida::projectile_create_a_la_mira`, `t9_partida::inl_ladder_check`, `t9_partida::player_throw_grenade_colocar`, `t9_partida::player_throw_grenade_voz`, `t9_partida::player_on_damage_herida` |
| CtlAxisSetStick | agc6 | el esquema 1 con el cabeceo y el giro cambiados de stick; esperado mata (efectos 0 y 1) | FALLA | falla `t9_recogibles::ctl_axis_set_stick` |
| CtlLoadSchemeAltered efecto 1 | agc3 | el cabeceo sin invertir (flip false); esperado mata (mata2_12_5 paso 2905) | FALLA | falla `t9_recogibles::ctl_digital_set_buttons`, `t9_recogibles::ctl_axis_set_stick` |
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
| E1 propia | pwp | con flag también descuenta y quita los pausados | FALLA | falla `t9_partida::player_reset`, `t9_partida::player_respawn` |
| E1 propia | pwz | se acaba al llegar a 1 | FALLA | falla `t9_recogibles::powerups_update` |
| E2 | hgj | danar_jugador pasa g.pos y no g.previo | FALLA | falla `t9_partida::player_on_damage_herida` |
| E2 | hgm | entre jugadores, previo = pos de ahora del atacante | FALLA | falla `t9_partida::player_on_damage_herida` |
| E2 mía | r6da | AIR dura 0x4AF | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_air` |
| E2 mía | r6dd | DAMAGE_DOWN dura 0x4B1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 mía | r6dm | DAMAGE_DOWN va al dueño (no es malo) | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 mía | r6dp | DAMAGE_DOWN con el parámetro + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| E2 propia | hge | con explosión, danar_jugador no llama a sumar_herida | FALLA | falla `t9_partida::player_on_damage_voces`, `t9_partida::player_on_damage_herida` |
| E2 propia | hgv | entre jugadores, previo = dónde estaba la víctima al empezar el paso | FALLA | falla `t9_partida::player_on_damage_herida` |
| E3 mía | r6xa | al acabarse RANDOM no vuelven los mandos (REVERSE sí) | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| E3 mía | r6xo | FORCE se apaga aunque el otro lo tenga | PASA | no corre: los dos nunca tienen el empujón a la vez (0 líneas de 7206 con alguien con él en las 94 trazas LEVEL2P, t9g/r6xo.py); el único Powerup_Expire del empujón (mata2_12_2 paso 2913) lo apaga, 4 -> 0 |
| E3 mía | r6xr | al acabarse REVERSE no vuelven los mandos (RANDOM sí) | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| E3 mía | r6xs | Powerups_Update solo llama a Powerup_Expire con flag | FALLA | falla `t9_recogibles::powerups_update` |
| E4 de T9R3 | e1c | girando sin el modo 1 | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Expire B1 | bex1 | REVERSE/RANDOM no devuelven los mandos | FALLA | falla `t9_recogibles::powerup_expire`, `t9_recogibles::powerups_update` |
| Expire B2 | bex2 | FORCE solo deja g_PushDir a 1 | FALLA | falla `t9_recogibles::powerup_expire` |
| Expire B3 | bex3 | FORCE no mira si el otro tiene FORCE | PASA | no corre en ningún dato LEVEL2P: FORCE que acaba mientras el otro tiene AIR y no FORCE: 2 finales de FORCE (mata2_12_2@2913 p0), con el otro sin ningún potenciador (t9r6/agente2, «sí») |
| Grant B1 | bgr1 | los buenos van al rival | FALLA | falla `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_ricochet` |
| Grant B1/B2 | bgr16 | el dueno es el que lo toca y no hPlayer | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse` |
| Grant B2 | bgr2 | los malos van al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow` |
| Grant B3 | bgr3 | el de una clase que ya tiene va a una ranura nueva | PASA | no corre en ningún dato LEVEL2P: renovar una clase que ya tiene: 20 de 20 llamadas con vectores, 0 renovaciones. En la traza, 0 renovaciones (t9r6/agente2, «sí») |
| Grant B4 | bgr4 | el nuevo entra el primero en vez de al final | FALLA | falla `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| Grant B5 | bgr5 | NULL ya con 2 ocupadas | FALLA (solo sim) | la mata solo `sim::partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro`, sin datos del nativo: no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, t9g/pwr.py), así que ninguno de clase nueva llega con dos ocupadas |
| Grant B6 | bgr6 | con uno muerto no empieza en pausa | FALLA | falla `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_ricochet` |
| Grant B6' | bgr7 | con los dos vivos empieza en pausa | FALLA (solo sim) | la mata solo `sim::partida::tests::con_el_rival_muerto_se_pausan,partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro`, sin datos del nativo: no corre: ningún potenciador se da con los dos vivos (lo suelta el que muere y se coge antes de que vuelva); los 15 tiempos que escriben los Powerup_Grant de oraculo_moh son negativos, y en las 94 trazas LEVEL2P ningún powerups[i].time pasa a 600, 1200 o 1800 en positivo salvo por la cuenta atrás o al quitar la pausa (t9g/bgr7.py) |
| Grant DAMAGE_DOWN | bgr10 | damageDownShift + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_grant` |
| Grant DAMAGE_UP | bgr9 | damageUpShift + 1 | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_grant` |
| Grant FIRE_RATE | bgr8 | fireShift + 1 | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_fire_rate` |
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
| OnTouch* | btk1 | no llaman a Powerup_Taken (el recogible se queda a la vista) | FALLA | falla `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_damage_down`, `t9_recogibles::powerup_on_touch_air`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_swap_ammo`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_health` |
| OnTouchAchilles B1 | bac1 | ACHILLES va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_grant` |
| OnTouchAmmo B1 | bam1 | da 1 de municion de mas | FALLA | falla `t9_recogibles::powerup_on_touch_ammo` |
| OnTouchBlink B1 | bbl1 | BLINK va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_grant` |
| OnTouchDamageUp B1 | bdu1 | DAMAGE_UP va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_grant` |
| OnTouchDrop B1 | bdr1 | el truco no cambia a quien se anuncia ni de quien se mira la muerte | PASA | no corre en ningún dato LEVEL2P: truco y dueño ≠ el que lo toca: 178 llamadas, todas con vectores: 176 las corta CanTake (quien lo toca está muerto) y 2 se cogen con dueño = el que lo toca (suelta_12_2@1660, suelta_12_5_3528@3528) (t9r6/agente2, «sí») |
| OnTouchDrop B2 | bdr2 | con el dueno muerto tambien se coge | PASA | no corre en ningún dato LEVEL2P: dueño muerto pasada CanTake: ShowRefused 0 en todas las coberturas (t9r6/agente2, «sí») |
| OnTouchDrop B3 | bdr3 | Player_AddAmmo da 1 de mas por arma | FALLA | falla `t9_recogibles::powerup_on_touch_drop` |
| OnTouchDrop B4 | bdr4 | se anuncia al que lo toca aunque haya truco | PASA | no corre en ningún dato LEVEL2P: ídem bdr1 (dueño ≠ el que lo toca): 0 (t9r6/agente2, «sí») |
| OnTouchFireRate B1 | bfr1 | FIRE_RATE va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_grant` |
| OnTouchForce B1 | bfo1 | FORCE va al dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_force` |
| OnTouchFreeze B1 | bfz1 | FREEZE va al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_grant` |
| OnTouchHealth B1 | bhe1 | suma 1.0 de salud menos | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchHealth B2 | bhe2 | tope 1.0 por encima de la salud llena | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchHealth rechazo | bhe3 | con la salud llena tambien la coge | FALLA | falla `t9_recogibles::powerup_on_touch_health` |
| OnTouchRandom B1 | brn1 | RANDOM va al dueno | FALLA | falla `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_grant` |
| OnTouchReverse B1 | brv1 | REVERSE va al dueno | FALLA | falla `t9_recogibles::powerup_grant`, `t9_recogibles::powerup_on_touch_reverse` |
| OnTouchRicochet B1 | bri1 | RICOCHET va al rival del dueno | FALLA | falla `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_grant` |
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
| PlayerBody_UpdateDead | ahb3 | BANIM_DIE_1 suena un fotograma mas tarde (0x31) | FALLA | falla `t9_partida::player_body_update_dead_caida`, `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb4 | el lanzado que choca con una pared no pasa a la animacion de pared | FALLA | falla `t9_partida::player_body_update_dead_caida`, `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb5 | BODY_ENDED con la pose 0x27 no pasa a BANIM_BLOWN_BACK_WALL_END | PASA | no corre en ningún dato LEVEL2P: en el aire con BODY_ENDED y `sel[0].anim` = 0x27: `body.sel[0].anim` no vale nunca 0x27/0x28 en ninguna traza (los lanzados contra pared tienen sel.anim 0x20/0x21) (t9r6/agente2, «sí») |
| PlayerBody_UpdateDead | ahb6 | la raiz de cada fotograma suma la mitad en x (root.x << 11) | FALLA | falla `t9_partida::player_update_dead` |
| PlayerBody_UpdateDead | ahb7 | el sonido de la caida sin inl_Rand(2) | FALLA | falla `t9_partida::player_body_update_dead_caida`, `t9_partida::player_update_dead` |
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
| Player_OnDamage | ajl4 | knockFrames 9 (constante) | FALLA | falla `t9_partida::player_on_damage_herida`, `t9_partida::player_on_damage` |
| Player_OnDamage | ajl5 | PL_HURT_HARD con el doble de herida | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl6 | la explosión divide por 2 cada 256 y no cada 128 | FALLA | falla `t9_partida::player_on_damage_explosion` |
| Player_OnDamage | ajl7 | la pieza del otro jugador queda gastada y no normal [la prueba solo mira el nativo] | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnDamage | ajl8 | el empujón no dura (knockFrames 0) [la prueba compara la constante] | FALLA | falla `t9_partida::player_on_damage_herida` |
| Player_OnTouch | ajk1 | tope del empujón 51 en vez de 50 [sobrevive esperado: el tope nunca se alcanza] | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk2 | separa hasta 600 en vez de 300 | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk3 | con dx/dz <= 0 el empujón con el signo de dx > 0 | FALLA | falla `t9_jugador::player_on_touch` |
| Player_OnTouch | ajk4 | los muertos siguen chocando (OBJ_DEAD) [sobrevive esperado en player_on_touch: la prueba hace la condición] | FALLA | falla `t9_jugador::player_on_touch` |
| Player_PickSpawnPoint | agk1 | sin la rama far==0 (ninguno lejos: el primero); esperado vive (far>0 en las 44 llamadas) | PASA | no corre en ningún dato LEVEL2P: ningún punto lejos (far == 0): 75 reapariciones en las trazas, todas con far ≥ 1 aun contando solo los puntos de salida vistos (cota inferior) (t9r6/agente2, «sí») |
| Player_PickSpawnPoint | agk2 | lejos de uno de los dos jugadores basta; esperado mata si alguna llamada tiene un punto lejos de uno y cerca del otro | FALLA | falla `t9_partida::player_new_life`, `t9_partida::player_pick_spawn_point`, `t9_partida::player_respawn` |
| Player_PickSpawnPoint | agk3 | sin posarlo en el suelo; esperado mata (39 de 44 cambian la altura) | FALLA | falla `t9_partida::player_new_life`, `t9_partida::player_pick_spawn_point`, `t9_partida::player_respawn` |
| Player_Reset | ajg1 | no reanuda los potenciadores pausados del rival [sobrevive esperado: rival no comparado] | FALLA | falla `t9_partida::player_reset` |
| Player_Reset | ajg2 | no reanuda los suyos pausados | FALLA | falla `t9_partida::player_respawn`, `t9_partida::player_reset` |
| Player_Reset | ajg3 | Powerups_Update sin flag (no acaba los que corren) | FALLA | falla `t9_partida::player_reset` |
| Player_Reset | ajg4 | no esconde el marcador | FALLA | falla `t9_partida::player_reset` |
| Player_Respawn | ahw1 | la vuelta de la partida no reinicia los potenciadores (Player_Reset en Player_NewLife) | FALLA | falla `t9_partida::player_respawn` |
| Player_Restart | ahr1 | el cargador de cada ranura empieza en 1 (ctl->clip[i] = 0) | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | ahr2 | alt == -1, la primera de ultimo recurso queda con 1 bala y no con 0 | PASA | no corre en ningún dato LEVEL2P: alt == −1: first/alt = (0,0) siempre (t9r6/agente2, «sí») |
| Player_Restart | ahr3 | first == -1, la ranura 0 queda con 5 y no con 0 | FALLA (solo sim) | la mata solo `sim::armas::pruebas::partida_nueva_con_el_garand_vacio,armas::pruebas::sin_balas_no_dispara,recogible::tests::la_municion_se_suma_hasta_el_tope`, sin datos del nativo: no corre en ningún dato LEVEL2P: first == −1: ídem (t9r6/agente2, «sí») |
| Player_Restart | ahr4 | CHEAT_AMMO al reves (municion llena sin el truco) | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | ahr5 | WEAPON_NO_CLIP, el maximo de un arma sin cargador no se pone a 0 | PASA | no corre en ningún dato LEVEL2P: arma WEAPON_NO_CLIP en el juego: la única NO_CLIP es el saludo (7), y no está en ningún juego (t9r6/agente2, «sí») |
| Player_Restart | m3b | el cargador a 1 en vez de vacío | FALLA | falla `t9_level2p::player_restart`, `t9_level2p::partida_dos_jugadores` |
| Player_Restart | m3c | ammoMax 1 para las armas sin cargador | PASA | no corre en ningún dato LEVEL2P: ídem: ídem (t9r6/agente2, «sí») |
| Player_SelectWeapon | ajo1 | al salir de la mira, zum a la mitad [sobrevive esperado: zoom no comparado] | PASA | corre, pero da lo mismo con los datos: cambiar de arma con la mira y zoom ≥ 800: la rama corre 4 veces (modos_12_2/3 @123 y @379), siempre con zoom 408: 408>>2 y 408>>1 quedan en 400 (t9r6/agente2, «sí (corre, equivalente solo con estos datos)») |
| Player_SelectWeapon | ajo2 | PVAR_EMPTY al revés [sobrevive esperado: vars no comparadas] | FALLA | falla `t9_level2p::player_select_weapon` |
| Player_SelectWeapon | ajo3 | agachado toma la altura del modelo | FALLA | falla `t9_level2p::player_select_weapon` |
| Player_SelectWeapon | ajo4 | daño del culatazo + 1 | FALLA | falla `t9_level2p::player_select_weapon`, `t9_level2p::player_restart` |
| Player_SelectWeapon | ajo5 | no quita PL_AIMING [sobrevive esperado: flags no comparadas] | FALLA | falla `t9_level2p::player_select_weapon`, `t9_level2p::partida_dos_jugadores` |
| Player_SetCrouching | ahc1 | montado en algo (hParent) tambien cambia la altura | PASA | no corre en ningún dato LEVEL2P: montado (hParent ≠ 0): 252 llamadas, hParent = 0 siempre (también en las trazas) (t9r6/agente2, «sí») |
| Player_SetCrouching | ahc2 | los ejes a la mitad y no a la cuarta parte (SET_SHR 2) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetCrouching | ahc3 | sin padre, el centro de la esfera no baja a los pies | FALLA | falla `t9_level2p::player_set_crouching` |
| Player_SetStanding | ahs1 | la meta del ojo de pie una unidad mas abajo (eyeHeightGoal -0xF0) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | ahs2 | los ejes de andar y de lado no vuelven a su escala (CtlAxisSetScale SET_RESET) | FALLA | falla `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | ahs3 | no se quita PL_CROUCHED | FALLA | falla `t9_level2p::player_set_standing`, `t9_level2p::partida_dos_jugadores` |
| Player_SetStanding | m3g | sigue agachado (PL_CROUCHED) | FALLA | falla `t9_level2p::player_set_standing`, `t9_level2p::partida_dos_jugadores` |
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
| T9H | h1 | la voz de enfundar con alcance 1 | FALLA | falla `t9_level2p::player_select_weapon` |
| T9H | h10 | el anuncio del recogible con variación de tono 0x1998 | FALLA | falla `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_announce`, `t9_recogibles::powerup_on_touch_achilles`, `t9_recogibles::powerup_on_touch_blink`, `t9_recogibles::powerup_on_touch_force`, `t9_recogibles::powerup_on_touch_damage_up`, `t9_recogibles::powerup_on_touch_freeze`, `t9_recogibles::powerup_on_touch_fire_rate`, `t9_recogibles::powerup_on_touch_random`, `t9_recogibles::powerup_on_touch_reverse`, `t9_recogibles::powerup_on_touch_slow`, `t9_recogibles::powerup_on_touch_swap_ammo`, `t9_recogibles::powerup_on_touch_ricochet`, `t9_recogibles::powerup_on_touch_drop`, `t9_recogibles::powerup_on_touch_health` |
| T9H | h11 | el grito de la muerte con volumen 0x2_0001 | FALLA | falla `t9_partida::player_start_death` |
| T9H | h12 | el aire de la muerte con variación de tono 0x1998 | PASA | no corre en ningún dato LEVEL2P: SND0_AIR solo suena con el cuerpo lanzado con POWER_AIR, y eso no pasa en ninguna muerte: 0 de 54 (ver ahk3) |
| T9H | h13 | el disparo nunca puede soltar casquillo | FALLA | falla `t9_partida::player_fire` |
| T9H | h14 | las armas silenciosas también sueltan casquillo | PASA | no corre en ningún dato LEVEL2P: ningún disparo con un arma silenciosa ni con el saludo (player_fire: 81 disparos, 0 con un arma que no puede soltar casquillo; ninguno de los 5 juegos de armas lleva la 9 ni la 7, ver aje1 y aje2) |
| T9H | h2 | la voz de enfundar sin emisor | FALLA | falla `t9_level2p::player_select_weapon` |
| T9H | h3 | la partida con la tabla de armas de LEVEL | FALLA | falla `t9_recogibles::powerup_on_touch_ammo`, `t9_recogibles::powerup_on_touch_drop` |
| T9H | h4 | el quejido de la partida del banco 4 para los dos | FALLA | falla `t9_partida::player_on_damage_voces` |
| T9H | h5 | el quejido de la partida con variación de tono 0x1998 | FALLA | falla `t9_partida::player_on_damage_voces` |
| T9H | h6 | las voces del locutor se pierden en paso_sonidos | FALLA | falla `t9_partida::sound_queue_update` |
| T9H | h7 | el disparo con variación de tono 0x1801 | FALLA | falla `t9_partida::player_throw_grenade_voz`, `t9_partida::player_fire` |
| T9H | h8 | las voces del cuerpo con tono 0x8001 | FALLA | falla `t9_partida::player_body_update_dead_caida`, `t9_partida::player_update_dead` |
| T9H | h9 | la recarga del recogible con tono 0x7FFE | PASA | fuera de T9: la línea cambiada (recogible.rs:395) es la recarga de la recogida de campaña (r.partida falso); la de la partida es dar_municion (recogible.rs:436), y la misma mutación allí falla en powerup_on_touch_ammo y powerup_on_touch_drop (t9h/h9b.log) |
| T9R7 | q1 | la voz de enfundar con volumen 0x1_0001 | FALLA | falla `t9_level2p::player_select_weapon` |
| T9R7 | q10 | al pulsar, la carga empieza en 1 | FALLA | falla `t9_partida::player_update_retroceso_y_carga` |
| T9R7 | q11 | el empujón frena un octavo de la velocidad y no un cuarto (x) | PASA | no corre en ningún dato LEVEL2P: obj.vel.x es 0 en todos los datos del empujón (solo cambia z); razón aceptada en T9R.md |
| T9R7 | q12 | el anuncio dura un paso más (>) | PASA | fuera del oráculo: es la duración del texto del anuncio en el HUD (dibujo, P); razón aceptada en T9R.md |
| T9R7 | q13 | las dos muestras de la caída cambiadas | FALLA | falla `t9_partida::player_body_update_dead_caida`, `t9_partida::player_update_dead` |
| T9R7 | q14 | APUNTAR_TIRO no dispara a la mira | FALLA | falla `t9_partida::projectile_create_a_la_mira` |
| T9R7 | q15 | el que acaba de morir (muerte 1) ya no choca | PASA | no corre en ningún dato LEVEL2P: el jugador con muerte 1 en la pasada de choques solo sale de una muerte dentro de Player_Update (la caída fuera del mundo); en los 4 pasos de muerte con choque (toque_12_2_1663@1660, pausa_12_5_2075@2075, toma@633, toque@4658) el Obj_Hurt llega en Obj_CollideAll del paso anterior, así que el port ya tiene muerte 2 (t9h/q15.py, q15.txt); 0 de 355107 pasos de vectores_t9 y 0 de 1381647 de oraculo_moh con Obj_Hurt antes de Obj_CollideAll (t9h/caida_mundo.py) |
| T9R7 | q16 | el retroceso del cohete con la escala + 1/4096 | FALLA | falla `t9_partida::projectile_create_retroceso` |
| T9R7 | q2 | la voz de enfundar con otra variación de tono (0x3330) | FALLA | falla `t9_level2p::player_select_weapon` |
| T9R7 | q3 | la voz de enfundar sin sus banderas | PASA | no corre en ningún dato LEVEL2P: las banderas de la voz de enfundar solo las pone un arma silenciada ((banderas >> 3) & 2) y ni la 9 ni la 7 están en ninguno de los 5 juegos de armas (ver aje1, aje2, h14); razón aceptada en T9R.md |
| T9R7 | q4 | cabeceo con andar también en APUNTAR_PRECISION sin apuntar (<=) | PASA | equivalente: en el modo 2 (CMODE_AIM_SNIPER) siempre se apunta, así que «sin apuntar» no se da; razón aceptada en T9R.md |
| T9R7 | q5 | al volver pierde la burla él y no el rival | FALLA | falla `t9_partida::player_respawn` |
| T9R7 | q6 | la granada que choca se pone 6/1024 del eje atrás y no 5/1024 | FALLA | falla `t9_partida::player_throw_grenade_colocar` |
| T9R7 | q7 | la granada bajo el suelo con la subida limitada a 0x38 | FALLA | falla `t9_partida::player_throw_grenade_colocar` |
| T9R7 | q8 | el retroceso baja 0x8000 por paso | FALLA | falla `t9_partida::player_update_retroceso_y_carga` |
| T9R7 | q9 | el retroceso negativo sube 0x2000 | FALLA | falla `t9_partida::player_update_retroceso_y_carga` |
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

`t9h\csv\act.py` trabaja sobre la copia de antes (`t9h\csv\funciones_antes.csv`) y no toca `revision_excepcion` ni
`revisada_por`. Cambian 27 filas T9, y el veredicto de T9 en `tandas.csv` queda vacío. `comprobar_funciones.py` da OK.

| función | resultado | qué cambia |
|---|---|---|
| Player_OnTouch | igual | la pareja con el muerto y las llamadas con otros objetos (8a4f32e); sin la nota «Sin dato del nativo» |
| Player_HolsterWeapon | igual | la voz entera (8a4f32e, f82293d) |
| Player_Fire | igual → **arreglado** | el arreglo 1 (5d95517), la voz del disparo y el casquillo (9ab5835, 7322275) |
| Powerup_OnTouchAmmo | igual → **arreglado** | el arreglo 1, la recarga y el anuncio sin tolerancia (0d63eff) |
| Player_OnDamage | arreglado | el arreglo 2 (530cb4c), `player_on_damage_voces` (9ab5835) |
| SoundQueue_Update | arreglado | el arreglo 3 (ea05e69), sus 3 voces en `Mundo::sonidos` (9ab5835) |
| Player_ThrowGrenade | arreglado | `player_throw_grenade_voz` |
| Player_StartDeath, PlayerBody_UpdateDead, Player_UpdateDead | arreglado | sus voces |
| Player_SelectWeapon | arreglado | la voz de sacar el arma (`sonido_sacar`) |
| Powerup_Announce, Powerup_OnTouchHealth y los 14 `Powerup_OnTouch*` con anuncio | igual o arreglado | su voz |

## Decisiones tomadas sin preguntar

- **Arreglo la tabla de armas** en vez de dejar la diferencia apuntada. El agente de `t9_recogibles` la encontró y la
  toleraba (`es_recarga_del_modelo`, que contaba «snd distinto» y «bank distinto»). He quitado la tolerancia en el
  mismo REHAZ: `powerup_on_touch_ammo` compara ahora la recarga estricta y exige `snd` ≥ 280 y `bank` ≥ 150.
- **El quejido y el locutor**, que encontró el agente de `t9_partida`, también se arreglan aquí, cada uno en su commit.
  El agente dejó escrita la comparación estricta, que fallaba hasta los arreglos.
- **El locutor sigue con la bandera de voz plana** (ver el arreglo 3): el `.estado` de `level2p_12_1` apunta la
  diferencia del comparador.
- **El casquillo se compara por la condición y no por la tirada**: la tirada la cambia la divergencia declarada de los
  generadores. Se exigen las dos salidas, 30 o más sueltos y 10 o más sin soltar.
- **No toco el `previo` del cohete ni el paso de la muerte (q15)**: medidos, no cambian nada (ver «Las dos
  observaciones»).
- **Las mutaciones se repiten todas** (las 370) a la HEAD final, no solo las vivas, porque esta ronda cambia el port
  en tres sitios.
- **Los textos de q1-q3, h1 y h2** se adaptan a `sonido_sacar` (f82293d saca la voz de enfundar a esa función, con el
  mismo cálculo): `t9h\mias8.py`.
- **Dos agentes de apoyo** para el barrido de voces, uno por archivo de pruebas (`t9_recogibles`/`t9_level2p` y
  `t9_partida`), con la nota de contexto `t9h_voces_brief.md` en la carpeta de notas. He revisado sus cambios, sus
  mutaciones y sus cifras, y los commits los he hecho yo.

## Los commits uno a uno

Cada commit, por sí solo, en un worktree aparte (`t9h\commits.sh`, `worktrees\T9H_c`, su propio target, perfil
`pruebas`). En cada uno corren:

- `cargo fmt --check`, `clippy --workspace --all-targets -D warnings` y `clippy` para `wasm32-unknown-unknown`;
- las pruebas del espacio sin `app` ni `oraculo`, y las de `oraculo` (biblioteca, binarios y `grabaciones`);
- `t6_m05` y las cuatro t9 (`t9_level2p`, `t9_jugador`, `t9_recogibles`, `t9_partida`);
- `replay todas` y `replay oraculo`;
- `git status` (árbol limpio).

`app --lib` va aparte, al final y sola. **Los 9 commits dan 0 en todo** (`t9h\commits\estado.txt`, con un registro por
commit y paso en `t9h\commits\<commit>\`), y ninguno deja el árbol sucio. Hubo una sola caída: `app --lib` en `530cb4c`, con STATUS_HEAP_CORRUPTION (0xc0000374, el cuelgue intermitente de
`app` que ya apuntaron las rondas anteriores; `t9h\commits\530cb4c\app_lib.log`). Repetida sola tres veces en ese
commit, da **33 de 33 las tres** (`t9h\app_lib.txt`).

Los commits de `sim` que solo sacan código (`f82293d`, `cc0cb09`) no cambian el comportamiento: en cada uno las 20
grabaciones de regresión son iguales y las 30 del oráculo no cambian. Los tres arreglos fallan su prueba sin ellos (h3,
h4-h5 y h6, apartado «Mutaciones»).

## Verificación

`bash t9h/verif_wt.sh 7322275 v nativo`, en un worktree limpio a `7322275` (`worktrees\T9H_v`, ya quitado) con su
propio target, sin nada más compilando a la vez. Los registros están en `oraculo_moh\t9h\verif` (`estado.txt`).
**Todo da 0:**

- fmt, clippy (`--workspace --all-targets -D warnings`) y clippy de wasm32;
- pruebas del espacio: 326 pasan; `oraculo` (las de la biblioteca): 21;
- T1 a T8 con sus vectores;
- `t9_jugador` 21, `t9_level2p` 18, `t9_partida` 34 y `t9_recogibles` 37, ninguna «saltada»;
- `replay` de todas las grabaciones: 20, 0 distintas; `replay oraculo`: 30, 0 cambian respecto a su `.estado` (el de
  `level2p_12_1` es el que guarda ea05e69);
- `comprobar_funciones.py`: OK, con el CSV nuevo;
- `tools/nativo`: fmt, clippy y test (45).

`app --lib` aparte, solo (`cargo test -p app --lib` en un worktree a `7322275`, con el mismo target): **33 de 33
cinco veces seguidas** (`t9h\app_lib.txt`, `app_lib_7322275_1..5.log`). Las mismas 33 pasaron dentro de las pruebas
del espacio de la verificación.

## Cómo comprobar cada error

Con las variables de siempre (`CARGO_TARGET_DIR`, `ORACULO_VECTORES=...\vectores_t9`, `OPENPATTERSON_DISC`):

- **E1:** `cargo test --profile pruebas -p oraculo --test t9_jugador player_on_touch -- --nocapture` dice cuántas
  llamadas hay con el 0 muerto y cuántas a menos de 300. Con ajk4 aplicada (`python t9h\mut.py ajk4`), falla en
  pausa_12_5_2075, llamada 10.
- **E2:** `... --test t9_jugador player_holster_weapon -- --nocapture` cuenta los campos comparados. q1 falla.
- **Los arreglos:** revertir `5d95517`, `530cb4c` o `ea05e69` y correr `t9_partida` o `t9_recogibles` (ver «Los tres
  arreglos del port»). O sus mutaciones h3, h4-h5 y h6.
- **La tabla de mutaciones:** `python t9h\tabla.py` la rehace desde `t9h\mut1..3\resumen.txt`, con las razones de
  `t9h\razones.txt`.

## Qué probar jugando

- **En una partida a dos, disparar la Colt, la Thompson o el BAR y coger munición:** suenan los disparos y las
  recargas de LEVEL2P (banco 2), no los de la campaña.
- **Recibir balazos:** a veces el personaje se queja con su propia voz.
- **Al empezar la partida:** se oye el locutor con las tres voces del anuncio.
