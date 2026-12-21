# vectores_t9: los datos del nativo de LEVEL2P para T9

Corridas de `nativo_level2p` (el nativo propio, `tools/nativo`) que lee `tools/oraculo/tests/t9_level2p.rs` con
`ORACULO_VECTORES` apuntando aquí. La marca `t9.txt` dice que la carpeta es esta.

Cada carpeta es una grabación del port (`<g>/<g>.opgrab`) y lo que el nativo dejó al correrla
(`oraculo nativo <imagen> <g>.opgrab <carpeta> --vectores LISTA …`):

- `level2p_12_1`, `apuntar_level2p_12_1`: las dos grabaciones de LEVEL2P de `grabaciones/oraculo`.
- `azar_12_1` … `azar_12_7`: los dos jugadores con mandos al azar, una por escenario (lista `t9/lista_a.txt`).
- `pot_12_*`: partidas con el truco de soltar potenciadores (`--trucos 0x1`, `CHEAT_DROPS`) para que se cojan
  (lista `t9/lista_c.txt`).
- `dig_12_1` … `dig_12_6`: partidas en las que los dos jugadores se buscan y se disparan, hechas con el nativo en el
  bucle (`t9/piloto_lucha.py`). Llevan `jugadores.txt` (los dos jugadores al final de cada paso, de la traza del
  nativo: `t9/jugadores.py`) y `acuerdo.txt`: el paso hasta el que el port tiene que dar lo mismo y por qué para ahí.

`vectores/<Función>.txt` son las llamadas de cada función de la lista, con sus argumentos, lo que apuntan antes y
después y la memoria que cambia; `<g>.llamadas.txt`, cuántas veces se llamó cada función en cada paso (el recuento de
`ejecucion` de funciones.csv sale de ahí: `t9/recuento.py`).

## Lo que añadió el REHAZ de T9 (t9b)

Las corridas nuevas salen del nativo de `oraculo_moh/t9b/target_nativo`, que tipa el `ctl` de los recogibles de LEVEL2P
como `PickupCtl` (commit 00b2ae0 del repo), con la lista `t9b/lista_t9b.txt` (`t9b/vec.sh`). Las grabaciones del port
se hacen de la entrada del nativo con `t9b/herr` (`hacer_grab PLANTILLA ENTRADA SALIDA`, con `ARMAS=k` y `SEMILLA=n`);
las del piloto, con `t9b/grab_piloto.sh` (el escenario `e` del nativo es el nivel 12_<e+1>, semilla 1).

- `jugadores.txt` de `dig_*` lleva además `ojo=` (la altura del ojo de su cámara) y `ctl.ctlMode=`
  (`t9b/jugadores.py`); los campos de antes son los mismos (`jugadores_t9.txt`, el de T9).
- `dig_12_2/acuerdo.txt`: 1163 (era 1162, `acuerdo_t9.txt`; observación de T9R).
- `ojo_12_1`, `ojo_12_2`: se agachan girando apuntando (modos 0 y 1) y sin apuntar (modo 7): el vaivén del ojo (A5).
- `modos_12_1` … `modos_12_5`: un juego de armas cada una (0 a 4); cambian de arma y apuntan: los modos de control
  de cada arma (`Player_GetCtlMode`) y el cambio de arma agachado (`Player_SelectWeapon`).
- `centro_12_1`: miran arriba y abajo y mantienen L3 (`CTL_FREE_AIM` en el esquema 1): `PlayerPitchCenter`.
- `recoger_12_2`, `recoger_12_3`: el piloto `t9b/piloto_recoger.py` (el nativo en el bucle, con CHEAT_DROPS): se
  hieren, mueren, y el vivo va a por lo que se suelta y a por la salud cuando está herido. Llevan `acuerdo.txt`.
- `radar_12_2`, `radar_12_3`, `radar_12_3b`: las mismas partidas de `recoger_*` con los vectores de `Radar_Draw` solo
  en los pasos en que cambia la salud (`--vectores-pasos`): el anillo de salud.

Nada de esto va al repo: son datos del disco y del nativo.
- `tipo_12_1_301`, `tipo_12_5_305`: las mismas partidas que `pot_12_1_301` y `pot_12_5_305` (su grabación, renombrada)
  con el nativo que tipa el `PickupCtl` (sin `jugadores.txt`: las `pot` no se siguen paso a paso).
- `caida_12_1_301`: la de `pot_12_1_301` con solo `Powerup_UpdateFalling` en los pasos 31-33 (`--vectores-pasos`):
  los recogibles del arranque se posan en el paso 32.
- `mata2_12_2` … `mata2_12_6`: el piloto con el que se deja matar sin ir a curarse (6000 pasos): más muertes y
  potenciadores que coge el vivo (Powerup_Grant, Powerup_Expire). Las dos primeras empiezan como `recoger_*`. Todas llevan su `acuerdo.txt` salvo `mata2_12_6`, que va igual los 6000 pasos.

