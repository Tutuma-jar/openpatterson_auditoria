# F11aR: revisión de la tanda F11a (el cuerpo y el arma giran hacia la mira)

Commits revisados: `f7ef47b..6f97a1d` (`60ca891` y `6f97a1d`), con `informes/F11a.md`. He trabajado en
`worktrees\F11aR` y `worktrees\F11aR_mut`, con los targets `target_revision_F11aR` y `target_revision_F11aR_mut` (se
borran al acabar). No he tocado el checkout de `openpatterson_rust`.

## Errores (bloquean)

### E1. Al reaparecer, el cuerpo no queda girado como en el C

**El C.** `Player_Reset` pone `pitchOff = 0`, pero después se coloca al jugador, y eso rehace los dos desfases:
`pitchOff = rot.x + spin.x - pitch` y `yawOff = rot.y + spin.y - yaw`, con `rot` recién copiado a la vista. Quedan en
`spin.x` y `spin.y`.

- LEVEL: `Player_PlaceAtStart` (`level/spawn.c:426-427`).
- LEVEL2P: `Player_PickSpawnPoint` (`level/spawn.c:500-501`). `Player_StartDeath` ha puesto antes `spin` a 0
  (`level2p/player.c:298`), así que tras morir los dos desfases son 0.

**El port.** Son dos sitios:

- **LEVEL2P.** `Jugador::reaparecer` (`crates/sim/src/jugador.rs:697-701`) conserva el desfase de guiñada de antes de
  morir, y `Mundo::elegir_salida` (`crates/sim/src/partida.rs:1022-1025`) no lo rehace. El comentario «Ni el desfase de
  guiñada del cuerpo» es falso.
- **LEVEL.** `game::partida::vida_nueva` monta un mundo nuevo con `spin` y desfase a 0. El C conserva `spin` y lo pasa
  al desfase.

**Medido** (`rot.y - yaw` tras volver, en unidades de 4096 por vuelta):

| Caso | Nativo | Port |
|---|---|---|
| LEVEL2P: `expira_12_2_1891`, `expira_12_5_2729`, `expira_12_5_3167` y otra (al morir, -224,5, -216,5, -19,5 y -135) | 0 en todas | |
| LEVEL2P: `dig_12_2`, jugador 1, muere en el 3288 con desfase -30,5 y vuelve en el 3300 | | -30,5 durante al menos 12 pasos |
| LEVEL: `nivel_9_2` | -30 y +51 | 0 |
| LEVEL: `nivel_7_1`, `5_1`, `5_3` | -12, +3,5 y -1 | 0 |
| LEVEL: `nivel_4_3`, `4_1`, `1_3` | 0 | 0 |

Mientras se saca el arma (`PL_ANIM_NO_AIM`) el cuerpo sigue a la vista con ese desfase, así que el arma se ve torcida
al volver, y con ella van las piezas de golpe.

`elegir_salida` sirve también al potenciador de transporte (`POWER_BLINK`, `level2p/player.c:1136`). Ahí el C pone el
desfase a `spin` y el port deja el que había. Esto lo he leído, no medido.

**Ninguna prueba lo ve.** `partida_dos_jugadores` corta `dig_12_2` en el 1163. Con `desfase: [0, 0]` en `reaparecer`
pasan todas las pruebas de tanda que he corrido, y solo cambian las huellas de 4 trazas: `combate_1_1` (411),
`combate_1_3` (582), `combate_dos_jugadores_1_1` (129) y `piloto_dos_jugadores_1_1` (406).

**Para arreglarlo:** poner el desfase a `spin` en `elegir_salida`, llevar `spin` y el desfase en `vida_nueva`, corregir
el comentario y añadir una prueba para los tres casos (morir en LEVEL2P, transporte y vida nueva en LEVEL). Los pasos de
vida nueva de `t6_m05` y las trazas pueden volver a moverse.

## 1. El arma en pantalla

Bien. Con la aplicación de verdad en segundo plano y cuatro fotogramas por paso (un parche mío, que no está en ningún
commit):

