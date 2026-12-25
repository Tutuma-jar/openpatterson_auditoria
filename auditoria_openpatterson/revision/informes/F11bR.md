# F11bR: revisión de la tanda F11b (el cuerpo en la partida a dos)

Esta es la primera pasada. Después van la segunda, de `168775d..f3046f2`, la tercera, de `f3046f2..5e4ec44`, la cuarta, de
`5e4ec44..540e9f8`, y la quinta, de `540e9f8..54a58c3`, con el veredicto que vale al final.

Commits revisados: `0b8d045..168775d` (`7a7a7ad`, `4a1e7bc`, `6cce5dc`, `6b8e35c` y `168775d`), con `informes/F11b.md`. He
trabajado en `worktrees\F11bR` y `worktrees\F11bR_mut`, con sus targets (se borran al acabar). No he tocado el checkout de
`openpatterson_rust`.

La tanda está bien en casi todo: la pose, la cámara del muerto, las burlas, la red y lo que pasa fuera de los `12_n`. Hay
dos errores que bloquean: a las balas les falta un filtro del original, y varias causas escritas en los `acuerdo.txt` y en
el informe no son ciertas.

## Errores (bloquean)

### E1. Las balas dan en la parte del cuerpo que sale de la esfera de límites

**El C.** `Obj_CollideAll` de LEVEL2P (`level2p/objects.c:1412`) pasa toda bala o cohete por `Obj_TraceFromPrev` y
`Obj_TraceSphere` (`obj_collide.c:981-1045`) antes de mirar las piezas (`Obj_RayParts`). Si la recta pasa a más de
`boundRadius` (200) de `bound`, no da, aunque cruce una pieza.

**El port.** `trazar` (`crates/sim/src/proyectil.rs`, hacia la 4032) va directo a las piezas. Con las del arma casi no se
notaba. Las del cuerpo asoman de la esfera, sobre todo la cabeza y agachado. No está declarado ni en el informe ni en
`docs/divergencias.md`.

**Medido** con partidas jugadas solo con botones, en las que los mandos de los dos lados coinciden:

| Grabación | Paso | Salud en el nativo | Salud en el port |
|---|---|---|---|
| `d_0` | 599 | 1310720 | 917504 |
| `d_1` | 571 | 2097152 | 1703936 |
| `d_4` | 586 | 1605632 | 1556480 |

En las tres, `Obj_TraceSphere` da 0 para la víctima en el nativo y `Obj_RayParts` ni se llama. En `d_0` y `d_4` la salud es
lo primero que se separa. Con la comprobación puesta en `trazar`, el port da la salud del nativo.

**Cuánto pesa.** Con rectas repartidas por la silueta, el original descarta estas de las que dan en una pieza:

| Corrida | De las que dan en la cabeza | Del total |
|---|---|---|
| `dig_12_1` | 6,53 % | 1,14 % |
| `dig_12_2` | 8,45 % | 1,56 % |
| `dig_12_5` | 11,12 % | 2,17 % |
| `mata2_12_5` | 0,03 % | |
| `recoger_12_2` | 0 | |

**Para arreglarlo:** `rayo::esfera` (`rayo.rs:277`) ya hace esa cuenta y se usa para la mira. Cuidado con qué centro se le
da: en `d_2`, paso 627, el nativo usa el `bound` de antes de moverse en ese paso (1676, 756, -11909) y sí da; con el de
ahora se descartaba mal. Falta además una prueba.

### E2. Causas falsas en los `acuerdo.txt` y en la tabla de F11b

**a) `toma_12_2_633` (689), `recoger_12_2` (1428) y `cambio_12_2` (1661): no es «la caída sorteada».** Los dos lados tienen
la misma animación en todos los pasos (toma, 37 y luego 35; recoger, 38 y 40; cambio, 34) y acaban a la vez. El paso de
adelanto sale de que la traza del nativo se toma antes de `Level_Respawn`. Lo que se separa es la vuelta a la vida:

- el punto de salida sorteado (toma y cambio) y los mandos sorteados del potenciador `RND` (recoger);
- **una diferencia real que no está declarada.** `Player_Restart` y `Player_Reset` no borran `knockFrames`, así que en el
  original el empujón del golpe mortal sigue moviendo al jugador los 8 primeros pasos de la vida nueva. Se ve en toma,
  recoger, cambio, `mata2` de `12_2` y `12_5`, suelta, muere1 y pausa. El port lo pierde en `Jugador::reaparecer`
  (`jugador.rs:680`, `..Self::new`). Ya pasaba en `0b8d045`; lo que bloquea es que la causa escrita lo tapa.

**b) `mata2_12_3` y `recoger_12_3` (343): no es «la rapidez sorteada de la bala».** Forzando en el port la rapidez del nativo
(639) sigue dando en la pieza 7 (1,5 de salud) y no en la 5 (0,75). Difiere el segundo tramo, el que acaba en la pared:

| | Desde | Dirección | Final |
|---|---|---|---|
| Nativo | (-2456, 717, 2588) | (580, -75, -4058) | (-2387, 708, 2099) |
| Port | (-2456, 717, 2588) | (589, -66, -4054) | (-2386, 709, 2100) |

Es una unidad en el punto de choque con el escenario. No he localizado de dónde sale.

**Para arreglarlo:** corregir los `acuerdo.txt` y la tabla, y llevar o declarar el empujón que sigue tras volver. En (b),
encontrar la causa o escribir que no se conoce.