## Lo que añadió el segundo REHAZ de T9 (t9c)

- `suelta_12_2`, `cambio_12_2`, `parado_12_2`, `lento_12_2`, `rebote_12_2` (E4 de T9R 2.ª; `t9c/e4`): el vivo coge
  lo que se suelta (`Powerup_OnTouchDrop`), el cambio de munición (`Powerup_OnTouchSwapAmmo`), el rival parado
  (`Powerup_OnTouchFreeze`), el rival lento (`Powerup_OnTouchSlow`) y las balas que rebotan (`Powerup_OnTouchRicochet`):
  una llamada con `vuelve=1` cada una. Son la entrada de `mata2_12_2` (nivel 12_2, semilla 1) hasta la primera muerte
  (el jugador 0, en el paso 1659 en `suelta_12_2`; el 1 lo mata y lo toca en el paso siguiente): `suelta_12_2`, sus 1800 primeros
  pasos sin trucos (lo que se suelta es la munición, con el que lo toca como anunciado); las otras cuatro, con
  CHEAT_DROPS y 1699 pasos, con los botones del jugador 0 cambiados en algunos pasos de los 150 de antes de morir
  (`t9c/e4/buscar.py`: cambia cuántas veces se llama a `rand` antes de la muerte y con ello la clase de
  `rand() & 0x1F`) hasta dar cada clase (cogidas en los pasos 1608, 1659, 1673 y 1661). Salen del nativo de `t9c/e4/target_nativo` (`t9c/e4/vec.sh`), que con `--vectores-ctl` saca además
  los campos propios del `DropCtl` de lo que se suelta (`*obj.ctl.drop.ammo[i]`, `*obj.ctl.drop.slots[i]`). Llevan
  `acuerdo.txt` en el 121, el de `mata2_12_2` (los mismos pasos).
- `vuelta_12_5a`, `vuelta_12_5b`, `vuelta_12_5c` (E2 de T9R 2.ª; `t9c/vuelta.py`): la entrada de `mata2_12_5` hasta el
  paso 1545. Luego el jugador 0, que muere en el 1546 (el cuerpo acaba en el 1617), no pulsa nada hasta el 1619 y
  después solo un botón: L2 (a), R2 (b) o L3 (c), desde el 1620. En el nativo, con L2 y R2 vuelve en el 1620 y con L3
  no (vuelve en el 1846, cuando se acaba la espera): la máscara 0xF0FF de `PlayerBody_UpdateDead`. Son 1700 pasos
  (a, b) y 1900 (c), con el `acuerdo.txt` de `mata2_12_5`.
- `centro_12_2` (E3 de T9R 2.ª: l3y; `t9c/centro`): la de `modos_12_1` (juego de armas 0). En cada vez que apunta,
  del 9.º al 16.º paso lleva L3 y la cruceta a la derecha, y del 17.º al 22.º solo la cruceta. En los modos 0 y 1
  (apuntar con tiro a tiro y automática), con L3 no se lee la guiñada, y al soltarlo empieza desde lo que tenía; en los
  fijos 5 y 6 gira. Va igual los 560 pasos.
- `acuerdo.txt` de `mata2_12_3` y `recoger_12_3` (329) y de `mata2_12_5` (584), con la causa que se vio en E5 de
  T9R 2.ª (`t9c/e5/dist.py`). En LEVEL2P las balas chocan con las piezas del cuerpo del jugador (`body.def->parts`) y
  el port con las del arma. Divergencia declarada «Las balas dan en las piezas del arma»: no son de los proyectiles. Los
  textos de antes están en `t9c/acuerdo_antes/`.
- `muere1_12_2` (E3 de T9R 2.ª: dso; `t9c/muere1/buscar.py`): la entrada de `mata2_12_2`, con los botones del jugador 0
  cambiados en algunos pasos de los 120 de antes de su muerte (la variante 6), hasta que muere de pie con MUERE_1
  (`bodyAnim` 0x20, en el paso 1597), que no salía en ninguna otra corrida: el sonido de la caída en su fotograma 0x31.
  Son 1760 pasos, con el `acuerdo.txt` de `mata2_12_2` (121).

## Lo que añadió el tercer REHAZ de T9 (t9d)

- `caduca_12_1_301` (E1 de T9R 3.ª; `t9d/caduca`): la grabación de `pot_12_1_301` con vectores solo de los pasos 1795
  a 1806 (`--vectores-pasos`) de `Powerup_Update`, `Powerup_Taken` y `Powerup_UpdateHidden`. Ahí un recogible soltado
  cuenta su vida (`timer` de 10 a 0) y en el 1805 llega a 0 y `Powerup_Update` llama a `Powerup_Taken`. En las demás
  corridas las 300 llamadas se gastan en los recogibles del mapa, que no caducan (`timer = -1`). Sin `jugadores.txt`
  ni `acuerdo.txt`.
