# Vectores de T2 (M02: proyectiles y choques)

Los lee `tools/oraculo/tests/t2_m02.rs` con `ORACULO_VECTORES` apuntando aquí y `OPENPATTERSON_DISC` (`t2\prueba.sh` pone las dos); sin la variable, las pruebas se saltan con un aviso.
Una carpeta por nivel (`1_1` … `9_4`, los 22 de `grabaciones/oraculo` de LEVEL) con un `.txt` por función, en el
formato de `tools/nativo/FORMATO.md`.

## De dónde salen

- `oraculo_moh\t2\todas.sh`: el nativo de cada grabación con `--vectores t2\lista.txt --vectores-max 60` (las funciones
  de `collide.c`, `floor.c`, `walls.c`, `decal.c` y las inline de `obj_collide.c` y `projectile.c`); deja
  `t2\w_<nivel>\vectores`.
- `oraculo_moh\t2\todas_obj.sh`: lo mismo con `t2\lista_obj.txt` (las 47 de `Obj_*`, `Projectile_*`, `Bullet_*`…), ya
  con las piezas de los `Obj` (`*arg.parts[i].campo=`, nativo 6eacc9b). También escribe en `t2\w_<nivel>`.
- Después se copian a `vectores_t2\<nivel>\` los `.txt` de las dos listas.

Como mucho 60 llamadas por función y nivel: las cuentas de las pruebas son de esas, no de todas las que hace el nativo
(las de todas están en `t2\w_<nivel>\nivel_<nivel>.cobertura.txt`).

## Rehacerlos

Con el nativo compilado en `oraculo_moh\target` (`tools/nativo`, `CARGO_TARGET_DIR`), `bash t2/todas.sh` y
`bash t2/todas_obj.sh` desde `oraculo_moh`, en segundo plano (unos 20 minutos cada uno), y la copia de arriba.

## Qué no traen

- Los punteros sin tipo de estructura traen solo sus primeros 32 bytes: el `v2` de un `TraceHit` se busca en las
  zonas del nivel (`impacto` en la prueba).
- El `AiBlock` (`obj->ai`) no se vuelca: la rama con IA de `Obj_SlideOnWalls` queda sin comparar.
- Las palabras de la RAM que no cambian no salen en las líneas `mem`.

## La mira (`<nivel>/mira/`)

Para `t2_m02::mira_del_jugador`: todas las llamadas (también las repetidas) de `Player_UpdateAim` y, de
las que hace desde ella, `World_TraceLine`, `Obj_TraceSphere` y `Obj_TraceLine`, en los 19 niveles de LEVEL que llegan
a mirar y en la grabación de dos jugadores (`2p_12_1`).

- `oraculo_moh\t2b\mira.sh` (y a mano `level2p_12_1`): `oraculo nativo ... --vectores t2b\lista_mira.txt
  --vectores-max 100000 --vectores-repetidas 1`, que deja `t2b\w_<nivel>\vectores`. La lista trae también `Obj_Hurt`:
  en ninguna de las 23 corridas hay una llamada con `invulnFrames` distinto de 0.
- `python t2b\copiar_mira.py`: copia aquí solo las llamadas desde `Player_UpdateAim` y los campos que usa la prueba
  (85 MB en vez de unos 700).

## Los objetos que ve la mira (`<nivel>/mira/objetos.txt`)

Para `t2_m02::objetos_que_ve_la_mira`: tipo, `flags` y `flags2` de los objetos del escenario (0x1770-0x177F) de las
trazas del nativo de `t2b\w_*` (`python t2b\copiar_objetos.py`). Ninguna corrida tiene una `TYPE_BOX2` (0x177A): en la
de 4_1, la única con una en su mapa, `BoxProp_Create` no se llama (`t2c\w_4_1`, lista `t2c\lista.txt`).

## Dos jugadores con los mandos cambiados (`2p_12_1_cambiada/`)

Para `t2_m02::radio_del_otro_jugador_en_la_mira` (y `mira_del_jugador`, que también la recorre): la grabación
`level2p_12_1` con los mandos de los dos jugadores cambiados, para que el programa del arma del jugador 1 también
cambie su `boundRadius`. `2p_12_1_cambiada\level2p_12_1_cambiada.opgrab` la escribe `oraculo_moh\t2d\cambiar`
(`cargo run --release -- ENTRADA SALIDA`, sobre `grabaciones\oraculo\level2p_12_1.opgrab`); sus vectores de la mira
salen como los demás (`oraculo nativo ... t2b\w_2p_12_1_cambiada --vectores t2b\lista_mira.txt --vectores-max 100000
--vectores-repetidas 1` y `python t2b\copiar_mira.py`).

## `Vec_AnglesTo` al azar (`azar/Vec_AnglesTo.txt`)

Para `t2_m02::vec_angles_to_al_azar`: 20000 llamadas al `Vec_AnglesTo` del C compilado en el nativo, con entradas al
azar (la mitad, puntos enteros en todo el rango de 16 bits, para que la diferencia dé la vuelta):
`nativo_level --disco <cue> --semilla 7 --angulos-prueba 20000:<este archivo>`. Ninguna grabación llega a una
diferencia de 0x8000 o más: `oraculo_moh\t2d` saca todas las llamadas de `Vec_AnglesTo` de las 23 corridas (889, la
mayor 3320; `t2d\maxd.py`), y `V2_StartDive` no se llama en ninguna.