## 1. Los cinco puntos en que el C contradice al encargo

El informe tiene razón en los cinco; los he leído en el C:

| Punto | Dónde |
|---|---|
| El tronco parte de la mirada y va un cuarto hacia el cuerpo | `Player_PoseBody` (`player.c:3310`), `Pose_SlerpQuarter` (`pose.c:492`) |
| El arma propia se borra al empezar a morir | `PL_DEATH_FADE_OUT` (`player.c:529`), `Player_Draw` (`:1561`) |
| El paso de la muerte es en primera persona | `Player_StartDeath` (`:275-280`), y las 13 vistas de `f11b_cuerpo` |
| La burla lee la cruceta real | `Player_Taunt` (`:3516`, `g_PadButtons`) |
| El empujón va por el eje del proyectil | `src->m.m[i][2]` (`:2096-2099`) |

## 2. Quién usa el cuerpo y quién el arma

Balas, perdigones y cohetes van contra el cuerpo; culatazos, explosiones y granadas, contra las piezas del arma. El port
hace lo mismo, salvo E1.

## 3. El empujón con el eje exacto

Es una divergencia real y declarada (`divergencias.md:677`), y no tapa un fallo. LEVEL hace la misma cuenta que LEVEL2P.

Con el eje exacto también en los niveles cambian 16 grabaciones más frente a su `.estado`, no solo `5_3`. En ninguna se
adelanta el primer paso en que se separan la posición o la salud del jugador. En `5_3` la diferencia es de milésimas y el
jugador ya iba separado desde el paso 53.

## 4. Las corridas de `vectores_t9`

- **Ningún `acuerdo.txt` se ha relajado.** Todos llegan igual o más lejos que antes.
- **Causas ciertas.** Forzando en el port la caída del nativo, `suelta`, `muere1`, `parado` y `rebote` (`_12_2`),
  `pausa_12_5_2075` y, sin contar el giro, `mata2_12_5` siguen iguales hasta la vuelta. También es cierta la esfera de
  `Obj_TrackBounds` en el 1195.
- **`mata2_12_2`** tiene otra caída, pero además suelta otro potenciador sorteado, que lo empuja desde el 1661.
- **Las cinco `burla_12_2_*`** están bien: grabadas otra vez con mi nativo, las trazas salen byte a byte iguales.

## 5. En pantalla

Fotogramas seguidos en segundo plano con la build de `168775d`, las dos mitades a la vez:

| Caso | Grabación | Resultado |
|---|---|---|
| Morir | `burla_12_2_derecha`, 630 a 710 | Bien. En el 633 ya no hay arma propia y la vista cae con la cabeza; en la otra mitad cae el cuerpo |
| Burla en el paso 636 | la misma, con la burla adelantada | Bien. El muerto ve moverse al rival mientras cae |
| Transporte, cada jugador | dos partidas en `12_1`, pasos 11553 y 12921 | Bien. Un fotograma en un sitio y el siguiente en el otro, sin barrido |
| Reiniciar | `toma_12_2_633` con reinicio en el 560 | El que reinicia, bien. Su cuerpo tarda un paso en irse de la vista del rival, como la marca del C (`bodyMarkPos`) |

La partida en red la he corrido con la aplicación, pero no la he mirado en imagen.

## 6. Red y coste

- **En memoria:** seis partidas de 15199 pasos (`12_1`, `12_2` y `12_5`) con latencias distintas, parones de 40 a 160
  pasos, dos entradas a mitad y una salida. En total, 32 muertes y 522 pasos de burla. Ninguna desincronía, y los
  mismos cuerpos en todos los equipos y en la grabación reproducida.
- **Con los programas de verdad:** el servidor y tres aplicaciones en `12_2`, con dos entradas a mitad (pasos 361 y 943) y
  cuatro parones de 1,5 a 6 segundos con el proceso suspendido. 1980 pasos, ninguna desincronía.
- **Coste:** los cuerpos añaden unos 10 µs por paso, de unos 16 a unos 26, medido con tres jugadores. Un paso dura 33 ms.

## 7. Fuera de los `12_n`

No cambia nada. En las 20 trazas solo se mueve la columna de la huella, y solo en `4a1e7bc`. No cambia ningún `.estado`.

## 8. Las pruebas nuevas

He roto 45 cosas de una en una, O1 y O2 de F11aR incluidas. **Cada una de las 32 pruebas nuevas falla con alguna.** Dos
matices:

- Poner la cámara del cuerpo también en el paso de la muerte no lo detecta nadie, y es correcto: el cuerpo que cae se crea
  después (`partida.rs:875`), así que da lo mismo.
- Quitar solo la coordenada `x` de lo que suma el transporte a `pos_previa` no lo detecta nadie; quitar el bloque entero, sí
  (`el_cuerpo_aparece_sin_camino`).

## 9. `--captura` con la máquina cargada

**Es solo de la captura y ya pasaba en `0b8d045`.** `capturar` avanza `--pasos` pasos a partir del primer fotograma. Si la
máquina va cargada, antes de ese fotograma ya ha corrido algún paso, y se suma.

Pidiendo el 300 seis veces con la máquina cargada, la build de F11a dio dos veces la imagen exacta del 301. La de F11b dio
siempre la del 300. La partida normal y la grabación no se ven afectadas, y ese código no cambia en el rango.

## Observaciones (no bloquean)