- `Powerup_OnTouchAchilles.txt` en `mata2_12_5` y `Powerup_OnTouchBlink.txt` en `muere1_12_2` (E2 de T9R 3.ª;
  `t9d/e2`): las dos llamadas de cada una (la del muerto, `vuelve=0`, y la cogida del vivo, `vuelve=1`), en los pasos
  1546 y 1597. Salen del nativo de `t9b/target_nativo` con la lista de esas dos funciones sobre la grabación entera.

## Lo que añadió el cuarto REHAZ de T9 (t9e)

- `expira_12_2_1292`, `expira_12_2_1891`, `expira_12_5_2729`, `expira_12_5_3167` (E1 de T9R 4.ª; `t9e/expira.sh`): los
  vectores de `Powerups_Update`, `Powerup_Expire` y `Player_Reset` solo en los pasos de alrededor de cada vez que se
  quita un potenciador (`--vectores-pasos`), en las grabaciones de dos corridas nuevas del piloto
  (`t9e/piloto_pot.py`, `t9e/pila.sh`: el de `t9b/piloto_recoger.py` con el jugador 0 dejándose matar hasta el paso
  3600 y luego el 1; `pila_12_2` en el nivel 12_2 y `pila_12_5` en el 12_5, 6000 pasos con CHEAT_DROPS; grabaciones
  del port con `t9b/grab_piloto.sh`). En las demás corridas las 300 llamadas de `Powerups_Update` se gastan con la
  lista vacía. Hay potenciadores que cuentan y llegan a 0 en los cuatro; en `expira_12_2_1292`, el `Player_Reset` del
  paso 1291 quita con `flag` uno que corre (el 7, con 652); en `expira_12_5_2729`, el jugador lleva dos y se acaba el
  segundo. Su `Player_Init.txt` sale de otra corrida de la misma grabación sin `--vectores-pasos` (la lista solo con
  `Player_Init`, `t9e/expira/init_*`). Sin `jugadores.txt` ni `acuerdo.txt`.
- `mira0_12_2` (observación de T9R 4.ª, el modo 0 de 63ee0eb; `t9e/mira0`): la entrada de `centro_12_2` con la última
  vez que apunta en el modo 0 (desde el paso 505; después no hay modo 1) cambiada: la cruceta a la derecha, sin L3, del
  3.er al 10.º paso, mientras la animación del arma suelta la mira (`PL_ANIM_NO_AIM`, pasos 505-515). Ahí `spin.y` es
  lo que cambia `yaw + aimYaw · 8`. Va igual los 560 pasos (sin `acuerdo.txt`), con su `jugadores.txt` y la traza.
  Una primera versión sobre `modos_12_1` (`t9e/mira0_v1`) no sirvió: en ella el modo 1 sin mover la mira deja al
  quitarse `PL_ANIM_NO_AIM` (paso 332) un `spin.y` de 17 unidades que el port no tiene (la geometría del arma).

## Lo que añadió el quinto REHAZ de T9 (t9f)

Todas son ventanas de pasos (`--vectores-pasos`) con `ventana.txt` («A B», los pasos de la ventana): las pruebas que
siguen la partida dejan sin comparar lo que el nativo hace después de la ventana. Salen del nativo actual
(`t9b/target_nativo_verif`, con el `DropCtl` tipado; el de `t9b/target_nativo` no tiene `ctl.drop.*`), con
`t9f/ventana.sh` (lista entera de T9, `t9f/lista_t9f.txt`, y `jugadores.txt`) o `t9f/ven2.sh` / `t9f/ven2_todo.sh`
(unas pocas funciones, sin `jugadores.txt`). El `Player_Init.txt` de cada una es el de la corrida entera de la misma
grabación (o, en `aire_12_5_2849`, el de una corrida de los pasos 0-1).

- `toma_12_2_633` (E2 de T9R 5.ª): `pila_12_2`, pasos 625-641, lista entera. En el 633 corren
  `Powerup_OnTouchDamageDown` y `Powerup_InitDamageDown`. `jugadores.txt` y `acuerdo.txt` (121, el de `mata2_12_2`).
- `pausa_12_5_2075` (E1): `pila_12_5`, pasos 2068-2082, lista entera. En el 2075 muere el jugador con un potenciador
  que corre (FORCE, 1039) y `Powerups_Pause` lo deja en −1038. `jugadores.txt` y `acuerdo.txt` (584, el de
  `mata2_12_5`).