| Caso | Resultado |
|---|---|
| Girar con el ratón en `1_1` (12 pasos de 40) | El arma va de -2,0° a unos -3,1° y vuelve poco a poco a -2,55°. Como mucho cambia 0,26° entre fotogramas |
| Grabación `piloto_1_1`, 1500 pasos | Continua. Lo mayor, 4,1° por fotograma en los pasos 619-621, donde el cuerpo da un giro de 8,4° y vuelve |
| Las dos mitades en `12_1` | Cada una con su arma. Como mucho, 0,37° entre fotogramas |
| Zum, en `mando_4_1_1` | Con el zum no se dibuja, como en `Player_Draw`. Al quitarlo en el 201 aparece a -26,7° y vuelve en unos 4 pasos. En esa grabación `rot` y `spin` son los del nativo |

He mirado los montajes de los tres primeros casos; el zum, solo en números. El arma no la he comparado en imagen con el
nativo.

## 2. `f7_mando_nivel` hasta el paso 600

La causa es la que dice F11a, algo incompleta. Poniendo al jugador 2 donde está en el nativo en cada paso, ningún campo
del jugador 1 difiere en los 698 pasos: el giro está bien.

El jugador 2 se separa primero por la zona muerta (comando 31, `0x9F`). Si se corrige solo eso, vuelve a separarse en el
177 y la diferencia del 600 sigue. El resto lo atribuyo a la curva del stick, de la misma divergencia («Ejes analógicos
lineales»), pero no lo he comprobado aparte.

## 3. `t6_m05`

No se ha relajado. Solo cambian los pasos de vida nueva y sus motivos, y el port vuelve de verdad en el 855, el 621 y
el 787. Ningún `hasta` cambia.

## 4. Los `.estado` y los niveles `4_2` y `5_1`

- **`.estado`.** Muchas grabaciones mejoran. Las primeras diferencias que se adelantan (`apuntar_1_1`,
  `apuntar_stick_1_1`, `nivel_4_3`, `5_3`, `7_1` y `9_2`) van todas después de otra diferencia anterior en la salud o en
  los soldados. En ninguna grabación es el giro lo primero que difiere.
- **`nivel_4_2`.** Igual que en `f7ef47b`, salvo los campos nuevos (`rot` y `spin`, desde el 27). Los soldados difieren
  desde el 20.
- **`nivel_5_1`.** La vista ya difiere desde el paso 3, también en `f7ef47b`. Lo nuevo es que en el 199 el port le da a
  un soldado y el nativo no; desde ahí cambia la partida. Hay cosas peores (el primer golpe al jugador pasa del 310 al
  257; sonidos del port, de 223 a 166 frente a 248) y mejores (sonidos iguales, de 1443 a 1483; desaparecen los objetos
  rotos de más). Es arrastre de la vista, no un fallo del giro. Queda para F12.

## 5. Versión de la grabación y red

- La 8 y la 9 tienen la misma forma y las dos se leen; las 4 a 7 siguen con sus conversores, y una posterior se rechaza.
- El servidor (`crates/net/src/servidor.rs:198`) y el cliente (`cliente.rs:59`) comparan `grabacion::VERSION`, así que un
  cliente de la 8 no entra. `lockstep`, a 0.

## 6. Las pruebas, quitando cambios de uno en uno

34 cambios rotos por separado. **Todas las pruebas nuevas que he roto fallan sin su cambio:**

| Prueba | Falla al romper |
|---|---|
| `f11a_giro` y `partida_dos_jugadores` | la división, el margen de cerca, el tope, el suavizado, los casos cerca y lejos, el desfase y el desvío |
| `el_cuerpo_gira_y_la_vista_no` | el arrastre, lo que ven los soldados (guiñada y cabeceo) y la cámara de la muerte |
| `la_matriz_del_cuerpo_tras_chocar` | rehacer la matriz nunca o siempre |
| `lee_la_version_8`, `divide_como_la_gte` y las cinco de `giro.rs` | su función |
| `el_arma_gira_con_el_cuerpo` | el giro del arma y los 2 de 200 de la cámara |

Otras pruebas detectan el vaivén del ojo, el borde de la mira móvil, el orden tras los soldados, la pose dibujada, el
zum de la vista, el punto lejano, las piezas de golpe y el culatazo.