- **O1.** Lo fiel sería el eje exacto también en los niveles, regenerando los `.estado`. El informe dice que «cambiaba la
  corrida `5_3`»; son 16 grabaciones.
- **O2.** `los_cuerpos_acaban_igual`, la de los cuerpos inventados, casi solo cubre al muerto: con un cuerpo vivo que avanza
  distinto en cada equipo sigue pasando. Esa rotura la detecta la del `12_2`, que sin disco se salta.
- **O3.** Falta una prueba de la posición de la que parte el cuerpo tras el transporte (punto 8).
- **O4.** Al volver a la vida, el negro del fundido cubre solo el centro 4:3 en una ventana ancha, y en el primer paso (12919
  de mi partida) el sitio nuevo se ve sin él. `hud.rs` y `fundido.rs` no cambian en el rango. No lo he comparado con el
  original.

## Documentos

`README.md` y `docs/divergencias.md` dicen la verdad en lo que cuentan. A `divergencias.md` le faltan las dos cosas de
arriba, la esfera de las balas (E1) y el empujón tras volver (E2), si no se arreglan.

## Comprobaciones

- **`verificar.sh` sobre `168775d`:** todo 0, incluidas las 17 corridas de tanda, salvo `replay_oraculo`, que sale con 1 solo
  por `nivel_4_2` y `nivel_5_1`, como antes de la tanda (F12).
- **Los cinco commits por separado:** `clippy` y las pruebas del workspace (sin `oraculo`), 0 en los cinco.

Para quien lo rehaga, en la carpeta de notas compartidas: `F11bR_esfera` (las partidas `d_*` de E1) y `F11bR_pruebas` (mis
pruebas y parches, sin pulir).

## Veredicto de la primera pasada: se rehace

- **E1.** Las balas y los cohetes tienen que cruzar la esfera de límites del jugador antes de mirar las piezas de su cuerpo.
- **E2.** Corregir las causas falsas de `toma_12_2_633`, `recoger_12_2`, `cambio_12_2`, `mata2_12_3` y `recoger_12_3`, y llevar o
  declarar el empujón del golpe mortal que sigue tras volver a la vida.

# Segunda pasada: `168775d..f3046f2`

Los cinco commits que rehacen E1 y E2. El filtro de la esfera, la recta de la bala y las causas de los `acuerdo.txt` están
bien. Quedan dos fallos: la esfera se arrastra de más cuando el jugador cambia de sitio dentro de su propio `onUpdate`, y el
empujón del golpe mortal se pierde en los niveles con un jugador, que es el caso normal de LEVEL.

**Cómo lo he medido.** Las trazas del nativo traen `bound` y `boundsStamp` de los dos jugadores. He comparado centro y sello
con los del port, paso a paso y mientras coincide la posición, en las 73 corridas de `vectores_t9` y en partidas mías. Con la
rapidez de cada bala forzada a la del nativo quedan 5474 comprobaciones distintas de 154202. He seguido el
primer paso de cada patrón que se repite, no cada diferencia; los que he seguido salen de las causas de abajo.

## E1. La esfera se arrastra con saltos que el original no cuenta

`Obj_TrackBounds` suma `pos - prevPos`, y `prevPos` lo guarda `Obj_Move` al empezar (`Obj_SavePrevPos`, level/objects.c:1505),
**después** de `onUpdate`. Lo que `Player_Update` haga antes con `pos` no arrastra la esfera. El port toma `antes` antes de
`Jugador::paso` (mundo.rs:388), así que lo suma. Pasa en tres sitios de level2p/player.c:

| dónde | en el nativo | en el port |
|---|---|---|
| soltar el botón de apuntar tras asomarse (:3103) | la esfera se queda donde estaba asomado, a unas 70 unidades, hasta 29 pasos | vuelve con él |
| apuntar aún con velocidad de caída (:3135) | sube o baja con esa velocidad en cada paso (10 en `azar_12_3`, paso 7) | no se mueve |
| el transporte (:1136, `Player_PickSpawnPoint`) | se queda en el sitio viejo, a 6600 unidades, 23 pasos en mi partida: ninguna bala le da en el nuevo | salta con él |

**Cambia golpes.** De 2500 partidas al azar en las que uno se asoma y el otro dispara, en 22 cambia la salud. He corrido ocho en
el nativo (`a_0` a `a_7`):

- En cinco el port da un golpe que el nativo no da, o al revés (`a_0`, paso 453: 29 de salud en el port y 32 en el nativo).
  Las otras tres se separan antes en la posición.
- Con `antes` corregido solo para el ancla, las ocho van iguales en salud y posición hasta el final.

El transporte lo he visto en el nativo con `blk_b` (paso 1641) y en el port con una prueba suelta. No he buscado un golpe que
cambie por él.

Arreglo: que `arrastrar_limites` reciba la posición justo antes del movimiento, no la del principio del paso. Las pruebas
nuevas no lo ven porque ninguna apunta ni se transporta.

## E2. En los niveles con un jugador se pierde el empujón

El informe dice que en LEVEL «pasa lo mismo y el arreglo vale para los dos». Vale para `Jugador::reaparecer`, que en LEVEL se
usa con varios jugadores (y con uno solo al reiniciar a mano, como en `combate_1_1`). Tras morir con uno, `InitNewLife` (level/main_loop.c:354) conserva el objeto del jugador y tampoco borra
`knockFrames`, pero `game::partida::vida_nueva` crea un jugador nuevo y no copia `empuje` ni `empuje_pasos`. Sí copia `spin`,
por la misma razón.

