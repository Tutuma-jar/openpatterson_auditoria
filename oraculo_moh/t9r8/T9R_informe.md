# T9R (octava revisión): T9 rehecha por séptima vez (M08 y M09, LEVEL2P)

## Criterio aplicado

Lo decidió Pablo (mensaje de la orquestadora, recibido después de la primera versión de este informe), y prevalece sobre
`prompts/T9R.md`:
- **Bloqueante** (cuenta para SE REHACE): un fallo del port (se comporta distinto del nativo o del decomp), o una
  afirmación falsa del informe o del CSV: una fila «igual» que no lo es, un arreglo sin prueba que falle sin él, una
  rama «no corre» que sí corre o una verificación que no da 0.
- **Observación** (no bloquea): un hueco de cobertura sin fallo detrás. Si un hueco podía esconder un fallo, lo he
  medido.
- **Alcance:** E1 y E2 de la 7.ª revisión, los 9 commits nuevos con sus tres arreglos, la verificación completa y la
  de cada commit, la muestra del 10 % y las excepciones. Mutaciones solo sobre el código nuevo y una muestra de las
  vivas (las seis nuevas incluidas).
- **Tope:** esta es la última ronda de T9 con revisión completa.

**Con este criterio no queda ningún bloqueante: VEREDICTO OK.** Los tres hallazgos que la primera versión daba como
errores (E1 a E3, abajo con su detalle) pasan a observaciones:
- **E1, el casquillo de `Player_Fire`** (tono y posición sin comparar): lo he medido, y el port coincide con el nativo.
  - El tono del port es la constante 0x1_4000, igual que el 81920 que deja el nativo en los 37 casquillos con datos.
  - La posición es la del tirador al final del paso en los 36 casquillos que tienen `jugadores.txt`
    (`t9r8\casquillo_pos.py`, `casquillo_pos.txt`), que es la que `partida_dos_jugadores` ya compara con el port.
  - Es un hueco de cobertura sin fallo detrás.
- **E2, q1-q3, h1 y h2 miden la voz de sacar el arma:** la conclusión de T9.md (E2 de la 7.ª cerrado) es cierta.
  Medidas sobre la voz de enfundar real, q1o, q2o, h1o y h2o fallan en `player_holster_weapon`, y q3o vive con la
  misma razón. Es un texto inexacto de la tabla.
- **E3, la razón de h12 cita el aire de la muerte y no el del salto:** que no corre es cierto (0 saltos con AIR, la
  razón de ajc3). Es un texto inexacto.

Los apartados de abajo son los de la primera versión. Donde dicen «error», léase «observación».

Todo lo demás está bien:
- **E1 y E2 de la 7.ª revisión, cerrados.** ajk4 falla con datos del nativo en `player_on_touch` (pausa_12_5_2075,
  llamada 10). El volumen de la voz de enfundar (q1o, sobre `sonidos_guardar_recargar`) falla en
  `player_holster_weapon`, y también el tono (q2o), el alcance (h1o) y el emisor (h2o).
- **Los tres arreglos siguen al C, y su prueba falla sin ellos:**
  - 5d95517 (`g_Weapons` de LEVEL2P en 0x8008F920): h3 falla;
  - 530cb4c (el quejido del banco del jugador, player.c:2103): h4, h5 y r8c12 (530cb4c deshecho) fallan;
  - ea05e69 (el locutor, main_loop.c:206): h6 falla.
- **Las vivas de la tabla** (q3, q4, q11, q12, h9, h14 y q15) viven, y sus razones se sostienen. La de h12 no (E3).
- **Muestra del 10 %, excepciones y `comprobar_funciones.py`:** bien.
- **La verificación completa a 7322275 da 0, también `app --lib` (33).** Los 9 commits pasan cada uno por sí solo.

Revisado:
- `8a4f32e..7322275` (9 commits sobre e4d6724);
- `T9.md` (370 mutaciones), `T9R.md` de la 7.ª revisión (renombrado a `T9R_7.md`) y `traspaso\T9R.md`;
- `funciones.csv`, `tandas.csv` y `estado.md`;
- los guiones y datos de `oraculo_moh\t9h` y `vectores_t9`.

## Cómo se ha hecho

- **Solo lectura.** No he tocado el checkout del repo ni he hecho commits en él. No he mirado nada de
  moh99_native_making. El decomp lo he leído en local.
