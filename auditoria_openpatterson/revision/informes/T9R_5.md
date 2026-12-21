VEREDICTO: SE REHACE

# T9R (quinta revisión): T9 rehecha por cuarta vez (M08 y M09, LEVEL2P)

**Hay 3 errores, E1 a E3.** Los dos errores de la cuarta revisión (`T9R_4.md`) están corregidos de verdad: E2 (el
`hitFrom` por el camino del juego) entero, y E1 (`Powerups_Update`) en lo que pedía. El modo 0 de 63ee0eb tiene ya su
prueba, y la optimización de la verificación no deja de probar nada ni cambia ningún resultado. La verificación
completa a a367122 pasa entera, y los cuatro commits están sanos uno a uno. Lo que falla:

- **E1:** `Powerups_Pause` está dada por «igual», pero sus 47 llamadas de los datos tienen la lista vacía. La propia
  prueba imprime «0 potenciadores pausados». Mis mutaciones pps y ppn solo las caza una prueba unitaria de `sim`. En el
  nativo sí se pausa un potenciador que corre: `pila_12_5`, paso 2075, un dato que la tanda ya tenía. Es la misma clase
  de error que E1 de la cuarta revisión. Ha salido en la muestra del 10 %.
- **E2:** dos excepciones «sin ejecutar» se han quedado sin base con los datos de esta misma ronda.
  `Powerup_OnTouchDamageDown` y `Powerup_InitDamageDown` corren en el nativo, en el paso 633 de la corrida `pila_12_2`.
  Lo dicen las coberturas de `expira_12_2_1292` y `expira_12_2_1891`, que T9 añadió a `vectores_t9`. Sus pruebas ya
  existen, y dan 0 llamadas porque faltan los vectores.
- **E3:** `Powerups_Update` no compara lo que deshace al quitar un potenciador (`Powerup_Expire`). Mi mutación pwe (el
  port no llama a `acabar_potenciador`) pasa todas las pruebas, y en el juego dejaría los mandos al revés para siempre.
  Los datos nuevos tienen el caso: en `expira_12_2_1891`, paso 1891, se acaba un REVERSE (12) y el nativo deja los
  mandos como estaban dentro de la misma llamada.

**Lo que está bien:**
- **E2 de la cuarta revisión** (`hitFrom`). Cada golpe del nativo pasa por el daño del port: `golpe`,
  `golpe_de_explosion`, `danar` y `danar_jugador`, o `golpe_entre_jugadores`. Fallan hgj y hgm, y también mis hgv y hge.
- **E1 de la cuarta revisión** (`Powerups_Update`). Hay llamadas que descuentan (27), que llegan a 0 (3), con `flag`
  sobre uno que corre (1) y con dos en la lista (7). Lo he comprobado leyendo los vectores. Fallan pwt y pwd, y también
  mis pwp y pwz.
- **pwr:** «igual» vale para la fila. Lo razono abajo.
- **El modo 0 de 63ee0eb.** e0m falla, y también mis e0p y e0g. El balanceo de 17 unidades del modo 1 es la
  divergencia declarada, no un fallo.
- **La optimización** (6b0cf72..a367122). Mismas pruebas y mismas cuentas, mismos `replay todas` y `replay oraculo`.
- **La muestra:** 8 de las 9 «igual» bien (4 de ellas pobres) y las 12 excepciones aceptadas. La de `Pause_Update` lleva
  un matiz en su motivo.

Revisado: `fec9d66..db6df94` (4 commits sobre 2d14da7) y, encima, `8a12aa1` y `6b0cf72..a367122`, con `T9.md`,
`T9_1.md` a `T9_4.md` y `T9R_1.md` a `T9R_4.md`.