En el nativo de LEVEL he corrido cuatro muertes. En las cuatro la vida nueva empieza con el empujón y lo gasta en 8 pasos:

| corrida | empujón | lo que lo mueve |
|---|---|---|
| `nivel_5_4` | (12000, -392832) | 48 unidades |
| `nivel_4_3` | (391296, -33696) | unas 6 por paso en x, sumadas a su movimiento |
| `nivel_5_3` | (-386016, 74880) | unas 6 por paso en x, restadas a su movimiento |
| `arma_fija_9_4` | (0, 393216) | 48 unidades |

En el port, las mismas cuatro mueren con 8 pasos de empujón y empiezan la vida nueva con 0. En 10 pasos sin mandos no se mueven.
`el_empujon_sigue_en_la_vida_nueva` no lo ve: usa dos jugadores también en LEVEL.

## Lo que está bien

- **El filtro de la esfera.** `d_0`, `d_1` y `d_2` van iguales al nativo. `d_4` también, con 651 forzado en la bala del 599.
- **La recta de la bala y el 343.** `mata2_12_3` va igual entera, en posición y salud.
- **Los `acuerdo.txt`.** Ningún paso baja. Con las balas y la animación de caída del nativo, `muere1`, `rebote`, `suelta` y
  `parado` van iguales hasta el final de lo comparado, y las `_12_5` hasta que vuelve en otro punto. En `mata2_12_2` el
  potenciador del 1660 es el de la fuerza. En `dig_12_5` la bala del 1335 sale a 649.
- **El cambio de `t9_level2p.rs`** no relaja nada más que el paso de la vuelta, y en él exige que el nativo lo traiga muerto.
- **Las trazas.** Commit a commit, los pasos y las columnas que cambian son los que dice el informe. `nivel_5_3.estado` también.
- **La red.** Seis partidas de 15199 pasos con parones, entradas a mitad y una salida: 30 muertes, 0 desincronías, y la misma
  esfera en todos los equipos.
- **Las pruebas nuevas.** De 27 roturas mías, 25 hacen fallar una prueba, incluidas O2 y O3. Las otras dos, en O6.
  Aparte, una alteración de la posición previa del cuerpo vivo no hizo fallar nada; no he mirado si llega a tener efecto.

## La divergencia del orden de los toques

Es real y está bien descrita, pero no explica todas las diferencias que quedan en la esfera: lo demás es E1, O5, O7 y O8.

## Observaciones (no bloquean)

- **O5. La esfera de los recogibles no gira.** El port suma el centro del modelo a la posición sin girarlo con el recogible
  (recogible.rs:349). El original lo gira en `Obj_UpdateBounds`, y hasta la primera vez que lo recalcula guarda el de su
  creación. Con el recogible girado media vuelta el centro queda hasta 50 unidades aparte, y se coge unos pasos antes o después:
  149 y 150 en `mata2_12_3`, 4978 y 4974 en la misma, 5 y 4 en `mata2_12_4`. Es anterior a la tanda, no está declarado y es la
  causa que más se repite en las diferencias que quedan.
- **O6. Sin prueba:** que los recogibles usen la esfera arrastrada, y el sello del paso anterior al aparecer. Con cada una
  rota, `sim` pasa entera.
- **O7. La bala avanza en dieciseisavos de unidad.** `Obj_Move` pasa la velocidad por la GTE con cuatro bits de fracción; el port
  usa los 16. Se aparta unas décimas en su vida. En 5 de 2500 partidas al azar cambia un golpe en el port. Con esto y el ancla,
  las ocho de E1 no tienen ni una diferencia de esfera. Es la respuesta a «otros sitios con la misma cuenta», junto con
  `enemigo.rs:3502`, que normaliza exacto donde el C usa `VectorNormalSS` (anim_cmd.c:1721); esto último solo lo he leído. Las
  dos son anteriores a la tanda.
- **O8.** Lo que suelta el muerto toca su esfera en el paso en que cae, y en el port no. Solo mueve la esfera del muerto.

## Comprobaciones

- **`verificar.sh` sobre `f3046f2`:** todo 0, salvo `replay_oraculo`, con 1 solo por `nivel_4_2` y `nivel_5_1` (F12).
- **Commits sueltos:** `clippy`, pruebas con disco (sin `oraculo`) y `replay todas`, 0 en `42165d4`, `cb03c87` y `a605c9b`. En
  `fd3b47f` falla `piloto_3_1`, en `replay` y en `grabaciones_de_regresion`, como avisa el informe. No bloquea.
- No he vuelto a mirar la pantalla ni la aplicación en red: el rango no toca `app`.

Para quien lo rehaga, en las notas compartidas, `F11bR_ancla`: las partidas `a_*`, `asoma_j0`, `blk_*` y `vida_nueva_5_3`, el
comparador `zz_lim.rs`, `zz_haz.rs`, que las hace, y `ancla_y_dieciseisavos.patch`.

## Veredicto de la segunda pasada: se rehace

- **E1.** Arrastrar la esfera solo con lo que mueve `Obj_Move`: ni la vuelta al ancla al apuntar ni el transporte cuentan.
- **E2.** Conservar el empujón del golpe mortal también en `game::partida::vida_nueva` (LEVEL con un jugador), y corregir el
  informe.

# Tercera pasada: `f3046f2..5e4ec44`