**Solo lo ven las trazas de regresión:** la guiñada del cuerpo al chocar con una caja (`piloto_5_1`, 1614) y el cabeceo
del cuerpo en la flecha del golpe.

**No lo ve nada** (observación, no bloquea; los dos coinciden con el C por lectura):

- La matriz del cuerpo en la boca del arma al disparar (`disparar_con`), que en los modos de mira libre decide de dónde
  salen la granada y el cohete.
- `spin` a 0 al morir en LEVEL2P. Una prueba de E1 lo cubriría.

## 7. Comprobaciones en `6f97a1d`

Con `verificar.sh`, todos los vectores y el disco:

| Comprobación | Resultado |
|---|---|
| `cargo fmt --all --check`, clippy de escritorio y de wasm32 | 0, 0 y 0 |
| Pruebas del espacio (`lockstep` incluido) y de `oraculo` | 0 y 0 |
| Las 16 corridas de tanda, de `t1_m13` a `t10_shell` y `f11a_giro` | 0 en todas |
| `replay todas` | 0: 20 grabaciones, 0 distintas |
| `replay oraculo` | 1, solo por `nivel_4_2` y `nivel_5_1`, como en `f7ef47b` (24 iguales de 62 en los dos) |
| `60ca891` solo | `cargo check --workspace --all-targets` bien; sus pruebas no las he corrido aparte |

- `comprobar_funciones.py` no lo he corrido.
- El cuelgue de `cargo test -p app --lib` no me ha salido, pero no he repetido las 100 corridas de F11a.

## Observaciones menores

- `docs/divergencias.md`, «El punto de mira de las balas»: se ha quitado que la recta se saca con un ángulo por eje, pero
  `angulos_mira` lo sigue haciendo con la mira telescópica, como dice su propio comentario. Falta dejarlo dicho para ese
  caso.
- `crates/sim/src/mundo.rs:1706`: el comentario de `huella_dorada` («Si cambia, algo ha cambiado…») ha quedado encima de
  `el_cuerpo_gira_y_la_vista_no`.
- Los `acuerdo.txt` de `vectores_t9` siguen dando como motivo cosas que esta tanda ha arreglado (`dig_12_2`, 1163: la
  recta por ángulos) o que son falsas (que se anda con el cuerpo). Convendría ver hasta dónde llegan ahora esas corridas.
- El resto de lo que quita o reescribe `docs/divergencias.md`, y el README, es cierto.

Veredicto de la primera pasada (`6f97a1d`): se rehace.

- E1: al reaparecer, el desfase del cuerpo no es el del C, ni en LEVEL2P (se queda el de antes de morir) ni en LEVEL
  (se pierde `spin`).

---

# Segunda pasada: `6f97a1d..322a8b6`

Con `F11a.md` actualizado. Lo de arriba es la primera pasada, sobre `6f97a1d`. He vuelto a crear los dos worktrees y sus
targets, y los he borrado al acabar.

**E1 está arreglado.** Quedan dos errores: uno en el dibujo del arma, que ya estaba en `6f97a1d` y se me pasó, y otro
solo de texto en `F11a.md`.

## Errores (bloquean)

### E2. Al volver en LEVEL2P, el arma entra girada desde un lado durante un paso

Lo da la captura que se pedía. En `dig_12_2` el jugador 2 vuelve en el 3300, y el arma se dibuja desde el 3301. Ángulo
del arma respecto a la vista, con cuatro fotogramas por paso:

| 3301,00 | 3301,25 | 3301,50 | 3301,75 | 3302,00 |
|---|---|---|---|---|
| 107° | 81° | 55° | 27° | -0,2° |

En el fotograma 3301,75 la punta de la pistola se ve abajo a la derecha, y en el 3302,00 ya no: a esa altura de la
animación el arma sigue por debajo de la pantalla.

- **Causa.** `ArmaFp::sync` (`crates/app/src/personajes.rs`) guarda la vista del paso anterior. En el paso en que el
  jugador vuelve, esa vista es la de cuando murió, en otro sitio y hacia otro lado, y se junta con el cuerpo ya colocado.
  Ese giro falso queda como `giros[0]`, y el paso siguiente interpola desde él.