- **Solo lectura.** No he tocado el checkout del repo ni he hecho commits en él.
- **Worktrees** `--detach` en `oraculo_moh\worktrees\`. Los he quitado al acabar:
  - `T9R5`: la verificación completa, a a367122;
  - `T9R5_mut`: las mutaciones, a a367122;
  - `T9R5_c`: los commits uno a uno.
- **Builds** en `target_revision`, `target_revision_mut`, `target_revision_c` y `target_revision_nativo`.
- **Guiones y registros** en `C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9r5\`:
  - `verif.sh`, `verif\` y `verif.out`;
  - `mut.py`, `mut\` (`resumen.txt` y `<id>.log`) y `mut.out`;
  - `commits.sh`, `commits\` (`resumen.txt`, `resumen_app.txt` y `<commit>\*.log`), `commits.out` y `commits_app.out`;
  - `listas.py` y `listas.txt`: las listas de `Powerups_Update` en las carpetas `expira_*`;
  - `muestra.py` y `muestra.txt`: la muestra;
  - `sin_ejecutar.py` y `sin_ejecutar.txt`: las «sin ejecutar» frente a las 50 coberturas;
  - `csv_t9r5.py`, `funciones_antes_t9r5.csv` y `tandas_antes_t9r5.csv`: el cambio de los CSV y sus copias de antes.
- **No he mirado nada de moh99_native_making.** El decomp lo he leído en local.

## Errores

### E1. Powerups_Pause dada por «igual» sin comparar nada de lo que hace

**El C** (level2p/powerup.c:1008-1025). `Player_StartDeath` la llama con el rival del que muere (player.c:316). Pone en
negativo el tiempo de cada potenciador que corre (`time > 0`), y si alguno cambia redibuja la lista.

**El port:** `DelJugador::pausar` (partida.rs:407), desde `empezar_muerte` (partida.rs:809). Leyendo el código, hace lo
mismo (la redibujada es dibujo).

**Los datos.** `vectores_t9/*/vectores/Powerups_Pause.txt` tiene 47 llamadas en 31 corridas, y las 47 llevan
`*obj.ctl.numPowerups=0`. Las coberturas dan 66 en total: el registro no corta, es que ninguna corrida de
`vectores_t9` tiene al rival con potenciadores al morir.

**En el nativo sí pasa.** La traza de `t9e\pila\pila_12_5\tramo.traza` dice:

| paso | qué pasa |
|---|---|
| 2074 | el jugador 0 queda con `health = 0` |
| 2075 | `Player_StartDeath` (`respawnTime = 2375`): el rival (`obj[00050004]`) pasa su `powerups[0].time` de 1039 a −1038 |

Es decir, `Powerups_Update` descuenta y `Powerups_Pause` lo niega. Es la corrida de la que salen
`expira_12_5_2729` y `expira_12_5_3167`.

**La prueba.** `t9_partida::powerups_pause` (t9_partida.rs:1432) compara la lista de después, pero:
- no exige que se pause ninguno;
- con los datos de ahora imprime `powerups_pause: 0 potenciadores pausados`.

**Mutaciones** (cada una corre enteras `t9_recogibles`, `t9_level2p`, `t9_partida`, `t9_jugador` y las de `sim`):

| id | cambio (partida.rs:409-410) | resultado |
|---|---|---|
| pps | `x.tiempo = -x.tiempo` → `x.tiempo = 0` | solo falla `sim::partida::tests::con_el_rival_muerto_se_pausan`, sin datos del nativo |
| ppn | no pausa ninguno (`if x.tiempo > 0 && false`) | ídem |

Es lo mismo que pwd en la cuarta revisión: solo lo caza una prueba unitaria de `sim`, y E1 de aquella revisión lo
trataba como error.

**Qué hay que hacer:**
1. Sacar vectores de `Powerups_Pause` con `--vectores-pasos` alrededor del paso 2075 de la grabación de `pila_12_5`,
   como en `t9e\expira.sh`, con su `Player_Init.txt`. Si hay más casos, mejor.
2. Exigir en `powerups_pause` que se pause alguno (`pausados > 0`).
3. Que pps y ppn fallen con datos del nativo.

### E2. Dos excepciones «sin ejecutar» sin base con los datos de esta ronda

**Los datos.** He vuelto a pasar las 37 filas «sin ejecutar» de T9 frente a las coberturas de `vectores_t9`, que ahora
son 50 (`t9r5\sin_ejecutar.txt`). Dos tienen llamadas, las dos en las carpetas que añadió esta ronda (la grabación
`pila_12_2`), en el paso 633:

| fila | llamadas | qué más hay en ese paso (`expira_12_2_1292.llamadas.txt`) |
|---|---|---|
| `Powerup_OnTouchDamageDown` (powerup.c:279) | 2 | `Powerup_CanTake` 2, `Powerup_Grant` 1, `Powerup_Announce` 1, `Powerup_Taken` 1: un DAMAGE_DOWN cogido por un vivo |
| `Powerup_InitDamageDown` (powerup.c:564) | 1 | desde `Player_DropPowerup`, tras `Player_StartDeath` |

Su excepción dice «ninguna llamada en las 34 corridas de nativo_level2p». Ya no es así, y T9 no volvió a pasarlas
frente a las coberturas nuevas.

**Las pruebas ya existen:**
- `Powerup_OnTouchDamageDown` está en `on_touch!` (t9_recogibles.rs:2136, `Poder::MenosDano`). Con los datos de ahora
  imprime «0 llamadas», porque las carpetas `expira_*` solo tienen los vectores de `Powerups_Update`,
  `Powerup_Expire` y `Player_Reset`.
- `Powerup_InitDamageDown` está en `powerup_init_potenciadores` (t9_level2p.rs:219).

La cogida viva de un potenciador «malo» (al rival) es justo la rama de `Powerup_Grant` que la cuarta revisión apuntaba
sin datos.

**Qué hay que hacer:**
1. Sacar los vectores de `Powerup_OnTouchDamageDown`, `Powerup_InitDamageDown` y, ya puestos, `Powerup_Grant` en los
   pasos de alrededor del 633 de `pila_12_2`.
2. Pasar las dos filas a «igual» si el port da lo mismo, o arreglarlo con su prueba.
3. Volver a pasar todas las «sin ejecutar» frente a las coberturas cada vez que se añadan corridas a `vectores_t9`.

### E3. Powerups_Update no compara lo que deshace al quitar un potenciador

**El C** (powerup.c:1064-1068). Al quitar uno, con `flag` o al llegar a 0, llama a `Powerup_Expire` antes de pasar el
último al hueco. `Powerup_Expire` (:957-1002), con REVERSE o RANDOM, vuelve a cargar los mandos del jugador
(`CtlLoadSchemeAltered(…, 0)`). Con FORCE, apaga el empujón si el otro no lo tiene.

**El port:** `contar_potenciadores` llama a `acabar_potenciador` (partida.rs:857), que con `Reves`/`Azar` pone
`mandos = None` y con `Empuje` mira al otro.

**Los datos.** Las clases que se quitan desde `Powerups_Update` en los datos son 7, 12 (REVERSE), 13 (RANDOM) y 15
(los 10 `Powerup_Expire`, todos «desde Powerups_Update»). Por ejemplo:
- `expira_12_2_1891`, paso 1891: el 12 llega a 0. El `mem` de la llamada a `Powerups_Update` deja `g_CtlAxes+0xC4`,
  `+0xEC`, `+0x114`, `+0x13C` y `g_CtlDigital+0xF0`, `+0x124`, `+0x158`, `+0x18C` de 1 a 0, es decir, los mandos dejan
  de ir al revés;
- `expira_12_5_2729`, paso 2729: se acaba el 13.

**La prueba.** `t9_recogibles::powerups_update` solo compara la lista de después. `powerup_expire` llama a
`acabar_potenciador` por su cuenta, con los mandos puestos por la prueba (`Some(REVES)` antes y `None` después), así
que no pasa por `contar_potenciadores`.

**Mutación:**

| id | cambio | pruebas | resultado |
|---|---|---|---|
| pwe | `contar_potenciadores` no llama a `acabar_potenciador` (partida.rs:857) | t9_recogibles, t9_level2p, t9_partida, t9_jugador, sim | **pasa** todo |

En el juego, con pwe el rival se quedaría con los mandos al revés o al azar toda la partida, y ninguna prueba lo vería.
`Powerups_Update` está dada por «igual», y esto es parte de lo que hace. Tiene datos del nativo y no se compara.

**Qué hay que hacer:**
1. En `powerups_update`, dar al jugador del port sus mandos cambiados cuando la lista de antes tiene REVERSE o RANDOM,
   y el empujón cuando tiene FORCE.
2. Después de `contar_potenciadores`, comparar los mandos (`mandos == None` si el nativo los devuelve: el `mem` de
   `g_CtlAxes`/`g_CtlDigital`) y `g_PushDir`.
3. Exigir alguna llamada en que se acabe un REVERSE o un RANDOM, y que pwe falle.

## Comprobaciones pedidas

### E2 de la cuarta revisión: el hitFrom por el camino del daño del port (fec9d66)

**El port.** Hay dos entradas nuevas, públicas para las pruebas, que hacen lo mismo que el juego:
- `Mundo::proyectil_da_al_jugador` (proyectil.rs:2537): `danar(esc, o.quien, golpe(p, &o, pieza))`. Es la misma
  llamada que hace `paso_proyectiles` (proyectil.rs:1874 y 1881);
- `Mundo::explosion_da_al_jugador` (:2561): `golpe_de_explosion(ex, pieza, clase, pos)` y `danar`, como el paso de las
  explosiones (:2349).

`danar` lleva a `danar_jugador`, que pasa `g.previo` a `sumar_herida` (:2760). `golpe_entre_jugadores` pasa a ser
pública, con su `previo: antes.get(a)…` (:2959). Se quita `sim::proyectil::golpe_desde`.

**El C** (player.c:2092-2095): si el golpe quita salud, `ctl->hitFrom = src->prevPos`. En el port:
- el `previo` de la bala es `p.previo` (`golpe_en`, :3462);
- el de la explosión es `ex.pos` (:3431). Las 66 explosiones del nativo dan `hitFrom = pos`, así que su `prevPos` es su
  `pos`;
- el del otro jugador es dónde estaba al empezar el paso.

**La prueba** (`player_on_damage_herida`, `golpe_del_port`). Monta el mundo del arranque con el jugador donde está en el
nativo, con su salud de antes y sin invulnerabilidad ni potenciadores, y le da lo que le dio el nativo. Exige:
- que pierda salud;
- que guarde algo distinto de un valor imposible;
- que `golpe_desde` sea el `hitFrom` del nativo.

Salida:
- 170 golpes, todos por el camino del port (46 del otro jugador, 66 de explosión, 54+4 de bala) y 0 sin perder salud;
- con `prevPos ≠ pos`, 40 del otro jugador y 58 de bala;
- 0 distintos.

| id | cambio | resultado |
|---|---|---|
| hgj | `danar_jugador` pasa `g.pos` (de la cuarta revisión) | falla `player_on_damage_herida` |
| hgm | entre jugadores, `previo: pos_a` (de la cuarta revisión) | falla |
| hgv (mía) | entre jugadores, `previo` es el `antes` de la víctima | falla |
| hge (mía) | con explosión, `danar_jugador` no llama a `sumar_herida` | falla |

**Corregido.** Matiz (observación): las dos entradas nuevas copian la llamada de `paso_proyectiles` y del paso de las
explosiones. Si una de esas dos construyera el golpe de otra forma, la prueba no lo vería. Hoy usan las mismas
funciones (`golpe` y `golpe_de_explosion`), así que no cambia nada.

### E1 de la cuarta revisión: Powerups_Update con potenciadores en la lista (b0f9e25, db6df94)

**Los datos** (`t9r5\listas.txt`, sacado de los vectores):

| carpeta | qué hay |
|---|---|
| `expira_12_2_1292` | 1285-1291: el jugador 1 con `(12, -600)` en pausa. 1291: el `Player_Reset` del jugador 0 llama con `flag = 1` y `[(7, 652)]`, que se quita. 1292-1295: el 12 cuenta desde 600 |
| `expira_12_2_1891` | el 12 cuenta de 7 a 1 y llega a 0 en el 1891 |
| `expira_12_5_2729` | `[(15, 445), (13, 7)]`, y en el 2729 se acaba el segundo, el último |
| `expira_12_5_3167` | el 15 llega a 0 en el 3167 |

Cuadran con lo que dice la prueba: 7868 llamadas, 34 con lista, 27 con alguno que corre, 3 que llegan a 0, 1 con
`flag` y 7 con dos. La prueba exige las cuatro cosas.

**Mutaciones:**

| id | cambio | resultado |
|---|---|---|
| pwt | sin `flag` (de la cuarta revisión) | fallan `powerups_update` y `player_reset` |
| pwd | descuenta 2 (de la cuarta revisión) | fallan `powerups_update` y dos de `sim` |
| pwr | `remove` en vez de `swap_remove` (de la cuarta revisión) | solo falla `sim::…::al_acabarse_uno_el_ultimo_ocupa_su_hueco` |
| pwk (mía) | el que pasa al hueco no se mira en la misma vuelta (sin `i--`) | solo falla esa misma prueba de `sim` |
| pwp (mía) | con `flag` también descuenta y quita los pausados | fallan `player_respawn` y `player_reset` |
| pwz (mía) | se acaba al llegar a 1 | falla `powerups_update` |
| pwe (mía) | no llama a `Powerup_Expire` | **pasa** (E3) |

**Corregido** en lo que pedía la cuarta revisión. Lo que queda es E3.

### pwr: ¿vale «igual» para la fila? Sí

- **Lo que se ve en el nativo se compara entero con sus datos:** el descuento, el final a 0, el `flag`, los pausados que
  no cuentan y el hueco con dos.
- **pwr y pwk solo cambian algo con tres o más en la lista**, y con uno que no sea de los dos últimos. Con dos, quitar
  el primero deja `[B]` de las dos maneras.
- **No es que falten vectores: es que no sale en el nativo.** He pasado `t9e\maximo.py` por las 51 trazas de
  `vectores_t9` y las 5 de `t9e\pila\`: el máximo es 2 (en `pila_12_5` y sus dos carpetas), 1 en 19 y 0 en el resto.
  La ronda buscó el caso con tres pilotos más, sin suerte. Con cuatro ranuras sí podría darse, pero haría falta que un
  jugador muriera tres veces seguidas soltando potenciadores distintos que el otro recoge antes de que se acaben.
- **La regla del C está fijada.** La prueba de `sim` `al_acabarse_uno_el_ultimo_ocupa_su_hueco` sigue powerup.c:1068-1069
  (`powerups[i] = powerups[--numPowerups]; i--`), con tres y el primero acabándose. Pilla pwr y pwk.
- **El criterio es el de todas las revisiones de T9:** una rama sin datos en el nativo va como observación
  (`Powerup_Grant` con los dos vivos, pbo, org). Pasar la fila a excepción diría que no se compara, y sí se compara.

La diferencia con E1 y con E3 de esta revisión: allí sí hay datos del nativo que no se usan.

### El modo 0 de 63ee0eb (77ec0ca) y la corrida `mira0_12_2`

**El C** (player.c:2720-2729). Con `PL_ANIM_NO_AIM` y `ctlMode < CMODE_AIM_SNIPER`, `spin.y = (yaw + aimYaw·8) + yawOff −
rot.y`. Es la fórmula del port. La prueba compara el modo 0 solo en esos pasos (`flags & 0x800000`, leídos de la
traza):
- 44 pasos, 8 girando (los de `mira0_12_2`, del 507 al 514, con la cruceta);
- 52 sin `PL_ANIM_NO_AIM`, sin comparar;
- exige pasos que giran y pasos que no.

El modo 1 sigue igual: 96 pasos, 24 girando y 4 restos de una unidad (los de `centro_12_2`, dos veces, porque
`mira0_12_2` repite su entrada hasta el 505).

| id | cambio | resultado |
|---|---|---|
| e0m | el desvío solo en el modo 1 (de la cuarta revisión) | falla `partida_dos_jugadores` |
| e0p (mía) | en el modo 0, el desvío del cabeceo en vez del de la guiñada | falla |
| e0g (mía) | en el modo 0, sin el giro de la vista | falla |
| e1c | `girando` sin el modo 1 (de la tercera revisión) | falla |

**e0m falla: corregido.** El comentario de jugador.rs:1026-1030 ya dice que es la rama `PL_ANIM_NO_AIM` y una
aproximación en la otra.

**El balanceo de 17 unidades del modo 1** (`t9e\mira0_v1`). Lo he leído en la traza:
- en el paso 332, `flags = 0x80020`: ya sin `PL_ANIM_NO_AIM`;
- ni `aimYaw` ni `crossX` ni `yaw` cambian;
- `spin.y = 0x110000` (17 unidades), y del 333 al 336 `spin.y = 0x10000` con `rot.y` subiendo de unidad en unidad.

Es la rama normal de `Player_UpdateAim`: el arma va desde donde la dejó la animación hasta el blanco (player.c:2867-2908).
**Es la divergencia declarada** («El cuerpo del jugador no gira hacia la mira», docs/divergencias.md:234), **no un
fallo del port.**

Observación: confirma que la regla del modo 1 (tolerar solo el resto de una unidad) vale para los datos que hay, no en
general. Lo honrado habría sido comparar el modo 1 como el 0, solo con `PL_ANIM_NO_AIM`, o tolerar la rama normal
entera. No cambia la fidelidad: lo que no se compara es la divergencia declarada. T9.md lo explica bien y no ensancha
la regla.

### La optimización de la verificación (8a12aa1, 6b0cf72..a367122)

**Qué cambia:**
- **`verificar.sh`:**
  - el perfil `pruebas` (release sin LTO, incremental, mismas `overflow-checks` y `debug_assertions`);
  - la pasada del espacio sin el oráculo (`--exclude oraculo`);
  - el oráculo aparte, con `--lib --bins --test grabaciones`;
  - las tN, cada una con sus vectores, como antes.
- **`Vectores::recorrer`:** el mismo `Lector` que `leer`, línea a línea, con la misma regla para `\r\n` y para la línea
  `mem ...`. Tiene una prueba nueva que compara las dos formas.
- **t4:** lee los vectores de una corrida cada vez.
- **t5:** reparte las corridas entre 3 hilos. Cada corrida va en un solo hilo y en orden, y las cuentas se juntan en el
  orden de las corridas. El cierre tiene que ser `Sync`, así que un `Cell` no compilaría: `enemy_alert_step` pasa a un
  atómico, que solo suma.

**¿Deja de probar algo?** He comparado, binario a binario, `test result` de la verificación anterior (2d14da7,
`t9r4\verif`) con la mía:
- **Iguales:** todas las tN (t1 23, t2 74, t3 9, t4 74, t5 29, t6 10, t6_carga 17, t7 29, t8 18+18 y t9 18/21/37/26).
  En t4 también son iguales las líneas de cuentas, salvo los avisos de «más de 60 s».
- **Distintos:**
  - `sim` +1: la prueba nueva de db6df94;
  - la biblioteca del oráculo +1: `recorrer_da_lo_mismo_que_leer`;
  - desaparece el doctest del oráculo, que era 1 `ignore` y no corría.
- **Las tN** ya no corren además con `vectores_t7` dentro de la pasada del espacio, pero ahí no comparaban nada salvo
  t7, que corre aparte.
- **Ningún archivo de `tools/oraculo/tests/`** se queda fuera del bucle o de `grabaciones`.
- **`replay todas` y `replay oraculo`** dan lo mismo que antes (20 y 30 grabaciones, sin diferencias).

**No deja de probar nada ni cambia ningún resultado.** Los guiones de `traspaso/t9r/` solo cambian en lo mismo.

## Muestra del 10 %

Semilla **20261218**, con `random.Random(20261218).sample` sobre las filas T9 ordenadas por `id`, después de quitar las
54 funciones de las muestras de T9R_1 a T9R_4 (`t9r5\muestra.py`). El primer sorteo va a las «igual» y el segundo a las
excepciones.

**Las «igual»:** 9 de 85. Las ha revisado un subagente (decomp, port, prueba y datos). He comprobado yo lo que dio por
malo, con datos y mutaciones.

| función | prueba | veredicto |
|---|---|---|
| inl_ApproxLen2 (player.c:65) | t9_jugador::inl_approx_len2 | bien: 8768 llamadas, con las 8 combinaciones de signo y de orden de x y z |
| inl_LadderCheck (builtin.c:48) | t9_partida::inl_ladder_check | bien: 2400 llamadas, unas 264 dentro. No salen las igualdades exactas del borde |
| Powerup_OnTouchFreeze (powerup.c:381) | t9_recogibles::powerup_on_touch_freeze | bien, pero pobre: 113 llamadas, 1 cogida viva (parado_12_2). Sin el rechazo con las cuatro ranuras llenas. El macro no exige llamadas (`n == 0 \|\| muertos >= 1`) |
| Player_Fire (player.c:2402) | t9_partida::player_fire | bien, pero pobre: 4200 llamadas, 80 con `fire = 1`, todas con la Colt. No salen el retroceso, la cadencia, la escopeta ni el bazooka |
| Powerup_Announce (powerup.c:69) | t9_recogibles::powerup_announce | bien, pero pobre: 177 llamadas, 14 en la lista, siempre con uno, así que el desplazamiento `(num−1)·0xA` vale 0 |
| Match_WeaponSet (load_scene.c:868) | t9_jugador::match_weapon_set | bien: devuelve la opción. Salen las 5 vueltas, y el uso se compara en `Pickup_CreateForEntity` |
| Player_CenterCrosshair (player.c:2936) | t9_jugador::player_center_crosshair | bien, pero pobre: 86 llamadas, sin los topes del margen. La nota del CSV («usa los centros de LEVEL») está desfasada |
| Powerups_Pause (powerup.c:1008) | t9_partida::powerups_pause | **mal** (E1) |
| Powerup_InitFireRate (powerup.c:534) | t9_level2p::powerup_init_potenciadores | bien: 4 llamadas, duración 0x4B0 y parámetro 2, como el C |

**Las excepciones:** 12 de 119. Las he leído yo en el decomp y en las coberturas.

| función | motivo | veredicto |
|---|---|---|
| Player_PoseBody (player.c:3310) | sin equivalente | aceptada: posa el cuerpo visible por el cabeceo y la granada, que el port no tiene (divergencias.md:596) |
| Decals_Draw (tsp.c:258) | P | aceptada |
| DrawCtx_SetViewSize (display.c:21) | sin equivalente | aceptada: la media pantalla (0x21C × 0x78) |
| Pause_StrafeEdge (main_loop.c:589) | sin ejecutar | aceptada: 0 llamadas en las 50 coberturas |
| PlayerBody_InitCam (player.c:1785) | sin equivalente | aceptada: los puntos de CAM_BODY, que el port no usa («La muerte en red es la de LEVEL») |
| Player_CountHit (player.c:3441) | sin prueba por llamada | aceptada: solo `hits++`, y en LEVEL2P nadie lo lee (la otra lectura, level/player.c:2618, es de LEVEL) |
| Player_Create (player.c:1836) | sin prueba por llamada | aceptada: crea el objeto; lo de `Player_Init` se compara |
| Match_End (main_loop.c:1091) | sin ejecutar | aceptada: 0 llamadas |
| PlayerBody_Advance (player.c:463) | sin equivalente | aceptada: anima el cuerpo visible |
| Camera_FromTargetAnim (camera.c:83) | sin equivalente | aceptada: la cámara CAM_BODY (3250 llamadas); el port usa la de LEVEL, declarado |
| Obj_PoseSkeletonThunk (pose.c:475) | sin equivalente | aceptada: solo llama a `Obj_PoseSkeleton` para el cuerpo visible |
| Pause_Update (main_loop.c:703) | sin prueba por llamada | aceptada, con matiz: la pausa es de la aplicación y está declarada («La pausa no para la partida en red»). Pero «su única llamada guardada lo abre» no es exacto: las 14 guardadas en `vectores_t9` vuelven 0 sin cambiar nada, y en las 50 coberturas no se abre nunca (`MuteVoices`, `OpenWindows` y `DrawMain`, 0 llamadas) |

Además, las «sin ejecutar» frente a las 50 coberturas: 35 siguen sin llamadas y 2 no (E2).

## Mutaciones (`t9r5\mut.py`, a a367122, perfil `pruebas`, `vectores_t9`)

Cada una corre enteros los archivos de prueba que se indican. Resumen en `t9r5\mut\resumen.txt`.

| id | cambio | pruebas | resultado |
|---|---|---|---|
| hgj | `danar_jugador` pasa `g.pos` | t9_partida | falla |
| hgm | entre jugadores, `previo` es la `pos` de ahora | t9_partida | falla |
| hgv | entre jugadores, `previo` es el `antes` de la víctima | t9_partida | falla |
| hge | con explosión, sin `sumar_herida` | t9_partida | falla |
| pwt | `Powerups_Update` sin `flag` | t9_*, sim | falla (powerups_update, player_reset) |
| pwd | descuenta 2 | ídem | falla (powerups_update y sim) |
| pwr | `remove` | ídem | solo falla la prueba de sim (observación razonada arriba) |
| pwk | sin `i--` | ídem | solo falla la prueba de sim (ídem) |
| pwp | con `flag`, también los pausados | ídem | falla (player_respawn, player_reset) |
| pwz | se acaba al llegar a 1 | ídem | falla (powerups_update) |
| pwe | sin `acabar_potenciador` | ídem | **pasa** (E3) |
| e0m | el desvío solo en el modo 1 | t9_level2p, t9_jugador | falla |
| e0p | el modo 0 con el desvío del cabeceo | ídem | falla |
| e0g | el modo 0 sin el giro de la vista | ídem | falla |
| e1c | `girando` sin el modo 1 | t9_level2p | falla |
| pps | `Powerups_Pause` pone 0 | t9_*, sim | solo falla una prueba de sim (E1) |
| ppn | `Powerups_Pause` no hace nada | ídem | solo falla una prueba de sim (E1) |

## Verificación completa a a367122 (`t9r5\verif\`, `t9r5\verif.sh`, que llama a `tools/oraculo/verificar.sh`)

```
fmt 0 · clippy 0 · clippy wasm32 0
pruebas del espacio sin el oráculo (perfil pruebas): 326 pasan, 0 fallan (app --lib incluida, sin otra compilación a la vez)
oráculo (lib, bins y grabaciones): 21 pasan
t1_m13 (vectores_t1) 23 · t2_m02 (vectores_t2) 74 · t3_m01 (vectores_t3) 9 · t4_m04 (vectores_t4) 74
t5_m03 (vectores_t5) 29 · t6_m05 (vectores_t6) 10 · t6_carga (vectores_t6c) 17 · t7_m06 (vectores_t7) 29
t8_m07 (vectores_t8) 18 · (vectores_t8e) 18
t9_level2p 18 · t9_jugador 21 · t9_recogibles 37 · t9_partida 26 (vectores_t9), todas pasan
replay todas: 20 grabaciones, 0 distintas
replay oraculo: 30 grabaciones frente al nativo, 0 cambian respecto a su .estado
comprobar_funciones.py: RESULTADO: OK (antes y después de tocar el CSV)
tools/nativo: fmt 0 · clippy 0 · test 45 pasan
git status del worktree: limpio
```

**Que cada prueba t9 compare datos de verdad:**
- `partida_dos_jugadores`: 49324 pasos de jugador. En el modo 1, 96 pasos, 24 girando y 4 restos. En el modo 0, 44 con
  `PL_ANIM_NO_AIM`, 8 girando y 52 sin comparar.
- `player_on_damage_herida`: 2320 llamadas, 170 golpes, todos por el port, 0 distintos.
- `powerups_update`: 7868 llamadas, con las cuentas de arriba. `powerup_expire`: 10.
- **Sin nada que comparar:**
  - `powerups_pause`, «0 potenciadores pausados» (E1);
  - `Powerup_OnTouchDamageDown` y `Powerup_OnTouchAir`, «0 llamadas». La primera es E2. La segunda es «sin ejecutar» y
    sigue con 0 llamadas en las coberturas;
  - `player_add_kills`, «0 llegan al límite», ya vista en muestras anteriores.

No he vuelto a compilar el nativo ni a sacar vectores.

## Los commits uno a uno (`t9r5\commits.sh`, `t9r5\commits\`)

Cada commit, en un worktree aparte (`T9R5_c`, `target_revision_c`), con el perfil `release` (los cuatro son anteriores a
b8ee458):
- fmt, clippy y clippy wasm32;
- `cargo test --release --workspace --exclude app` (vectores_t7) y los binarios de `app`;
- las cuatro pruebas t9 (vectores_t9) y t6_m05 (vectores_t6);
- `replay todas` y `replay oraculo`;
- `app --lib`, en una segunda pasada (`commits.sh app`) que corrió sola, sin otra compilación a la vez.

Ninguno toca `tools/nativo`, y el worktree queda limpio tras cada uno.

| commit | fmt | clippy | wasm | espacio sin app | app (bin) | app --lib | t9_level2p | t9_jugador | t9_recogibles | t9_partida | t6_m05 | todas | oraculo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fec9d66 | 0 | 0 | 0 | 0 | 0 | 101* | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b0f9e25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 77ec0ca | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| db6df94 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

\* **fec9d66:** `app --lib` dio `STATUS_HEAP_CORRUPTION` (0xc0000374) en la pasada sola, después de pasar 30 pruebas.
Es el fallo intermitente ya apuntado en T9_3.md, T9R_4.md y T9.md, y fec9d66 no toca `app`. Repetido tres veces
seguidas en el mismo worktree, sin nada más a la vez: 33 de 33 las tres (`commits\app_lib_fec9d66_{1,2,3}.log`). Una
primera tanda de esas repeticiones falló en 3 pruebas por no encontrar el disco: lancé la orden sin
`OPENPATTERSON_DISC`. Era error mío y no cuenta.

Los binarios de `app` (`app (bin)`) no tienen pruebas (0 de 0).

**Los cuatro commits están sanos por sí solos.**

## Observaciones (no son errores)

- **pwr y pwk:** solo con tres o más en la lista, que no sale en el nativo. Fijados por una prueba de `sim` que sigue al
  C.
- **La regla del modo 1** (el resto de una unidad) vale para los datos que hay. En `t9e\mira0_v1`, paso 332, la rama
  normal deja 17 unidades: es la divergencia declarada.
- **Las entradas `proyectil_da_al_jugador` y `explosion_da_al_jugador`** copian la llamada del paso del juego. Hoy son la
  misma (`golpe` y `golpe_de_explosion`).
- **El motivo de `Pause_Update`** no es exacto (ver la muestra). La excepción se sostiene.
- **Pobres, pero bien:** `Powerup_OnTouchFreeze` (el macro `on_touch!` no exige llamadas), `Player_Fire`,
  `Powerup_Announce` y `Player_CenterCrosshair`, cuya nota del CSV está desfasada.

## Decisiones tomadas sin preguntar

- **Veredicto: SE REHACE.** Hay una función mal dada por igual sin comparar nada de lo que hace (E1), dos excepciones
  sin base (E2) y una parte de una función dada por igual, con datos del nativo, que ninguna prueba ve (E3). Son las
  clases de error que, según el prompt, obligan a rehacer. Las tres tienen datos del nativo ya sacados o a mano: no se
  piden cosas imposibles.
- **El criterio es el de las cuatro revisiones anteriores:**
  - es error cuando hay datos del nativo y no se comparan (E1, E3), o cuando el motivo de una excepción es falso (E2);
  - es observación cuando la rama no sale en el nativo (pwr, pwk) o cuando exigirla obligaría a tolerar una divergencia
    declarada (el modo 1 fuera de `PL_ANIM_NO_AIM`).
- **pwr no es error, y «igual» vale para `Powerups_Update`** en lo que pedía la cuarta revisión (ver arriba). E3 es
  otra cosa: el efecto de `Powerup_Expire`, que sí sale en los datos.
- **El 17 del modo 1 no es error:** es la rama de la geometría del arma, bajo la divergencia declarada.
- **Muestra:** 9 «igual» (el 10 % de 85, hacia arriba) y 12 excepciones (de 119), con la semilla 20261218 y sin las 54
  funciones de las muestras anteriores.
- **`revisada_por`** queda vacía en las 223 filas T9, porque la tanda se rehace.
- **`revision_excepcion`** (`t9r5\csv_t9r5.py`):
  - en las 117 filas con excepción que se aceptan, «aceptada (T9R 5.ª, como T9R 4.ª…)», con el motivo de antes;
  - en las 35 «sin ejecutar» que siguen sin llamadas, añadido «sigue sin llamadas en las 50 coberturas»;
  - en las 12 de la muestra, lo leído;
  - en `Powerup_OnTouchDamageDown` y `Powerup_InitDamageDown`, «rechazada (T9R 5.ª, E2)» con los datos.
- **`tandas.csv`:** en T9, `veredicto = SE REHACE`.
- **El informe anterior** pasa a `T9R_4.md`. No he tocado `estado.md`.
- **app --lib** ha corrido sola dos veces: en la verificación, antes de las mutaciones y de los commits, y en
  `commits.sh app`, al final, con nada más a la vez.

## Para el REHAZ (orden sugerido)

1. **E2:** vectores de `Powerup_OnTouchDamageDown`, `Powerup_InitDamageDown` y `Powerup_Grant` en los pasos de alrededor
   del 633 de `pila_12_2`. Comparar, y pasar las filas a «igual» o arreglarlas.
2. **E1:** vectores de `Powerups_Pause` alrededor del 2075 de `pila_12_5`. Exigir `pausados > 0`, y que pps y ppn fallen
   con ellos.
3. **E3:** en `powerups_update`, comparar los mandos y el empujón después de `contar_potenciadores`. Exigir un REVERSE o un
   RANDOM que se acabe (1891 de `expira_12_2_1891`, 2729 de `expira_12_5_2729`), y que pwe falle.
4. Volver a pasar las «sin ejecutar» frente a todas las coberturas, `tools/oraculo/verificar.sh` y cada commit por
   separado.

## Qué probar jugando (LEVEL2P, dos jugadores)

Lo de T9.md vale. Además:
- **Coger el potenciador «mandos al revés» (o al azar) y esperar a que se acabe:** los mandos del rival vuelven a ser
  los suyos. Sin prueba con datos del nativo (E3).
- **Llevar un potenciador que corre y matar al rival:** se queda en gris (en pausa) mientras el rival está muerto, y
  vuelve a contar cuando reaparece (E1).
- **Coger el «menos daño» que suelta el rival al morir:** se lo lleva el rival, en pausa si está muerto (E2).