`532e84e` y `5e4ec44`. Lo que pedían E1 y E2 está hecho y coincide con el C y con el nativo. Queda un error, y es de la
esfera de límites: el informe deja para F12 una diferencia que atribuye a O5 y O8, pero la causa es otra, es de esta tanda y
cambia golpes.

## E1. Tocar a un muerto también pone las esferas en su sitio

En LEVEL2P, `Obj_CollideAll` (level/objects.c:1323-1375) solo salta los objetos borrados y los que llevan `OBJ2_NO_TOUCH`.
`Player_StartDeath` de LEVEL2P no pone esa marca. Si las esferas del muerto y del vivo se tocan, llama a los `onTouch`, que
no los separan, y después a `Obj_UpdateBounds` con los dos (:1361-1362). En cada paso junto al cadáver, las dos esferas
vuelven a su sitio.

En el port, `Mundo::choques` (mundo.rs) usa `Jugador::choca`, que es falso para el muerto, y no mira la pareja. No la separa,
y eso está bien, pero tampoco llama a `poner_limites`. La esfera del vivo sigue arrastrada y conserva otro turno de los 30
pasos, también cuando el muerto ya ha vuelto.

**Es lo que separa el transporte.** En `blk_a` y `blk_b`, con los sorteos del nativo, desde la muerte (1597) hasta la vuelta
el centro es distinto en 144 y 151 comprobaciones. Con la regla del C puesta, en ninguna, transporte incluido. Las dos que
quedan son del 884 y el 885, antes de la muerte. No son O5 ni O8.

**Cambia golpes.** Partí de una partida corrida en el nativo en la que uno muere, vuelve y los dos se separan (`base_1709`).
De 5175 continuaciones al azar, en 24 cambia la salud según esté o no la regla. Corrí las 24 en el nativo, dándole al port la
rapidez de sus balas:

| port | salud igual a la del nativo hasta el final |
|---|---|
| con la regla del C | 24 de 24, y también la posición |
| `5e4ec44` | 1 de 24 |

En `tir_base_1709_50`, paso 1924, el port quita 3 de salud y el nativo nada; en `_22`, `_52` y `_62` es el nativo el que da y
el port no. El orden en que corro las dos versiones no influye.

La búsqueda está hecha para encontrar casos, así que 24 de 5175 no dice cada cuánto pasa jugando. En una búsqueda anterior,
menos afinada, eran 4 de 1500. Hace falta pasar junto al cadáver, y el efecto dura hasta que algo vuelva a poner la esfera en
su sitio.

**Parte de la culpa es mía.** O8, en la segunda pasada, decía que lo que suelta el muerto «solo mueve la esfera del muerto», y no
miré al vivo. El fallo ya estaba en `f3046f2`.

**Arreglo:** en los mapas de partida, probar también las parejas con un muerto y, si se tocan, poner en su sitio las dos
esferas sin separarlos. Lo que he probado solo cubre a los dos jugadores; hay que mirar en el C si lo mismo vale para las
cajas, los recogibles y lo demás que toque a un muerto. Hace falta una prueba, y corregir en `F11b.md` la frase del transporte.

## Lo que está bien

- **`prevPos`.** Se guarda donde el C, y de ahí salen la esfera, los choques y el golpe cuerpo a cuerpo, por el mismo camino
  en la campaña. `a_0` a `a_7`, `asoma_j0`, `d_0`, `d_1` y `d_2` van iguales al nativo en salud y posición. La esfera solo
  difiere en 6 pasos, por los dieciseisavos (O7).
- **`safePos` al soltar la mira.** En los dos `player.c` (level:2376, level2p:3103) solo cambia `pos`; `Obj_Move` choca desde el
  `safePos` viejo. `532e84e` no mueve más traza que `combate_1_3`, desde el 1339.
- **La tabla de E2.** La he contrastado con 39 vidas nuevas del nativo, de 27 partidas de LEVEL, y con `Player_Restart`,
  `Player_NewLife`, `Player_Reset` y `Camera_Init`. No falta ningún campo del jugador. En LEVEL2P la he contrastado solo
  leyendo el C: la comparación campo a campo con el nativo no llegó a acabar.
- **`ladderTop` sin portar es razonable.** Solo cuenta si se muere dentro de una escalera, dura un paso y está declarado. En
  las 39 vidas pasa en una, de `piloto_9_1`.
- **Las trazas.** Siete `piloto_*` cambian en el primer paso tras una vida nueva. Las otras cuatro (`combate_1_1`,
  `combate_1_3` y las dos de dos jugadores) cambian en el paso del primer `REINICIAR`, que pasa por la misma lista. Los seis
  `.estado` son de partidas con vidas nuevas, y ya iban separados del nativo desde el paso 1 por la semilla.
- **`ST_RESTARTED` está bien puesto**: `state` a 0 y luego el bit, como el C. Quitarlo no cambia ni la huella de las 20
  grabaciones. No hace falta una prueba.
- **La red.** Seis partidas de 15199 pasos en los `12_n`, con parones, entradas a mitad y una salida: 0 desincronías y la misma
  huella en todos los equipos. Una tuvo unas 360 apariciones por transporte.
- **La pantalla.** Fotogramas seguidos en segundo plano con la build entregada, en `piloto_5_1` (2845 a 2860) y en un `12_2`
  (1708 a 1725). La vista sale ya en el sitio nuevo, sin camino intermedio, y el arma y la munición son las de la vida
  nueva. El negro que tapa solo el 4:3 central está declarado y en `f3046f2` era igual. La build abre a 30 pasos por segundo.