- **Worktrees `--detach` en `oraculo_moh\worktrees\`**, todos quitados al acabar:
  - `T9R8`: la verificación, sola;
  - `T9R8_muta` y `T9R8_mutb`: las cadenas de mutaciones (la C, en `T9R8_muta` tras la A);
  - `T9R8_c`: los commits uno a uno.
- **Builds** en `target_revision` (verificación), `target_revision_nativo`, `target_revision_c` (commits) y
  `t9r8\target_muta`/`target_mutb`.
- **Guiones y registros** en `C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9r8\`:
  - `verif.sh`, `verif\` y `verif.out`: la verificación;
  - `mut.py`: el de `t9h` con mis rutas, más mis r8c1-r8c12 y q1o, q2o, q3o, h1o y h2o;
  - `lista_a/b/c.txt`, `muta\`, `mutb\` y `mutc\` (`resumen.txt` y un `<id>.log` por mutación), `mut_resumen.txt`;
  - `r8c1_resto.sh` y `resto\`: r8c1 y r8c2 frente a t2, t3, t7 y `replay`;
  - `casquillo.py` y `casquillo.txt`: el tono y la posición de los casquillos en los datos;
  - `commits.sh`, `commits\` (`estado.txt` y `<commit>\*.log`) y `commits.out`;
  - `muestra.txt`: la muestra;
  - `csv_t9r8.py`, `funciones_antes_t9r8.csv` y `tandas_antes_t9r8.csv`: el cambio de los CSV y las copias de antes.
- **Sin subagentes.** Todo lo he medido y corrido yo.

## Errores de la primera versión (con el criterio nuevo, observaciones)

### E1. El casquillo de `Player_Fire`: ni el tono ni la posición se comparan

**El C.** `Player_Fire` (level2p/player.c:2521-2524) hace `DelayedSound_Create(obj, &obj->pos, 0x14000)`.
`DelayedSound_Create` (level/delayed_sound.c:24-52) guarda `pitch` en `ctl->pitch` y la posición en `other->pos`. Con
ese tono y desde ese sitio suena el casquillo al cabo de 8 a 23 pasos (`DelayedSound_Update`).

**El port.** `Mundo::sonido_disparo` (proyectil.rs:1584-1586) hace `self.casquillo(pos, 0x1_4000)`, con `pos` la del
tirador.

**Qué compara la prueba.** `t9_partida::player_fire` (7322275) mira solo si el nativo crea el casquillo
(`g_NumDelayedSounds` sube) y si el port puede soltarlo (`casquillo_al_disparar`). No mira qué tono ni qué posición
deja. La prueba de T7 (`t7_m06::delayed_sound_create`) toma el tono del argumento del nativo, así que tampoco ve la
constante de esta llamada. El informe da por no comparables la tirada y la espera, pero no dice nada del tono ni de la
posición.

**El dato está en `vectores_t9`** (`t9r8\casquillo.py`, `casquillo.txt`):
- 44 casquillos creados en las llamadas de `Player_Fire`;
- en 37, el objeto nuevo trae `ctl.pitch: … -> 81920` (0x14000) y `pos.x/y/z`, que son los de `*obj.pos` del tirador;
- en los otros 7 el hueco ya tenía esos valores.

Ejemplo: bazuca_12_3_1432, llamada 9 (paso 1432), `obj[00C4002A].ctl.pitch: 0 -> 81920` y
`pos.x: 2334 -> -347130391`, que es `*obj.pos.x`.

**Lo medido:**
- **r8c1** (`self.casquillo(pos, 0x1_4001)`) **vive** con las cuatro t9 y `sim` (`mutb\r8c1.log`). También con
  t2_m02, t3_m01 y t7_m06 con sus vectores (`resto\estado.txt`). En `replay oraculo` solo cambia la cuenta de sonidos
  iguales de `nivel_7_1`, que es LEVEL (1374 → 1373). Ninguna corrida LEVEL2P cambia.
- **r8c2** (la posición con x + 1) **vive** con las cuatro t9, `sim`, t2, t3, t7 y `replay oraculo`.
- Las dos cambian `replay todas`, pero eso es la regresión del port frente a sus propias grabaciones, no un dato del
  nativo.

**Qué hay que hacer:**
1. Sacar el tono del casquillo (y la posición que usa) de `sonido_disparo` a algo que la prueba pueda llamar, como se
   hizo con `casquillo_al_disparar`.
2. En `player_fire`, cuando el nativo crea el casquillo, comparar `ctl.pitch` y `pos` del objeto nuevo con lo que
   pasaría el port.
3. Que r8c1 y r8c2 fallen con datos del nativo.

### E2. q1, q2, q3, h1 y h2 mutan la voz de sacar el arma, no la de enfundar

**Qué dicen T9.md y `t9h\mias8.py`:** «La voz de enfundar está ahora en `sonido_sacar` (mundo.rs, commit f82293d): q1-q3
con el texto nuevo». Y en E2: «q1 falla (volumen 0x1_0001), y también q2, h1 (alcance 1) y h2 (sin emisor)».

**Por qué no es así.**
- f82293d saca a `sonido_sacar` la voz de **sacar** el arma (`Player_SelectWeapon`, la que antes estaba en línea en
  `Mundo::paso`).
- La voz de **enfundar** sigue en `sonidos_guardar_recargar` (mundo.rs:105-110), que es lo que llama
  `player_holster_weapon`.
- Las dos voces tienen los mismos números (0x10000, 0x8000 y 0x3334), y por eso el texto de `SAC` aplica.
- Así que las cinco fallan en `t9_level2p::player_select_weapon` y no en la prueba de enfundar (`muta\q1.log`,
  `muta\q2.log`).

**Lo medido con las mismas cinco sobre la voz de enfundar** (`mutc\`):
- q1o, q2o, h1o y h2o **fallan** en `t9_jugador::player_holster_weapon`;
- q3o **vive**, con la razón de q3: las banderas son 0 en las 8 llamadas que las escriben, porque ningún juego de
  armas lleva un arma silenciada.

Así que E2 de la 7.ª revisión está cerrado. Lo que está mal es que la tabla y el informe lo prueban con otra voz.

**Qué hay que hacer:**
- Que q1, q2, q3, h1 y h2 vayan sobre `sonidos_guardar_recargar` (las q1o-h2o de `t9r8\mut.py` valen).
- Si se quiere conservar las de `sonido_sacar`, darles otro id y otro texto («la voz de sacar el arma …»).
- Corregir la frase de `mias8.py` y de T9.md.

### E3. La razón de h12 es la de otra rama

**Qué dice la tabla:** h12 («el aire de la muerte con variación de tono 0x1998») «no corre en ningún dato LEVEL2P:
SND0_AIR solo suena con el cuerpo lanzado con POWER_AIR, y eso no pasa en ninguna muerte: 0 de 54 (ver ahk3)».

**Por qué no es así.**
- SND0_AIR suena en dos sitios del C: el cuerpo lanzado con POWER_AIR (level2p/player.c:579) y el **salto** con
  POWER_AIR (player.c:1208).
- h12 cambia partida.rs:798, `cerrar_paso_jugador` con `salto_aire`, que es el salto. El aire de la muerte del port
  está en jugador.rs:1319, y ninguna mutación lo toca.
- La mutación sigue sin poder verse, pero por la razón de ajc3: hay 0 saltos con AIR en los datos (ni un cambio de
  `vel.y` ni de `onGround` con el potenciador). En `vectores_t9` no hay ninguna voz 46 (SND0_AIR) que no sea el
  anuncio del potenciador.

**Qué hay que hacer:** que la razón y el nombre de h12 digan «el aire del salto» y remitan a ajc3. Si se quiere
cubrir el aire de la muerte, una mutación aparte en jugador.rs:1319, que vivirá con la razón de ahk3.

## Comprobaciones pedidas

### 1. E1 y E2 de la séptima revisión

- **E1 (ajk4) cerrado.** La prueba nueva (`player_on_touch`, 8a4f32e) aplica la decisión del port a la pareja en las
  llamadas del jugador 1 con el 0 muerto. Salida a 7322275: 4627 llamadas entre jugadores, 80 con un muerto, 24 del 1
  con el 0 muerto, 19 a menos de 300, y 1475 con otros objetos. ajk4 falla con datos del nativo
  (`muta\ajk4.log`). Coincide con el C:
  - `Player_StartDeath` quita el `onTouch` (player.c:286);
  - `Player_OnTouch` solo resuelve con `obj` el jugador 0.
- **q15 (el paso de la muerte)** vive, y la razón medida se sostiene: los 4 pasos de muerte con choque reciben el
  golpe en la pasada de choques del paso anterior.
- **E2 cerrado,** pero ver E2 de esta revisión: la prueba compara la voz de enfundar campo a campo, con `baseVolume`
  en 75 llamadas, y q1o falla.

### 2. Los tres arreglos del port, frente al decomp

**5d95517, `g_Weapons` de LEVEL2P.**
- **El C.** `config/symbols.level2p.txt:375` dice `g_Weapons = 0x8008F920`: 13 entradas de 0x44, las mismas que la
  de LEVEL en 0x80093640. LEVEL2P la usa en `Player_Fire` (player.c:2446, 2508-2519) y en `Player_Restart`
  (main_loop.c:297-323).
- **El port:** `Tables2p::weapons` la lee con `armas::weapon` (sin el texto de la munición). `game::escenario::armas`
  la usa en los mapas de partida, para el índice y para todos los campos de `DefArma`. Ningún otro sitio lee
  `tablas.weapons`.
- **El daño:** cambia en las armas 2, 3, 5, 10 y 11. Las granadas y el bazuca no lo usan (`Grenade_Create` y
  `Rocket_Create` no toman daño), y del francotirador y el BAR no hay disparos. Se sostiene.
- **La prueba:** h3 (la tabla de LEVEL, es decir, el código de antes) falla en `powerup_on_touch_ammo` y
  `powerup_on_touch_drop`.

**530cb4c, el quejido.**
- **El C** (player.c:2101-2103): `if ((rand() * 100) >> 15 < 30) Sound_Play(ctl->pad + 4, (rand() * 3) >> 15, self,
  0x10000, 0, 0x8000, 0x1999, …)`, con `pad` 0 o 1 según el jugador (player.c:1877-1879).
- **El port**, con `esc.partida.activa`: `Sonido::new(4 + i, hasta(3), …, 0x1_0000).tono(0x8000, 0x1999)`. Los dos
  `rand` van en el mismo orden. Sigue al C.
- **La prueba:** fallan h4 y h5, y r8c12 (el arreglo deshecho, `if false &&`). También mis r8c3 a r8c6 (el golpe de
  bala, el culatazo, el 30 % y las tres muestras), todas en `player_on_damage_voces`.

**ea05e69, el locutor.**
- **El C:** `SoundQueue_Update` va lo primero de cada vuelta del bucle (level2p/main_loop.c:206).
- **El port:** guarda las voces que deja `partida_antes` y las pone delante tras `paso_sonidos`. Sigue al C.
- **La prueba:** h6 (las voces se pierden, el código de antes) falla en `sound_queue_update`.
- **El orden.** r8c9 (las voces del locutor detrás de las del paso) vive. Es solo el orden dentro de
  `Mundo::sonidos`, que la aplicación usa para repartir las voces: va como observación.

### 3. La tabla de mutaciones

He repetido todas las vivas nuevas (q3, q4, q11, q12, h9, h12 y h14) y q15 con las cuatro t9 y `sim`. **Todas
viven** (`mutb\`, `muta\q15.log`). Sus razones:

| id | razón de T9.md | juicio |
|---|---|---|
| q3 | las banderas solo las pone un arma silenciada | se sostiene (pero muta la voz de sacar: E2; q3o, la de enfundar, vive igual) |
| q4 | el modo 2 siempre apunta | se sostiene (`Player_GetCtlMode`, player.c:1610) |
| q11 | `vel.x` del jugador vivo es 0 en el empujón | se sostiene: el empujón va en `Player_Update` (player.c:1286-1301), solo con el jugador vivo, cuya `vel.x` no se toca |
| q12 | es el texto del anuncio | se sostiene: `Anuncio` solo lo lee el HUD (`app/hud.rs:293`); en el C es `Text_AddFading(…, 0x96, …)` (powerup.c:87) |
| h9 | es la recarga de la recogida de campaña | se sostiene: recogible.rs:395 está en la rama `!r.partida`; la de la partida es `dar_municion` |
| h12 | el aire de la muerte, 0 de 54 | **no se sostiene: E3** |
| h14 | no hay disparos con armas silenciosas | se sostiene: ningún juego de armas lleva la 9 ni la 7 |
| q15 | el golpe que mata llega en el paso anterior | se sostiene (`t9h\q15.txt`) |

Las que fallan, repetidas: ajk4, q1, q2, h3, h4, h5, h6 y h13 dan lo que dice la tabla. q1 y q2 fallan en
`player_select_weapon` (E2).

**Mis mutaciones**, sobre lo que esta ronda saca o arregla:

| id | cambio | resultado |
|---|---|---|
| r8c1 | tono del casquillo 0x1_4001 | **vive: E1** |
| r8c2 | posición del casquillo x + 1 | **vive: E1** |
| r8c3 | golpe de bala, variación 0x7FFE | falla (`player_on_damage_voces`) |
| r8c4 | culatazo recibido, variación 0x3332 | falla (ídem) |
| r8c5 | quejido el 31 % | falla (ídem) |
| r8c6 | quejido de las dos primeras muestras | falla (ídem) |
| r8c7 | disparo normal con volumen 0x1_8000 | falla (`player_fire`) |
| r8c9 | locutor detrás de las voces del paso | vive: solo el orden de `Mundo::sonidos` (observación) |
| r8c12 | 530cb4c deshecho | falla (`player_on_damage_voces`) |
| q1o, q2o, h1o, h2o | la voz de enfundar real: volumen, tono, alcance, emisor | fallan (`player_holster_weapon`) |
| q3o | la voz de enfundar real sin banderas | vive: banderas 0 en los datos (como q3) |

### 4. El barrido

He buscado partes sin comparar en las filas que cambian esta ronda y en lo que el informe da por no comparable:
- **Las voces de `g_Voices`:** `Voces::comparar` (t9_partida.rs:457-529) empareja por muestra y banco y compara los
  diez campos que trae la memoria. Las de enfundar, sacar, disparo, golpe, muerte, recogibles y locutor fallan con mis
  mutaciones.
  - `volume`, `age`, `fadeN`, `fadeI` y `x/y/z` son de la voz: se sostiene.
  - `fadeOut` de `Sound_FadeOutObj` es una divergencia declarada (`docs/divergencias.md:561`).
- **El casquillo de `Player_Fire`:** el tono y la posición no se comparan (E1). La tirada y la espera tienen la razón
  de los dos generadores.
- **La vibración de `Player_Fire` y `Player_OnDamage`:** `g_PadVib` y `g_PadVibTime` están en 81 llamadas de
  `Player_Fire`, y ninguna prueba de `tools/oraculo` mira la vibración. No lo cuento como error: es la divergencia
  declarada que T3 aceptó en `PadSetVibration` («no entra en el volcado»), y ninguna revisión la ha pedido. Va como
  observación.
- **`g_DynLight` de `Player_Fire`:** 1 llamada, la luz del cohete. Se sostiene.
- **Las ramas «no corre» de las vivas:** las he mirado en las 182 coberturas LEVEL2P de oraculo_moh.

### 5. Muestra del 10 %, excepciones y `comprobar_funciones.py`

Semilla **20261221**, con `random.Random(20261221).sample` sobre las filas T9 ordenadas por `id`, sin las 112
funciones ya vistas en las muestras de las revisiones anteriores (`t9r8\muestra.txt`).

**Las «igual» y «arreglado» (12):**

| función | prueba (salida a 7322275) | veredicto |
|---|---|---|
| LoadExtraObjDefs | 108 llamadas | bien |
| Powerup_OnTouchReverse (powerup.c:421) | 44 llamadas, 1 cogida, su voz | bien: Grant al rival, anuncio con `inList` 1 |
| Match_CharacterName (load_scene.c:861) | 52 llamadas | bien: con 0 o 1 da lo mismo (el C mira `(u8) player == 0`; el port, `k % 2`) |
| Radar_Draw | 8657 llamadas, 1807 colores | bien |
| Player_AddKills | `obj_hurt`, `player_add_kills` | bien (akk1 y akk4, «no corre», ya medidas) |
| Powerup_OnTouchDrop | 178 llamadas, 2 cogidas, 10 voces | bien |
| Powerups_ShowList (powerup.c:775) | 39 llamadas, 33 textos | bien: posición, color, apagado y nombre |
| Pickup_Create | `pickup_create` | bien |
| Pickup_FindKind (pickup.c:5) | 1145 llamadas | bien: busca en 0x2B |
| SoundQueue_Update | `sound_queue_update`, 3 voces | bien (arreglo 3) |
| Powerup_OnTouchBlink | 2 llamadas, 1 cogida | bien |
| ObjDef_InitFromTSP | 144 llamadas, 32461 hijos | bien |

**Las excepciones (12), todas aceptadas:**
- las tres «sin ejecutar» (Powerup_ShowRefused, SolidProp_Update y Player_UpdateMounted) tienen 0 llamadas en las 182
  coberturas LEVEL2P (las 1795 de SolidProp_Update en oraculo_moh son de LEVEL);
- Frame_DrawView2, DrawCtx_SetEnvs, PlayerBody_LocalMotion, Obj_TickOffscreen y Obj_InitDefaults son «sin
  equivalente» (divergencias declaradas);
- inl_TriVisible y Player_Draw son P (dibujo);
- InitNewLife y Player_ClimbLadder son «sin prueba por llamada», con su razón.

**`comprobar_funciones.py`:** OK, antes y después de mi cambio del CSV.

### 6. Verificación completa a 7322275 (`t9r8\verif\`, `tools/oraculo/verificar.sh`, perfil `pruebas`, sola)

```
fmt 0 · clippy 0 · clippy wasm32 0
pruebas del espacio (perfil pruebas, con app): 0 · oráculo (lib, bins y grabaciones): 0
t1_m13 0 · t2_m02 0 · t3_m01 0 · t4_m04 0 · t5_m03 0 · t6_m05 0 · t6_carga 0 · t7_m06 0 · t8_m07 (t8 y t8e) 0
t9_level2p 18 · t9_jugador 21 · t9_partida 34 · t9_recogibles 37 (vectores_t9): todas pasan, ninguna «saltada»
replay todas: 20, 0 distintas · replay oraculo: 30, 0 cambian respecto a su .estado
comprobar_funciones.py: RESULTADO: OK
app --lib aparte: 0 (33 pasan, sin STATUS_HEAP_CORRUPTION) · tools/nativo: fmt 0 · clippy 0 · test 0
git status: limpio · de 18:10 a 18:22
```

### 7. Los commits uno a uno (`t9r8\commits.sh`, `commits\estado.txt`)

Los 9, en `T9R8_c` con el perfil `pruebas`. Cada uno pasa:
- fmt, clippy y clippy wasm32;
- las pruebas del espacio sin el oráculo ni `app`;
- el oráculo (lib, bins y grabaciones) y `t6_m05`;
- las cuatro t9;
- `replay todas` y `replay oraculo`;
- `git status`;
- y al final, `app --lib` aparte.

**Las 126 comprobaciones dan 0** (14 por commit, `app --lib` incluido, 33 de 33 en los 9, sin STATUS_HEAP_CORRUPTION), y ninguno deja el árbol sucio. Con 5d95517 y ea05e69 pasa `replay oraculo` con el `.estado` que guarda cada uno.

## Observaciones (no son errores)

- **La vibración** del disparo y del golpe no la compara nadie, aunque está en los datos (`g_PadVib`,
  `g_PadVibTime`). Es la divergencia declarada de `PadSetVibration`, aceptada en T3, pero los valores sí se
  podrían comparar.
- **El orden del locutor** (r8c9) no lo ve ninguna prueba.
- **`Player_Fire` del port solo mira la granada** en `casquillo_al_disparar` (`!d.es_granada()`). El C no la mira,
  porque `Player_Fire` no dispara granadas. Da lo mismo.
- **Match_CharacterName** con `player` ≥ 2 daría distinto (`(u8) player == 0` frente a `k % 2`). Solo se llama con 0
  o 1.

## Decisiones tomadas sin preguntar

- **Veredicto (primera versión, antes del criterio nuevo): SE REHACE.** Con el criterio de bloqueantes, OK (arriba).
  - E1 es la clase de error que dio SE REHACE en las revisiones 4.ª a 7.ª: el dato está en `vectores_t9` (37
    llamadas), la fila (`Player_Fire`, «arreglado») lo documenta en su prueba, y el informe dice qué no se compara sin
    nombrarlo.
  - Que r8c1 cambie un sonido de `nivel_7_1` en `replay oraculo` no basta: es LEVEL, es una cuenta de sonidos iguales
    y no una comparación por llamada, y no dice nada de r8c2.
- **E2 y E3 como errores aunque no cambian el resultado.** La 7.ª revisión pedía que q1 fallara; la tabla dice que
  falla y mide otra voz. La de h12 es una razón falsa, y el encargo pide que las razones sean ciertas. Los dos se
  arreglan con un cambio de texto y una corrida.
- **La vibración no es un error:** es una divergencia aceptada en T3 que ninguna revisión ha pedido comparar.
- **Mutaciones:** he repetido las que pide el encargo (ajk4, q1, q2, h3-h6, q15), todas las vivas nuevas y h13. Las
  mías van sobre lo que esta ronda saca o arregla. No he repetido las 300 «FALLA» de la tabla.
- **Muestras:** 12 «igual» y 12 excepciones, con la semilla 20261221 y sin las 112 funciones de las muestras
  anteriores. Commits: los 9.
- **CSV** (`t9r8\csv_t9r8.py`, con copias de antes en `t9r8\`):
  - **`revisada_por`** = T9R en las 223 filas T9 (`t9r8\csv_t9r8_ok.py`, tras el criterio nuevo);
  - **`revision_excepcion`**: «aceptada (T9R 8.ª, como T9R 7.ª…)» en las 117 con excepción, con mi lectura en las 12
    de la muestra;
  - **`tandas.csv`:** T9 = OK; `estado.md`, una línea en la bitácora;
  - `comprobar_funciones.py` da OK.
- **El informe anterior** pasa a `T9R_7.md`.

## Para el REHAZ (no procede con el criterio nuevo; queda como guía si se quiere cerrar la cobertura)

1. **E1:** que se pueda llamar al tono (0x1_4000) y a la posición del casquillo de `sonido_disparo`. En
   `player_fire`, comparar `ctl.pitch` y `pos` del objeto nuevo (el que tiene `ctl.hOwner` en la llamada) con el
   port. Son 37 llamadas con datos (`t9r8\casquillo.py`). Que r8c1 y r8c2 (en `t9r8\mut.py`) fallen.
2. **E2:** que q1, q2, q3, h1 y h2 muten `sonidos_guardar_recargar` (q1o-h2o de `t9r8\mut.py`), o renombrar las de
   `sonido_sacar`. Corregir `mias8.py`, la tabla y E2 de T9.md.
3. **E3:** que la razón y el nombre de h12 digan «el aire del salto» y remitan a ajc3. Si se quiere, una mutación
   aparte para el aire de la muerte (jugador.rs:1319), que vive como ahk3.
4. Rehacer la tabla con esas filas, la verificación completa y los commits nuevos por separado.

## Qué probar jugando (LEVEL2P, dos jugadores)

Lo de T9.md vale. Además:
- **Disparar el subfusil o la Thompson junto a una pared y escuchar:** a veces, al cabo de un momento, suenan los
  casquillos al caer, más agudos que el disparo y desde donde estaba el que disparó (E1).

VEREDICTO: OK
(Con el criterio de bloqueantes: ningún fallo del port ni afirmación falsa con efecto; E1-E3 quedan como observaciones,
abajo.)

## Observaciones / pendientes de cobertura

1. El casquillo de Player_Fire no compara su tono (0x14000) ni su posición (la del tirador). Coinciden con el nativo
   (37 y 36 casquillos medidos), pero r8c1 y r8c2 viven: `cd oraculo_moh\t9r8; SUF=x python mut.py r8c1 r8c2` (con un
   worktree `worktrees\T9R8_mutx` a 7322275); `python casquillo.py` y `python casquillo_pos.py` miden el dato.
2. q1, q2, q3, h1 y h2 de t9h\mias8.py dicen mutar la voz de enfundar y mutan la de sacar el arma (sonido_sacar). Las
   de la voz de enfundar real (q1o, q2o, q3o, h1o y h2o, en t9r8\mut.py) dan lo esperado. Corregir el texto de la tabla
   cuando se toque.
3. La razón de h12 habla del aire de la muerte (player.c:579), y la mutación cambia el aire del salto (player.c:1208,
   partida.rs:798). Sigue sin correr, por la razón de ajc3.
4. La vibración (g_PadVib, g_PadVibTime) de Player_Fire y Player_OnDamage no la compara ninguna prueba: divergencia
   declarada en T3.
5. El orden de las voces del locutor dentro de Mundo::sonidos (r8c9) no lo ve ninguna prueba.