- `oculto_12_3_1650`, `oculto_12_1_1670`: `Powerup_UpdateHidden` cuando un recogible escondido vuelve.
- `suelta_12_5_3528`: `Powerup_OnTouchDrop` y los que llama, con la munición del `DropCtl`.
- `vuelta_12_2_1291`: `Player_Reset` y `Powerups_Resume` del rival.
- `herida_12_2_943`: `Obj_Hurt` y `Player_AddKills`, pasos 938-1240. El herido lleva DAMAGE_DOWN; el causante, no.
- `reinicio_12_1_2524`: `inl_ResetPlayer` con el jugador cabeceando.
- `mirada_12_1_210`, `cabeceo_12_1_201`: `apuntar_level2p_12_1` cabeceando (`Player_AimCamera`; `PlayerAxisWith`, pasos
  201-240). `PlayerAxisWith` solo tiene un argumento y la deduplicación deja una llamada por corrida: `cabeceo_12_1_201`
  sale con `--vectores-repetidas 1` (todas las llamadas de la ventana).
- `locutor_12_2_25`: `SoundQueue_Update` en los pasos 1-200 de `mata2_12_2`, con `--vectores-repetidas 1` (no tiene
  argumentos): las tres voces del anuncio del comienzo, que suenan en los pasos 25, 55 y 78.
- `lejos_12_3_6219`: `PlayerScaleAim` con un enemigo lejos bajo la mira (`pot_12_3_303`).
- `granada_12_2_186`: `Player_UseWeapon` y `Player_ThrowGrenade` con la granada (`centro_12_2`).
- `bazuca_12_3_1432`: `Player_Fire`, `Player_UseWeapon` y `Projectile_Create` con el bazuca (`azar_12_3`).
- `aire_12_5_2849`: `Powerup_OnTouchAir` y `Powerup_InitAir` en el paso 2849 de `pila_12_5s7` (`t9f/cob`), una corrida
  del piloto que no estaba en ninguna carpeta. Con `Powerup_Grant`, `Powerups_Update` y los de coger.

## Lo que añadió el sexto REHAZ de T9 (t9g)

Ventanas de pasos (`--vectores-pasos`, con `ventana.txt`) del nativo actual (`t9b/target_nativo_verif`), sacadas con
`t9g/ven.sh OPGRAB NOMBRE A-B LISTA` (unas pocas funciones, sin `jugadores.txt` ni traza). El `Player_Init.txt` de cada
una es el de la corrida entera de la misma grabación.

- `toque_12_4_6665`: `Player_OnTouch` e `inl_MinOf` (`t9g/lista_toque.txt`) en los pasos 6660-6670 de `pot_12_4`: los
  dos jugadores pegados, con el empuje por encima del tope (a > b, 0x320000) en 6665-6667.
- `empujon_12_2_553`: `Player_Control` y `PlayerBody_Update` (`t9g/lista_empujon.txt`) en los pasos 553-566 de
  `mata2_12_2`: el empujón de un golpe (knockFrames de 8 a 0) entre las dos llamadas de cada paso.
- `toque_12_2_1663` y `toque_12_2_4657`: `Player_OnTouch` e `inl_MinOf` en los pasos 1658-1670 y 4655-4715 de
  `mata2_12_2`, con un jugador muerto junto al otro (ajk4, `t9g/ajk4.py` y `t9g/ajk4_tr.py`). En la primera el muerto
  es el jugador 1 y la llamada es la del 2, que no resuelve el choque; en la segunda el muerto es el 2, a 307 o más por
  la distancia de `inl_ApproxLen2` (el umbral es 300).
- `caida_12_2_1647` (`muere1_12_2`), `caida_12_2_1418` (`recoger_12_2`), `caida_12_2_1684` (`mata2_12_2`) y
  `caida_12_5_1607` (`mata2_12_5`): `PlayerBody_UpdateDead` (`t9g/lista_caida.txt`) en el paso en que el cuerpo da
  contra el suelo, con la semilla y la voz que suena (las dos muestras de la caída, 25 y 26).

Y además:

- `modos_12_1` a `modos_12_5`: `jugadores.txt` lleva ahora el zum de cada jugador y su meta (`ctl.zoom`,
  `ctl.zoomGoal`), sacados de la traza de `t9b/modos/modos_12_*` con `t9g/jugadores.py` (el de `t9b` con `zoom` y
  `zoomGoal`). Los de antes están en `t9g/jugadores_antes` (sin los dos) y `t9g/jugadores_zoom` (solo con el zum); lo
  demás es igual.
- `t9g/ven/traza_12_2_3199` (no está aquí): `World_TraceLine` y `Player_ThrowGrenade` en los pasos 3198-3200 de
  `azar_12_2`. El trazado de la granada va del punto de atrás a la mano y da en un triángulo que mira hacia atrás; el
  port lo trazaba al revés (el arreglo de la colocación de la granada).