## Observaciones (no bloquean)

- **O9. Estado que sobrevive en el C y no es del jugador.** `InitNewLife` tampoco reinicia `g_NextEnemyId`,
  `g_EnemyNearRange`, las banderas de los guiones ni `g_bPrimaryObjectivesComplete`, y el port sí. No he visto efecto: en los
  24 niveles el `INIT` escribe todas las banderas que luego se leen, y también pone a 0 los objetivos. El alcance podría
  diferir en los niveles que mezclan varios; en las grabaciones no pasa. Convendría declararlo.
- **O10. Roturas.** De 33 mías, 28 hacen fallar una prueba. Las otras cinco: `ST_RESTARTED`; `pos_previa` al empezar `paso`,
  en `reaparecer` y en `heredar`, que se vuelven a poner antes de usarse o no llegan a contar; y `partida.cuerpo = None` en
  `nueva_vida`, que es anterior a este rango y no he seguido.
- **O11.** El resumen de `F11b.md` sigue diciendo que fuera de los `12_n` «no cambia nada». Vale para `168775d`, no para toda la
  tanda: `5e4ec44` cambia once trazas de niveles.

## Comprobaciones

- **`verificar.sh` entero sobre `5e4ec44` y sobre `532e84e`:** todo 0, salvo `replay_oraculo`, con 1 por dos grabaciones, las
  mismas de antes (F12).
- No he jugado a mano ni he mirado la aplicación en red.
- Al buscar las opciones de la build la abrí un par de minutos sin `--background`; pudo quitar el foco. La cerré.

En las notas compartidas, `F11bR_muerto`: `base_1709`, seis de los 24 tiros, el comparador `zz_blk.rs` y la instrumentación.

## Veredicto de la tercera pasada: se rehace

- **E1.** En los mapas de partida, que tocar a un muerto ponga en su sitio las dos esferas de límites, como `Obj_CollideAll`,
  con su prueba, y corregir en `F11b.md` la causa de lo que queda distinto en el transporte (no son O5 ni O8).

# Cuarta pasada: `5e4ec44..540e9f8`

E1 de la tercera está arreglado, y la tabla de `Obj_CollideAll` es la del C. Pero al correr en el nativo el cohete, que estaba
solo leído, sale un error que cambia golpes: **la explosión del cohete que da de lleno nace en otro sitio.** También hay dos
frases falsas en `divergencias.md`.

He corrido 87 partidas en el nativo: las 24, `blk_a`, `blk_b`, `base_1709`, las dos de F11b y 58 nuevas en el 12_1, el 12_2
y el 12_5. Al port le doy la rapidez de bala del nativo, los dieciseisavos y, donde el azar ya no va igual, un sorteo que
encaje. El port entregado llega igual en salud y posición al final en 66 de las 87. Las otras 21 se separan en el
paso siguiente a un cohete que da de lleno: en 10 cambia la salud (E1) y en 11 solo la posición, por la escala (E2).

## E1. El cohete que da de lleno estalla donde no toca

`Mundo::dar` pone la explosión en el punto del tramo más cercano a la pieza (`mas_cercano`) y cita `Projectile_OnTouch` y
`Obj_TraceMove`. Pero `Obj_TraceMove` devuelve 0 si el otro no tiene planos (obj_collide.c, `other->numPlanes`), y el jugador
no los tiene (`Player_Create` pide 0). Así que `Projectile_OnTouch` sale sin hacer nada y la explosión la crea
`Projectile_OnDamage` (level/projectile.c:372) en `obj->pos`, el final del tramo. El cohete va a 200 por paso, así que se
separan hasta unas 200 unidades.

El daño de la explosión se parte por dos cada 128 de distancia y cuenta en los pasos siguientes, así que cambia la salud:

| partida | paso | quién | nativo | port | port estallando al final del tramo |
|---|---|---|---|---|---|
| `coh_tlis_ini2_3` | 384 | J0, el que recibe el cohete | 9,15 | **0: muere** | 9,15 |
| `coh_tlis_ini1_0` y `_3` | 349 y 373 | J1, el que dispara de cerca | 26,79 | 11,15 | 26,79 |
| `coh_tlis_ini1_1`, `_2`, `ini2_1`, `ini5_0`, `_2` | 308 a 372 | J1 | 26,79 | 21,57 | 26,79 |
| `coh_tlis_ini2_0` y `_2` | 366 y 374 | J1 | 32 | 26,79 | 32 |

Contra un cadáver pasa lo mismo: en `cadaver_12_2_a2_3` (paso 1768) el nativo estalla en (2881, 702, -11451) y el port en
(2909, 696, -11436). Estallando al final del tramo sale el punto exacto del nativo.

De 3600 partidas al azar en las que J1 apunta con el bazuca, cambia la salud en 303: en 231 con J0 aún vivo y en 72 con J0 ya
muerto. Están buscadas para dar de lleno; no dice cada cuánto pasa jugando.

**De cuándo es.** Con los vivos la fórmula ya estaba antes de este rango, y yo no la vi en las tres pasadas. Este rango la
lleva a los cadáveres y la reescribe en `dar` con esa cita. No está en `divergencias.md`.