- **El C.** `Player_Respawn` llama a `Camera_Init` (`level2p/main_loop.c:482`), así que en el primer paso con arma la
  vista ya es la nueva. El arma sale recta.
- **Dónde pasa.** En LEVEL2P, siempre que la vista de la salida no sea la de la muerte. En LEVEL no: en `nivel_9_2` (787)
  el arma sale recta, porque la cámara de la muerte ya deja `vista` vacía.
- **La simulación está bien.** Es solo dibujo: el valor al acabar el paso 3301 es el correcto.
- **Para arreglarlo:** al volver a la vida, olvidar la vista y los giros anteriores, con una prueba que falle sin ello.

### E3. Dos afirmaciones falsas en `F11a.md` (solo texto)

- **«Los tres, con el nativo: `comparar_salida` de `t9_partida`».** El nativo solo cubre uno de los tres casos, volver tras
  morir en LEVEL2P. Las 44 llamadas a `Player_PickSpawnPoint` de `vectores_t9` vienen de `Player_NewLife`, con `spin` a 0
  en todas. No hay ninguna del transporte, y la vida nueva de LEVEL no está ahí.
- **«O se transporta, como en `combate_dos_jugadores_1_1`, paso 129».** Ese paso es la tecla de reiniciar del port
  (`accion::REINICIAR`, 0x1000 en su comando). También lo son `combate_1_1` (411), `combate_1_3` (582) y
  `piloto_dos_jugadores_1_1` (406). Son niveles de LEVEL, donde no hay transporte. El mensaje de `322a8b6` dice lo mismo.

## E1 en los tres casos

`Giro::colocar` hace lo de `spawn.c:426-427` y `:500-501`, y `vida_nueva` conserva `spin`. Medido como la primera vez
(`rot.y - yaw`, en unidades):

| Caso | Nativo | Port antes | Port ahora |
|---|---|---|---|
| Volver en LEVEL2P: `dig_12_2`, 3300 | 0 (otras corridas) | -30,5 | 0 mientras saca el arma |
| Vida nueva: `nivel_7_1` | -12, con `spin` -12 | 0 | -12, con `spin` -12 |
| Vida nueva: `nivel_9_2` | -30 y +51, su `spin` | 0 | +1,5 y +2, su `spin` |
| Vida nueva: `nivel_5_3` | -1 y 0, su `spin` | 0 | 0 y +2,5, su `spin` |
| Transporte | sin datos | el desfase de antes | `spin`, por la prueba y por lectura |

En `9_2` y `5_3` los números no son los del nativo porque el port muere en otro momento, con otro `spin`. La regla sí es la
misma: el desfase es el `spin` que había, y se mantiene mientras sale el arma.

## Las pruebas, rompiendo los arreglos

| Roto | Falla |
|---|---|
| El desfase en `colocar` | `el_transporte_deja_el_giro_como_desfase`, `vida_nueva_al_morir`, `player_pick_spawn_point` |
| `colocar` en `elegir_salida` | `el_transporte…`, `player_pick_spawn_point` |
| El desfase en `colocar` y en `reaparecer` | además, `al_volver_de_morir…`, `player_respawn` y `player_new_life` |
| `spin` a 0 al morir en LEVEL2P | `al_volver_de_morir_el_cuerpo_mira_como_la_vista` |
| `spin` en `vida_nueva`; `colocar` en `vida_nueva` | `vida_nueva_al_morir`, en los dos casos |
| La matriz del cuerpo, su posición o su giro al disparar | `la_granada_y_el_cohete_salen_con_la_matriz_del_cuerpo`, en los tres casos |

El desfase de `reaparecer` por sí solo no lo ve ninguna de estas pruebas, porque `elegir_salida` lo rehace después. Solo
cuenta al reiniciar.

## Trazas y `.estado`

- **Trazas.** Las 10 cambian desde el paso en que el jugador vuelve o reinicia. Nueve, solo en la huella. En
  `combate_dos_jugadores_1_1` cambia además la guiñada del jugador 2 en 95 pasos desde el 499, en 0,04°, como dice F11a.
- **`nivel_9_2`: las 18 coincidencias de `rot.x` eran casuales.** Están entre los pasos 836 y 921, con el jugador del port
  a entre 380 y 1130 unidades del nativo. El port estaba en 70 y 71 justos, como el nativo, y ahora está en 70,375 y
  71,375 por el medio punto de `spin.x`.
- **`nivel_7_1` y `5_3`.** También es lo que dice: 21 pasos más iguales en `rot.y` (del 900 al 920) y 2 en `spin.x`.

## Los `acuerdo.txt`

No relajan nada. Ningún paso baja: 10 suben, 3 siguen igual con la causa corregida, 3 corridas ya no lo llevan y el resto
no cambia. He corrido las 34 corridas sin tope: la primera diferencia de cada una cae justo en el paso de su
`acuerdo.txt`, y las que no lo llevan van iguales hasta el final.

## Las dos divergencias nuevas

Las dos son ciertas y ya estaban en `f7ef47b`: F11a no tocó ni la pose de `objetivos` ni `objetos::limites`.

- **La pose de las piezas.** Probada: con la última pose dibujada en `objetivos`, `recoger_12_2` pasa del 1302 y no difiere
  hasta el 1418, por la altura del ojo.
- **La esfera de límites en LEVEL2P.** Era la que faltaba por probar, y la causa es la que dice:
  - He compilado el nativo y volcado `Obj_TrackBounds` en `dig_12_5`. En el 892 la esfera del jugador 2 está en
    (333, -3, 136) y su sitio es (334, -3, 137).
  - Con las esferas del nativo puestas en el port (pasos 860 a 894), el 893 ya coincide y la primera diferencia pasa al
    1336.
  - «Alguna unidad» se queda corto: en ese tramo llega a 9.

## Comprobaciones en `322a8b6`

`verificar.sh` con todos los vectores y el disco: todo a 0 (fmt, los dos clippy, las pruebas con `lockstep`, las 16
corridas de tanda y `replay todas`, 20 grabaciones y 0 distintas), menos `replay oraculo`, que da 1 solo por `nivel_4_2` y
`nivel_5_1`, como antes. `partida_dos_jugadores` compara 71.072 pasos, como dice F11a. No he corrido
`comprobar_funciones.py`.

Veredicto de la segunda pasada (`322a8b6`): se rehace.

- E2: al volver en LEVEL2P, el arma se dibuja girada durante un paso (hasta 107° en `dig_12_2`), porque `ArmaFp` usa la
  vista de cuando murió.
- E3: dos frases falsas en `F11a.md` (lo que cubre el nativo y el «transporte» del paso 129). Solo texto.

---

# Tercera pasada: `322a8b6..0b8d045`

Con `F11a.md` actualizado. Worktrees y targets nuevos, borrados al acabar.

**E2 y E3 están arreglados.** No hay errores que bloqueen. Quedan dos observaciones: la cámara al entrar en red con una
plaza nueva, y tres pruebas que no comprueban todo lo que dicen.

## E2, medido

Ángulo del arma respecto a la vista, con cuatro fotogramas por paso, y camino de la cámara y del cuerpo en el paso del
salto:

| Salto | Arma | Cámara y cuerpo |
|---|---|---|
| Volver en LEVEL2P: `dig_12_2`, 3300 a 3302 | 0° en todos (antes 107°, 81°, 55°, 27°) | 0 |
| Transporte forzado en el 1000 de `dig_12_2` | -5,1° en todo el paso: el `spin` de -58 que conserva el C | 0 |
| Reiniciar: `combate_1_1`, 411 | 0° | 0 |
| Reiniciar el jugador 2 en el 1000 de `dig_12_2` | recta | 0 |
| Vida nueva con cámara de la muerte: `nivel_9_2`, 787 | recta | 0 |
| Vida nueva sin ella (quitada en una copia, `1_1`) | recta | 0 |
| Cambio de nivel (forzado en una copia, `1_1` a `1_2`) | recta | 0 |

- **Capturas.** Miradas las de los tres saltos: el fotograma del salto ya es el sitio nuevo y el arma no barre.
- **La punta de la pistola en el 3301.** F11a tiene razón: está quieta en los cuatro fotogramas y con el arma a 0°, así
  que es la animación de sacarla. En la segunda pasada la di como muestra del giro, y no lo era.