**Arreglo:** en los mapas de partida, `let en = hasta;`. Con eso, la escala de E2 y la esfera girada de E2, las 87 partidas llegan
iguales al final en salud, munición y posición. Hace falta una prueba: con ese cambio no falla ninguna de las de ahora.

## E2. Dos frases falsas en `divergencias.md`

- **«Sin escala de objetos»** dice que el empujón del cohete es 1,8 veces mayor «en el 12_1». La escala es 1,8 en los **seis**
  `12_n`, y lo he visto en el nativo en el 12_1, el 12_2 y el 12_5. El port ya tiene ese dato (`DefArma::escala_disparo`):
  multiplicar por él el eje de `golpe` da la posición del nativo. Vale corregir la frase o arreglarlo.
- **«La esfera de límites en LEVEL2P»** dice que «el recogible gira al bailar». No gira: en el nativo su rumbo es fijo, el
  de su entidad (casi siempre 2048, media vuelta; en el 12_1 y el 12_5 hay cuatro con otro). El port tiene ese rumbo en
  `r.rot`, y `esfera_recogible` no lo usa. Vale corregir la frase o girar el centro, que es lo mejor y son unas líneas.

**Los dos pasos con el centro a una unidad** salen de ahí. En el 884 J0 coge un recogible en el port, y en el nativo un paso
después. El 914 es el refresco de cada 30 pasos, que arrastra el desfase. Con la esfera girada, `blk_a`, `blk_b` y
`cadaver_12_2` quedan sin ningún paso distinto. No cambia golpes en ninguna partida.

## Lo que está bien

- **E1 de la tercera.** Las 24 partidas, `blk_a`, `blk_b` y `base_1709`: 0 diferencias de salud y la posición igual hasta el
  final. Sin la regla fallan 23 de 24.
- **La tabla contra el C.** No falta ninguna pareja, y el orden, las máscaras y las condiciones son los de `Obj_CollideAll`.
  La única diferencia es dentro de la explosión: hiere a J1 antes que a J2, y el C al revés. No le veo efecto.
- **El recogible de los dos.** Provocado 16 veces: en el nativo también lo cogen los dos, en el mismo paso y con la misma
  munición. Uno del mapa solo lo coge uno (`collideMask = 0` en `Powerup_Taken`), y el port igual.
- **El cadáver para las balas y los cohetes**, también en el nativo. Contra un cuerpo hay una sola explosión.
- **La explosión que hiere desde el paso siguiente**, igual en las partidas con cohetes.
- **El muerto no empuja ni para al vivo.** La posición es la del nativo en todas las partidas con toques al muerto.
- **La red.** Seis partidas de 15199 pasos en el 12_1, el 12_2 y el 12_5, con parones, tres entradas a mitad y una salida: 0
  desincronías y la misma huella en todos. En ellas no salió ningún recogible doble. Lo he mirado aparte: las 16 partidas,
  en dos mundos a la vez, dan la misma huella en cada paso, y el recogible desaparece una vez.
- **Fuera de los `12_n`** no se mueve ninguna traza: 20 grabaciones, 0 distintas, y ningún `.estado` cambia en el rango.
- **Las pruebas nuevas.** De 14 roturas mías, 12 hacen fallar alguna, entre ellas la de `540e9f8`. Las dos que no: estallar
  al final del tramo (E1) y pasar todas las explosiones antes que los recogibles, que solo cambia el orden de dos toques.

## Observaciones (no bloquean)

- **O12, a F12.** Los soldados y los perros tampoco tienen planos (enemy.c:508, dog.c:126), así que en la campaña el
  cohete que les da debería estallar también al final del tramo. Solo leído. Moverá trazas.
- **O13, a F12.** «El cohete que da en un soldado estalla una vez» dice que falta comprobarlo. Con jugadores, el nativo crea
  una sola explosión, por lo mismo que E1.
- **O14.** Con todos los arreglos, en 3 de las 87 partidas la esfera del jugador aún se refresca en otro paso. No cambia golpes
  ni posición. En una es un recogible en el borde de la esfera; las otras dos no las he seguido.
- **Sin comprobar en el nativo:** el orden de las granadas. Solo lo he leído: las partidas con granadas se separan en el primer
  rebote, por la física declarada.

## Comprobaciones

- **`verificar.sh` entero sobre `540e9f8`:** todo 0, salvo `replay_oraculo`, con 1 por los dos `.estado` de siempre (F12).
- No he abierto la aplicación.

En las notas compartidas, `F11bR_cohete`: las 19 partidas del cohete, tres del recogible doble, el comparador y un parche con
los tres arreglos puestos como interruptores.

## Veredicto de la cuarta pasada: se rehace

- **E1.** En los mapas de partida, que el cohete que da de lleno estalle al final del tramo (`hasta`), con su prueba.
- **E2.** Corregir las dos frases de `divergencias.md` o, mejor, arreglar las dos cosas: el empujón por la escala del cohete y la
  esfera del recogible girada con `r.rot`.

# Quinta pasada: `540e9f8..54a58c3`

E1 y E2 de la cuarta están arreglados, y no hay errores nuevos. Las 87 partidas llegan al final iguales que en el nativo en salud,
munición y posición.

## Contra el nativo

**Las 87 partidas.** No las había guardado todas en las notas; el resto lo borré al limpiar. Las he regenerado con el código de
`540e9f8` y las mismas búsquedas: las 19 del cohete, las 3 dobles y las 6 de tiros que sí estaban guardadas salen idénticas byte a
byte. Ahora están las 87 en las notas, en `F11bR_quinta`. Al port le doy lo de siempre: la rapidez de bala del nativo, los
dieciseisavos y un sorteo que encaje donde el azar no va igual.