- **El original al transportarse** aún dibuja un paso con la vista de antes: `Player_PickSpawnPoint` no toca la cámara
  (`level2p/player.c:1136`). El port no lo copia, y está declarado en `divergencias.md`.

## La marca (`Jugador::aparece`)

- **Ni en la huella ni en la grabación.** Lleva `#[serde(skip)]`, y la huella sale de lo que se guarda. Si se quita,
  falla `huella_dorada`.
- **En el paso justo.** Se borra al empezar el paso de cada jugador, y la ponen solo `reaparecer` y `elegir_salida`.
- **Varios pasos de golpe.** La cámara y el arma la leen en cada paso, y el cuerpo la acumula hasta que se dibuja. Si el
  salto no es el último paso, la interpolación sale del sitio nuevo.
- **Ningún paso.** No se vuelve a leer, y se dibuja el último estado tal cual.
- **En red.** El cliente no repite pasos: solo adelanta la guiñada y el cabeceo propios. Al entrar se dan de golpe los
  pasos anteriores y se olvida la vista.

Probado con partidas reales en segundo plano (servidor local, tres clientes, `12_2` y `1_1`), reiniciando a menudo y con
parones de 0,4 s para juntar pasos:

- 352 saltos vistos, 44 de ellos en fotogramas con varios pasos. Ninguno dibujó camino y no hubo desincronías.
- Fuera de los saltos, el giro del arma sigue siempre desde el del paso anterior, y la cámara se interpola en más de 7.000
  pasos con movimiento.
- Entrando a mitad en la plaza de otro que se fue, la cámara, el arma y el cuerpo salen en su sitio.

## Las pruebas, rompiendo el arreglo

| Roto | Falla |
|---|---|
| El arma no mira la marca | `el_arma_sale_recta_al_aparecer` |
| La marca en `reaparecer`; la marca en `elegir_salida` | las tres de los saltos (arma, cámara y cuerpo), en los dos casos |
| La marca en la cámara | `la_camara_aparece_sin_camino` |
| La marca en el cuerpo | `el_cuerpo_aparece_sin_camino` |
| `olvidar` no hace nada | `el_arma_olvida_la_vista` y `el_arma_sale_recta_al_aparecer` |
| El giro anterior se conserva | `el_arma_olvida_la_vista` |

## E3

Las dos frases están corregidas en `F11a.md`, el mensaje de `0b8d045` aclara el de `322a8b6` y `divergencias.md` dice ya
«hasta 9 unidades».

## Observaciones (no bloquean)

- **O1. La cámara barre el mapa al entrar en red con una plaza nueva.** El jugador se crea en el primer paso
  (`Mundo::paso`), después de `ponerse_al_dia`. `Local::saltar` no encuentra cámara y la deja en el origen, y ese primer
  paso la interpola desde ahí: 11.857 unidades en `12_2` y 21.363 en `1_1`. El arma sí sale recta.
  - Ya pasaba antes de F11a y ningún documento dice lo contrario, así que no bloquea.
  - Se arregla poniendo también la marca al crear un jugador a mitad de partida.
- **O2. Las pruebas no ven si se pierde la interpolación normal.** Tres siguen pasando si la cámara nunca interpola, si la
  marca no se borra, si el cuerpo se queda con ella o si el arma no interpola. Dos comentarios dicen que lo comprueban
  («en los demás pasos va del anterior al nuevo», «el que anda va de un paso a otro»), pero `saltos::andar` manda un
  comando vacío y el jugador no se mueve. El código está bien, según lo medido arriba. Basta con que `andar` ande y gire.

## Comprobaciones en `0b8d045`

`verificar.sh` con todos los vectores y el disco: todo a 0 menos `replay oraculo`, que da 1 solo por `nivel_4_2` y
`nivel_5_1`, como antes. `replay todas`: 20 grabaciones, 0 distintas. El commit no toca ninguna traza ni ningún `.estado`,
y `partida_dos_jugadores` compara los mismos 71.072 pasos. No he corrido `comprobar_funciones.py`.

VEREDICTO: OK