| de 87 | `540e9f8` (cuarta pasada) | `54a58c3` |
|---|---|---|
| salud y posición iguales hasta el final | 66 | **87** |
| además, munición y cada paso de la esfera del jugador | no lo separé | 85 |
| cada recogible: sitio, esfera y si está escondido | no lo miré | 87 |

Las dos que quedan son `coh_tlis_ini1_1` (la explosión, 25 o 31 actualizaciones) y `coh_tlis_ini2_3` (el muerto que vuelve a la vida).
Son causas ya declaradas.

**Las 112 grabaciones de `vectores_t9` que puedo comparar**, con el port de antes y el de ahora: ninguna se separa antes ni tiene
más pasos distintos, y 36 mejoran. Mientras van juntos, ningún recogible es distinto. Muchas se separan pronto por el azar o las
granadas, igual que antes.

De la comparación de recogibles he quitado el del 12_2 en (86, -10287), que ya está en F12.

## Cada punto del encargo

1. **`ae1fcdd`.** `hasta` es el `obj->pos` del nativo, también si el tramo acaba en una pared: la bala aplaza ese choque
   (`OBJ2_HIT_PENDING`) y se traza antes contra los jugadores. La escala sale de los datos y es 1,8 en los seis mapas.
2. **`53a44ff`, el giro.** También en la campaña: en `nivel_4_1`, paso 297, el nativo da (2854, 597, 437), lo que dice F11b. De seis
   niveles que he corrido, en cuatro hay recogibles, y su esfera es la girada salvo en el paso en que nacen, que aún está a cero.
3. **`53a44ff`, la esfera guardada.** Es lo que hace el C, y mi parche estaba mal. El recogible es `OBJ_FROZEN`, así que
   `Obj_TrackBounds` no lo mueve. Queda la de `Pickup_Create`, sin girar, hasta que se posa o lo tocan. El dibujo también puede
   rehacerla (level/objects.c:223), pero solo con `seen`, que pide `OBJ_DELETE_OFFSCREEN`; los del 12_2 que he mirado no lo llevan.
   El que se coge mientras cae: en `recoger_12_3` pasa en el 1010, vuelve en el 2510 con `Powerup_Update`, y los recogibles del port
   van iguales los 5000 pasos. En el nativo pasa en 19 grabaciones, y ninguno de los que vuelven busca suelo otra vez.
4. **`54a58c3`.** Pasar antes las explosiones o antes los recogibles hace fallar la prueba. De 13 roturas del rango, 11 hacen fallar
   alguna. Las otras dos, en O16.
5. **Las 87**, arriba.
6. **`recoger_12_3` desde el 3060**, en O15. Es anterior a F11b.
7. **Las trazas.** En las 17 que cambian, solo cambia la columna de la huella. `nivel_4_1.estado` está justificado: el arma ya caía en
   otro sitio desde el 296, y lo que mueve el paso en que se coge es la esfera girada, que es la del nativo.
8. **Los documentos.** No he encontrado frases falsas en lo nuevo de `divergencias.md` ni del informe. No he visto las 64 partidas
   nuevas de F11b ni he repetido su cuenta de los 26 recogibles.

## Observaciones (no bloquean)

- **O15, a F12: alguna bala atraviesa la pared.** Es la causa de `recoger_12_3`. Hasta la mira, la bala no choca con el
  escenario durante `distancia / rapidez + 1` pasos (`Projectile_AimFromCamera`, level/projectile.c:870). El port saca la rapidez del
  largo de la velocidad ya truncada (proyectil.rs, `let rapidez = largo(unidades_vel(p.vel))`), que puede dar una unidad menos. En el
  3057: 1218 / 609 + 1 = 3 pasos en el port y 1218 / 610 + 1 = 2 en el nativo. En ese paso de más, la bala cruza la pared y sigue. Con
  la rapidez entera, `recoger_12_3` queda sin nada distinto en sus 5000 pasos. El paso de más sale en 4 de 1123 tiros. Viene de
  `44cabe0` (10 de diciembre), y la línea es la misma en la campaña. No he visto que cambie un golpe, pero podría: una bala así puede
  dar a alguien detrás de la pared. No está en `divergencias.md`.
- **O16.** No hace fallar ninguna prueba que un muerto deje sin rehacer la esfera del recogible que toca, ni aplicar también en la
  campaña el arreglo del cohete. El código está bien en las dos.
- **O14:** una era el recogible sin girar. Las dos que quedan son las de arriba.
- **Sin comprobar en el nativo:** el orden de las granadas, como antes.

## Comprobaciones

- **`verificar.sh` entero sobre `54a58c3`:** todo 0, salvo `replay_oraculo`, con 1 por `nivel_4_2` y `nivel_5_1`, los de siempre (F12).
  `replay todas`: 20 grabaciones, 0 distintas.
- **La red:** seis partidas de 15199 pasos en el 12_1, el 12_2 y el 12_5, con parones, entradas y una salida: 0 desincronías.
- No he abierto la aplicación.

En las notas compartidas, `F11bR_quinta`: las 87 partidas, el comparador (ahora también de recogibles) y la instrumentación, con el
interruptor `RAP` para O15.

VEREDICTO: OK
