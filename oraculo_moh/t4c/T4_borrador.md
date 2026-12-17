# T4 — M04: animación, matrices, poses y texturas animadas (informe, rehecho por segunda vez tras T4R)

Sesión T4 de la auditoría de openpatterson_rust frente al nativo del decomp (`tools/nativo`). Base: 336bf24
(cierre de T3). Son las 128 funciones de `anim.c`, `anim_cmd.c`, `matrix.c`, `pose.c` y `tex_anim.c`: 61 V,
54 T y 13 P. Commits 5624fb3 a 883256e, todos locales y sin push.

- **La primera entrega** (5624fb3 a 5822934) está en `T4_1.md`. Su revisión, `T4R_1.md`, la devolvió por dos
  errores: el perro nacía como el soldado, y tres excepciones tenían llamadas antes de diferir.
- **La segunda** (8b360af a 84bde77) está en `T4_2.md`. La revisión `T4R.md` aceptó el perro, 813f7e3 y lo demás, y
  la devolvió por un error nuevo (E1): las órdenes que reciben el objeto **por una variable** no veían al jugador
  muerto, y en el C sí lo ven.
- **Esta entrega** (b1bc38b a 883256e) corrige ese error. Lo demás no se toca.

## Resumen

- **71 funciones con comparación real contra datos del nativo:**
  - 66 dan «igual» y 5 «arreglado»: `Obj_AngleTo`, `Obj_ApplyAnimMotion`, `Ai_Step`, `AnimCmd_GetQuadrant` y, en
    esta entrega, `AnimCmd_Query`.
  - Las otras 57 llevan excepción con su motivo comprobado y contado.
  - Ninguna «igual» queda sin comparar.
- **E1 de T4R, un objeto por puntero se da aunque esté muerto** (b1bc38b).
  - `Ctx::objeto` pedía `o.vivo`. En el C, las órdenes que reciben el objeto por una variable usan el puntero tal
    cual, sin mirar `OBJ_DEAD`: `AnimCmd_Query` (anim_cmd.c:999-1025), `AnimCmd_SetOnObj` (:664-677),
    `AnimCmd_GetQuadrant` con tipo −1 (:1525-1527), `AnimCmd_RequestTo` y `AnimCmd_FaceObj`.
  - Solo las búsquedas por tipo saltan a los muertos: `Obj_FindByType` (`por_tipo`, 813f7e3) y
    `Obj_FindNearestOfType` (`mas_cercano`). Ahora el port sigue al C en los dos caminos.
  - **Prueba nueva:** `anim_cmd_query` compara 1125 llamadas a `AnimCmd_Query` con el `Ctx` del juego, 265 de
    ellas con el jugador muerto. Usa vectores nuevos del nativo de 1_3 hasta el paso 1580.
  - Sin el arreglo falla en 233 llamadas, todas con el jugador muerto. La primera es `1_3 llamada 2028 (paso
    1450)`: el nativo escribe la distancia al cuerpo (`vars[0]` 255) y el port no escribía nada.
- **Efecto en las trazas** (7edf4ed). Cambian 8 `.estado` y 8 trazas de regresión, las mismas que predijo T4R.
  - Ninguna primera diferencia de soldados o jugador se mueve.
  - Las 8 trazas de regresión se separan 1 o 2 pasos después de que muera un jugador.
- **E1 de T4R_1, el perro nace colocado** (8b360af).
  - `Dog_Create` (dog.c:131-132) hace `Obj_PlaceAtEntity` y `Obj_UpdateMatrix` antes de volver a
    `Entity_SpawnPosed`. Por eso el perro da su primer paso del programa ya en su sitio, y su matriz lleva el
    giro de su entidad.
  - El origen y la matriz identidad (4172efd, 628a349) quedan solo para el soldado. `al_nacer` dice cómo deja
    la creación a cada clase. No hay más clases que pasen por `Enemigo`: `ClaseActor` es soldado o perro.
  - **Prueba nueva:** `personaje_al_nacer` compara 47 llamadas a `Obj_SetAnim` desde `Entity_SpawnPosed`.
    Sin el arreglo falla en el perro de 1_3, paso 224: el nativo lo tiene en su sitio, con `rot.y` 625 y la
    matriz girada, y el port lo tenía en el origen con la identidad.
- **E2 de T4R_1, las tres excepciones rechazadas ya se comparan.** Lo hacen con el código del juego: el `Ctx` del
  personaje, abierto a las pruebas con `orden_del_personaje` (2b6d4b4).
  - `AnimCmd_GetQuadrant`: 26 llamadas. Al compararla apareció un fallo, ya arreglado (813f7e3):
    `Obj_FindByType` no da el jugador muerto (`OBJ_DEAD`), y el port sí lo daba. En 1_3, paso 1520, el port
    dejaba el cuadrante 3 y el nativo 0 y 0.
  - `AnimCmd_FindScenePoint`: 872 llamadas, «igual».
  - `AnimCmd_SendMsgSelf`: 15 llamadas, frente al `Msg_Send` del nativo, «igual».
  - Están también las llamadas del paso 90 de `arma_fija_9_4` y la del 247 de 1_3, con vectores nuevos del
    nativo.
- **Por qué se separa el soldado de `arma_fija_9_4` en el paso 91: por el azar, no por M04.**
  - El soldado lo decide su programa con `AnimCmd_RandomVar`.
  - Su `vars[14]` vale 71 en el nativo y 75 en el port desde el paso 64, y `rand` es distinto desde el
    paso 1: divergencia declarada «Dos generadores aleatorios».
  - En el paso 90, el nativo toma la rama de girarse y el port la de esperar. Ver «E2».
- **Efecto en las trazas de la segunda entrega** (84bde77):
  - Los `.estado` de 1_3 y 4_3 solo mejoran (menos pasos distintos y dos sonidos más iguales en 1_3), y
    ninguna primera diferencia se adelanta.
  - Cambian 4 de las 20 trazas de regresión. Por el perro: escalera_1_3_0 y piloto_1_3. Por el jugador
    muerto: piloto_1_1, piloto_1_3 y piloto_5_1. Lo sé porque quité cada arreglo en su worktree.
- **La divergencia del ojo sin dibujar** dice ahora lo del origen del mundo en el paso justo después de nacer,
  como pidió T4R.

## Arreglos

Los siete están en `crates/sim/src/enemigo.rs`. Sus pruebas leen el estado del nativo: los vectores de
`tools/oraculo/tests/t4_m04.rs` y las trazas `.nativo` de `grabaciones/oraculo`. Cada una falla sin su arreglo
(ver «Cómo se demostró que fallan antes»). El primero es de esta entrega; los dos siguientes, de la segunda.

### Un objeto por puntero se da aunque esté muerto (b1bc38b) — E1 de T4R

- **Qué hacía mal el port.** `Ctx::objeto` («El objeto de un valor de variable») buscaba el objeto de una
  referencia con `o.h == h && o.vivo`. Con el jugador muerto (`vivo = !j.vuelo && j.muerte == 0`) o con un
  soldado muerto, daba `Sujeto::Nada`. El filtro venía de 8d97293, de antes de T4.
- **Quién lo usa:**
  - `AnimCmd_Query` (orden 46: el sujeto, arg. 4, y el objeto de `QRY_DIST_ARG`);
  - `AnimCmd_SetOnObj` (orden 31, arg. 4);
  - `AnimCmd_GetQuadrant` con tipo −1 (orden 55, arg. 3);
  - `AnimCmd_RequestTo` y `AnimCmd_StateTo` (órdenes 63 y 64) y `AnimCmd_FaceObj` (orden 70).
- **Qué hace el C.**
  - Cada una toma el `Obj *` de `Anim_EvalArg` y lo usa tal cual, sin mirar `OBJ_DEAD`: `AnimCmd_Query`
    (anim_cmd.c:1012, y solo busca por tipo si es 0), `AnimCmd_SetOnObj` (:669), `AnimCmd_GetQuadrant` (:1526),
    `AnimCmd_RequestTo` (:1645), `AnimCmd_StateTo` (:1656) y `AnimCmd_FaceObj` (:1708).
  - Solo saltan a los muertos `Obj_FindByType` (objects.c:1931), `Obj_FindNearestOfType` (ai_sight.c:394),
    `Obj_FindNearest` (:437) y `SYS_SOLDIERS_NEAR` (anim_cmd.c:1969).
- **Qué devuelve cada consulta con el jugador muerto, en el C y ahora en el port:**
  - `QRY_HEALTH`: su `health`, 0;
  - `QRY_DIST` y `QRY_ANGLE`: la distancia y el ángulo al cuerpo;
  - `QRY_SEES` y `QRY_SEES_NEAR`: lo que dé `Ai_CanSee` con el cuerpo, que no mira `OBJ_DEAD`;
  - `QRY_OBJ`: su puntero;
  - `QRY_HEARS` no mira el sujeto: oye los sonidos igual, vivo o muerto.

  Antes, con `Nada`, el port no escribía la variable en `VIDA`, `DIST`, `ANGULO` y `ALTURA`, y en `VE`/`VE_CERCA`
  escribía 0 («no ve a nadie»).
- **El arreglo.** `objeto` da el `Otro` de esa referencia, vivo o muerto. Los borrados salen de la vista, y para ellos
  sigue dando `Nada`.
- **Los demás `vivo` de M04, con la misma regla:**
  - `por_tipo` (`Obj_FindByType`) y `mas_cercano` (`Obj_FindNearestOfType`) siguen pidiéndolo, como el C;
  - `SOLDADOS_CERCA` (`SYS_SOLDIERS_NEAR`) también;
  - `atiende` (qué jugador atiende un personaje con dos jugadores) es divergencia declarada de 2P;
  - `Ai_Chase` (`perseguir`) da el blanco por perdido si está roto (`OBJ_BROKEN`), no si está muerto, como el C.
- **La prueba que fallaba.** `t4_m04.rs::anim_cmd_query` (ver «E1 de T4R: la prueba»). Sin el arreglo falla en 233
  llamadas, todas de 1_3 desde el paso 1450. La primera es `1_3 llamada 2028 (paso 1450)`: el nativo escribe en
  `vars[0]` 255, la distancia al cuerpo, y el port lo dejaba en 0.
- **En las trazas** (7edf4ed). Cambian 8 `.estado` del oráculo y 8 trazas de regresión: las mismas que T4R vio con
  su variante `x`. El detalle está en «E1 de T4R: la prueba».

### El perro nace colocado y con la matriz de su entidad (8b360af) — E1

- **Qué hacía mal el port.** 4172efd y 628a349 trataban igual a todo `Enemigo`: `rot_matriz: [0; 3]` al
  crearlo, y el primer paso del programa con `pos` y `rot` a 0. Eso incluía al perro.
- **Qué hace el C.**
  - `Enemy_Create` (enemy.c:484-600) no coloca al soldado, así que `Entity_SpawnPosed` (objects.c:2002-2020)
    le rehace la matriz y le da el primer paso con `pos = rot = 0`.
  - `Dog_Create` (dog.c:107-132) hace `Obj_PlaceAtEntity(obj, ent)` y `Obj_UpdateMatrix(obj)` (dog.c:131-132)
    antes de volver. Así, el perro llega a `Entity_SpawnPosed` ya en su sitio, y la matriz que le rehace
    lleva el giro y la posición de su entidad.
  - Después, `SpawnEntityDef` coloca a los dos (spawn.c:75).
- **El arreglo.** La nueva `al_nacer(clase, pos, rot)` dice con qué posición y giro da cada clase su primer
  paso y con qué giro nace su matriz:
  - el soldado, en el origen, sin giro y con la identidad;
  - el perro, en su entidad, con su giro.

  La usan `Enemigo::new` y `Enemigo::arrancar`. `ClaseActor` solo tiene `Soldado` y `Perro`, así que no hay
  otra clase que pase por `Enemigo`.
- **La prueba que fallaba.** `t4_m04.rs::personaje_al_nacer` compara `al_nacer` con todas las llamadas a
  `Obj_SetAnim` desde `Entity_SpawnPosed` de soldados y perros, en las que el objeto está tal como da su
  primer paso: 47 llamadas de 22 niveles.
  - Mira la posición, el giro y la matriz 3×3 (`rot_yxz` del giro de la matriz del port frente a `obj->m`).
  - Los vectores no dicen de qué entidad es cada llamada, así que vale una entidad del nivel de esa clase que
    dé lo mismo. Para el soldado vale cualquiera; para el perro, solo la suya.
  - Sin el arreglo falla en `1_3 llamada 16 (paso 224)`: el nativo tiene el perro en `pos 47579136,
    81199104, 397017088` (726, 1239, 6058), `rot.y 40960000` (625) y `m [[2353,0,3352],[0,4096,0],
    [-3352,0,2353]]`; el port lo tenía en el origen, sin giro y con la identidad.
- **En las trazas.** El perro de 1_3 sigue igual que antes en `replay oraculo` (como vio T4R). Sí cambian dos
  trazas de regresión que lo ven: escalera_1_3_0 (desde el paso 47) y piloto_1_3 (desde el 753).

### `Obj_FindByType` no da el jugador muerto (813f7e3) — sale de E2

- **Qué hacía mal el port.** `Ctx::por_tipo` devolvía el blanco para el tipo jugador aunque estuviera muerto.
  Lo usan `AnimCmd_GetQuadrant` (orden 55), `AnimCmd_Query` (46) y `AnimCmd_SetOnObj` (31).
- **Qué hace el C.** `Obj_FindByType` (objects.c:1927-1936) salta los objetos con `OBJ_DEAD | OBJ_DELETED`, y
  el jugador muerto lleva `OBJ_DEAD` (obj_collide.c:136 y :203). Sin objeto, `AnimCmd_GetQuadrant`
  (anim_cmd.c:1510-1538) deja 0 en las dos variables.
- **El arreglo.** Para el jugador, `por_tipo` pide que su `Otro` esté vivo, que en el juego es
  `!j.vuelo && j.muerte == 0`. Para los demás tipos ya lo pedía.
- **La prueba que fallaba.** `t4_m04.rs::anim_cmd_get_quadrant` (26 llamadas). Sin el arreglo falla en `1_3
  llamada 12 (paso 1520)`: el jugador lleva muerto desde el paso 1449 (`health = 0` en la traza), el nativo
  deja `vars[2] = 0` y `vars[3] = 0`, y el port dejaba 3 y 108855296.
- **En las trazas.** Cambian los `.estado` de 1_3 y 4_3, a mejor, y las trazas de regresión piloto_1_1 (desde
  el paso 3172), piloto_1_3 (desde el 4356) y piloto_5_1 (desde el 2489).

### `Obj_AngleTo`: la resta en 16.16 antes de pasar a unidades (8a86315)

- **Qué hacía mal el port.** `angulo_a` pasaba las dos posiciones a unidades (`>> 16`) y luego restaba.
- **Qué hace el C** (`anim.c:178-180`). Resta en 16.16 y después desplaza: `(target->pos.x - obj->pos.x) >> 16`.
  Guarda el resultado en un `SVECTOR` (16 bits).
- **Por qué se nota.** Cuando la fracción de las dos posiciones cruza la unidad, el port daba una unidad más o
  menos. `ratan2` lo convierte en ángulos de 1 o 2 unidades de diferencia, a veces más. Con eso el soldado
  decidía distinto si girar o seguir.
- **El arreglo.** La resta va con `wrapping_sub` en 16.16, luego `>> 16`, y se recorta a `i16`.
- **La prueba que fallaba.** `t4_m04.rs::obj_angle_to` compara las 254 llamadas del nativo. Antes del arreglo,
  192 daban igual y 62 no. Ejemplos: `1_3 llamada 2 (paso 376): port 1717, nativo 1718`, y en 3_4, de 1 a 2
  unidades en los pasos 2 a 6.

### El soldado nace con la matriz sin girar (4172efd; solo el soldado desde 8b360af)

- **Qué hacía mal el port.** Al crear el soldado, `rot_matriz` (el giro de su `obj->m`) tomaba ya el giro de
  la entidad.
- **Qué hace el C.** `Entity_SpawnPosed` (`objects.c:2012`) llama a `Obj_UpdateMatrix` cuando el objeto aún
  tiene `rot` a 0. `Obj_PlaceAtEntity` le da el giro después (`spawn.c:74`, en `SpawnEntityDef`). Así, la
  matriz es la identidad hasta el final de su primer paso, cuando la rehace `Obj_UpdateAll`
  (`objects.c:1070`). El vector de `Ai_CanSee` del paso 34 de 1_1 lo muestra: `obj.m` es la identidad, con
  `t = 0`.
- **El arreglo.** El soldado se crea con `rot_matriz: [0; 3]`.
- **La prueba que fallaba.** `t4_m04.rs::soldado_con_la_matriz_de_antes_de_colocarlo` corre `nivel_1_1` frente
  a su `.nativo` y exige que el giro del primer soldado (`obj(1402).rot.y`) no difiera antes del paso 168.
  - Antes del arreglo difería desde el paso 34: nativo 121634816, port −121634816. El soldado giraba al lado
    contrario al arrancar.
  - Esta prueba necesita también el arreglo de `Obj_ApplyAnimMotion`.

### `Obj_ApplyAnimMotion`: el avance gira con la matriz del paso anterior (595c152)

- **Qué hacía mal el port.** `Entorno::fotograma` giraba el avance del fotograma con el giro actual del
  soldado, `c.rot`.
- **Qué hace el C** (`anim.c:44`). `gte_SetRotMatrix(&obj->m)`: la matriz que dejó `Obj_UpdateMatrix` al final
  del paso anterior (`objects.c:1070`). Si el soldado gira en este paso (`Ai_TurnToward` y demás), el avance
  aún va en la dirección de antes.
- **El arreglo.** `rot_yxz(angulos(self.c.rot_matriz))`. El port ya guardaba `rot_matriz` para
  `Ai_TurnToward`.
- **La prueba que fallaba.** `t4_m04.rs::soldado_avanza_con_la_matriz_del_paso_anterior` exige que en
  `nivel_3_2` la posición del soldado no difiera antes del paso 3. Antes del arreglo difería desde el paso 1:
  `obj[00040003].pos.z`, nativo −513015808, port −513671168.

### `Ai_Step` y el primer paso del programa: en el origen (628a349; solo el soldado desde 8b360af)

- **Qué hacía mal el port.** `Enemigo::arrancar` daba el primer paso del programa con el soldado ya colocado
  en su entidad.
- **Qué hace el C.** `Entity_SpawnPosed` (`objects.c:2012-2016`) hace `Obj_SetAnim(firstAnim)` y
  `Obj_UpdateAnim` antes de `Obj_PlaceAtEntity` (`spawn.c:74`). Ese primer paso lo ve todo con `pos = 0` y
  `rot = 0`: los ángulos y las distancias a otros (`Obj_AngleTo`, las consultas) y el avance del fotograma.
- **El arreglo.** Para ese paso, `arrancar` pone `pos` y `rot` a 0. Después repone los de la entidad: `pos`,
  `rot` y `previa`.
- **La prueba que fallaba.** `t4_m04.rs::soldado_da_su_primer_paso_en_el_origen` exige que en `nivel_3_2` el
  giro del soldado no difiera antes del paso 3. Antes difería desde el paso 1: `obj[00040003].rot.y`, nativo
  −122617856, port 121634816.

## E1 de T4R: la prueba

### Los vectores nuevos del nativo

- **Qué saqué.** Una corrida del nativo de `nivel_1_3` con `AnimCmd_Query` y `Ai_CanSee` juntas
  (`oraculo_moh\t4c\q13.sh`, `--vectores-max 6000`).
  - Da 2327 llamadas a `AnimCmd_Query` hasta el paso 1580, como la de T4R, y 421 a `Ai_CanSee`, todas desde
    `AnimCmd_Query`: una por cada consulta de vista, en el mismo orden.
  - La traza es idéntica a la de T4R (`t4r2\q13`).
- **Qué dejé en `vectores_t4\1_3`.** Las llamadas 1 a 60 de cada función, idénticas a las de antes, y las de los
  pasos 1440 en adelante (`t4c\filtrar.py`): 386 de `AnimCmd_Query` y 142 de `Ai_CanSee`. Así la prueba no lee 300
  MB. El jugador muere en el paso 1449.

### Cómo compara `anim_cmd_query`

- **Con lo mismo que las otras órdenes con el mundo** (`orden_con_el_mundo`): el `Ctx` del juego
  (`orden_del_personaje`), el cuerpo y el `Animador` del objeto del nativo, y el jugador de la traza del nativo al
  acabar el paso anterior, con su vida (`health`).
- **El puntero del jugador.**
  - En el nativo, los programas guardan en una variable (la 31) el `Obj *` del jugador. Lo escriben con
    `QRY_OBJ` del tipo 1 (`Obj_FindByType(1, 0)`, en su primer paso).
  - La prueba toma ese puntero de esas llamadas en cada corrida (`punteros_del_jugador`) y lo cambia en las
    variables, antes y después, por la referencia del jugador en el port (`con_referencia`).
  - Así el port recibe el jugador por la variable, como el C.
- **Las consultas de vista** (`QRY_SEES`, `QRY_SEES_NEAR`) toman el blanco que recibió `Ai_CanSee` en el nativo:
  posición, `height` y `flags2`. Por el alcance que recibió se sabe si el jugador iba agachado (`PL_CROUCHED`: tres
  cuartos).
  - Si el port da otra cosa, solo se aparta como la divergencia del ojo de la pose dibujada cuando se cumplen dos
    cosas: el port escribió lo que da su `puede_ver` con ese blanco, y con el ojo del C sacado de los datos del
    nativo (`ojo_del_nativo`, como en `ai_can_see`) se obtiene lo del nativo.
  - La primera condición la añadí (883256e) al ver que, sin el arreglo, 50 llamadas sin sujeto se apartaban así.
- **Lo que va aparte, con su motivo:**

| Motivo | Llamadas |
|---|---|
| `QRY_HEARS` (17): mira los sonidos (`g_Voices`), no el sujeto; no vienen en los vectores | 365 |
| `QRY_SELF` (13): el puntero de su propio `Obj` | 47 |
| sin el jugador en la traza del paso anterior: la traza del nativo no trae el paso 2 (ni el 909 de 5_4), y las llamadas del paso 0 no tienen anterior | 36 |
| `QRY_IN_SIGHTS` (15): mira la mira del jugador (su `m` y su cabeceo), que no viene en la traza | 6 |
| el ojo de la pose dibujada (divergencia declarada) | 5 |
| no es un soldado ni un perro | 2 |

- **Resultado:** 1125 llamadas iguales en las 28 corridas, 265 de ellas con el jugador muerto, y ninguna distinta.

### Sin el arreglo

En el worktree `oraculo_moh\worktrees\t4c_e3`, que es HEAD con `&& o.vivo` otra vez en `objeto`:
- `anim_cmd_query` **falla**: 233 llamadas distintas y 892 iguales.
  - Las 233 son con el jugador muerto. En la vista de la prueba solo está el jugador, y el arreglo solo cambia algo
    con un objeto muerto. Las otras 32 de las 265 dan lo mismo por los dos caminos, por ejemplo «no ve» en los dos.
  - Las 1125 las da el arreglo.
- `anim_cmd_get_quadrant` pasa: sus llamadas con el jugador muerto van por tipo.
- `replay todas` da 8 distintas, y `replay oraculo`, 8 `.estado` que cambian: son las que se regeneraron en 7edf4ed.

### Las trazas que cambian (7edf4ed)

- **Las 8 trazas de regresión** se separan 1 o 2 pasos después de que muera un jugador. La columna 6 de la traza
  es su vida:

| Traza | Se separa en el paso | Muere un jugador en el |
|---|---|---|
| `combate_dos_jugadores_1_1` | 500 | 498 |
| `piloto_1_1` | 3172 | 3171 |
| `piloto_1_3` | 2193 | 2191 |
| `piloto_4_1` | 1032 | 1030 |
| `piloto_5_1` | 909 | 907 |
| `piloto_7_1` | 664 | 663 |
| `piloto_9_1` | 761 | 760 |
| `piloto_dos_jugadores_1_1` | 3402 | 3400 |

- **Los 8 `.estado`** (1_3, 4_3, 5_1, 5_3, 5_4, 7_1, 7_2 y 9_2):
  - En ninguno se mueve la primera diferencia de un soldado, un perro o el jugador. Siguen 1_3 en el 247, 4_3 en
    el 26, 5_1 y 5_4 en el 3, 5_3 en el 15, 7_1 y 7_2 en el 36 y 9_2 en el 29, así que las ventanas de las «igual»
    por traza no cambian.
  - Lo que cambia es tardío: en 4_3, 5_4 y 9_2 algunos campos difieren antes que antes (desde los pasos 681, 1277,
    1692 y 1079). En 4_3 y 9_2 hay en total menos pasos distintos (42747 → 39007 y 32508 → 30257); en 5_4, más
    (44694 → 45812).
  - En 1_3 hay 14 sonidos más iguales (1509).
  - Esos pasos son de cuando una variable apunta a un objeto muerto, el jugador o un soldado. Con semillas
    distintas desde el paso 1, no sigo cada caso: el port ya diverge ahí por el azar.

## E2: las órdenes con el mundo y el soldado de `arma_fija_9_4`

### Cómo se comparan

- **Las órdenes están en el `Ctx` privado del personaje.** 2b6d4b4 añade `orden_del_personaje`, que corre una
  orden con un `Ctx` como el del juego (el cuerpo, la vista, el blanco y la salida). No cambia nada de lo que
  hace el juego.
- **Lo que hace la prueba** (`orden_con_el_mundo` en `t4_m04.rs`) con cada llamada del nativo:
  - monta el `Animador` del objeto del nativo y su cuerpo (`pos`, `rot` y el giro de su `obj->m`);
  - le pone como blanco al jugador en la posición y con la vida que tiene en la traza del nativo al acabar el
    paso anterior (el jugador piensa después de los personajes: `ObjList_InsertAfterCamera`);
  - corre la orden;
  - compara el `Animador` después, la orden siguiente, `g_AnimYield` y los mensajes.
- **Los vectores nuevos del nativo**, en `oraculo_moh\vectores_t4` (ver su `LEEME.md`):
  - `arma_fija_9_4`: `AnimCmd_GetQuadrant`, `AnimCmd_FindScenePoint`, `Ai_FindScenePoint`,
    `AnimCmd_SendMsgSelf` y `Msg_Send`, hasta 400 llamadas por función.
  - `1_3`: `AnimCmd_SendMsgSelf` y `Msg_Send`.
  - Las trazas de esas corridas son idénticas a las de antes.

| Función | Prueba | Llamadas comparadas | Aparte | Resultado |
|---|---|---|---|---|
| `AnimCmd_GetQuadrant` | `anim_cmd_get_quadrant` | 26 (con las de `arma_fija_9_4` paso 90 y 1_3 paso 247) | 4 en que el otro objeto sale de una variable y no es el jugador (desde 172302c, una variable con el jugador se compara) | arreglado (813f7e3, b1bc38b) |
| `AnimCmd_FindScenePoint` | `anim_cmd_find_scene_point` | 872 (con la de `arma_fija_9_4` paso 90) | 108 con `skip ≠ −1`, que miran `hUser`, que no se vuelca | igual |
| `AnimCmd_SendMsgSelf` | `anim_cmd_send_msg_self` | 15 (las de `arma_fija_9_4` y 1_3, las dos del paso 90 incluidas) | 239 de niveles sin vectores de `Msg_Send` | igual |
| `Ai_FindScenePoint` | `ai_find_scene_point` | 872 (antes 730; ahora con `arma_fija_9_4`) | 108, como arriba | igual |

- **El cuadrante y la matriz.** `Obj_QuadrantOf` toma el frente de `obj->m` y `cuadrante` del port lo toma de
  `rot`. En las 30 llamadas a `AnimCmd_GetQuadrant` de los vectores coinciden, así que nada lo distingue.
  `Obj_QuadrantOf` es de M03 (T5) y lo dejo anotado allí; ver «Decisiones y riesgos».
- **El mensaje de `AnimCmd_SendMsgSelf`.** En las 15 llamadas es el 27, con el objeto como emisor, y el port
  manda el mismo `Mensaje::Mandar`. En el nativo, ese `Msg_Send` no cambia la memoria en el paso 90 de
  `arma_fija_9_4`: lo que haga con él el sistema de mensajes es de M05 (T6).

### Por qué se separa el soldado de `arma_fija_9_4` en el paso 91

- **Lo que muestra el nativo.** En el paso 91, `obj[00040003]` avanza (`move` −2, +2, del fotograma de la
  animación 35) y su `rot.y` pasa de 591 a 795 unidades. El giro llega después del avance del fotograma y antes de
  `Ai_Step`, que es donde `Enemy_Update` copia `EVAR_YAW` a `rot.y` (enemy.c:191). En el port, el soldado se queda
  quieto con 591.
- **Dónde se separan los programas: en el paso 90.**
  - El nativo corre `AnimCmd_RandomVar` 4 veces, `AnimCmd_Query` (`vars[0]` pasa de 1994 a 1626),
    `AnimCmd_GetQuadrant`, `AnimCmd_FindScenePoint`, tres `AnimCmd_SetBehaviour`, `AnimCmd_SetSpeed`,
    `AnimCmd_SetSpin` y dos `AnimCmd_SendMsgSelf`, y arranca la animación 35.
  - El port, con el mismo programa (216), salta a la orden 117 y espera.
- **La causa es el azar.**
  - El programa decide con variables aleatorias. `vars[14]`, que pone `AnimCmd_RandomVar`, vale 71 en el
    nativo desde el paso 64 y 75 en el port.
  - `rand.semilla` es distinta desde el paso 1 en todas las grabaciones: divergencia declarada «Dos
    generadores aleatorios».
  - `AnimCmd_RandomVar` es «igual» con la misma semilla (`anim_cmd_random_var`, 1174 llamadas).
  - Las cuatro órdenes del paso 90 que se discutían (`GetQuadrant`, `FindScenePoint` y los dos `SendMsgSelf`)
    dan lo mismo que el nativo con su estado (tabla de arriba).
  - No es de M04, ni de ninguna tanda: es el generador aleatorio.
- **Cómo lo vi.** El estado del port en los pasos 80 a 92, con una prueba temporal que no está en el repo,
  frente a la traza y los vectores del nativo. Los vectores y la traza están en
  `oraculo_moh\t4b\af94`.

### 1_3, paso 247

- **`AnimCmd_GetQuadrant` de 1_3, paso 247,** es la llamada 1 de sus vectores, y está entre las 26 comparadas.
- **La primera diferencia de esa grabación** es el perro `obj(1405)` en el paso 247. Esta entrega no la mueve:
  el `.estado` de 1_3 solo cambia en la línea de los sonidos.

## Comparaciones nuevas sin arreglo

Las pruebas con vectores del nativo comparan funciones del port que antes no se podían llamar. Para ello se
movieron trozos de código a funciones públicas, sin cambiar lo que hacen (142ff46, da3a053):

- **`Ai_FindScenePoint`** es `buscar_punto`. Compara 872 llamadas (730 en la primera entrega; ahora también las
  de `arma_fija_9_4`) con los puntos del nivel y el jugador de la traza del nativo al acabar el paso anterior.
  Usar ese paso es correcto: en los vectores de `Ai_CanSee`, el `updateStamp` del jugador va un paso por detrás
  del soldado. De las 730 de la primera entrega, 35 devolvían un punto y no −1, así que la prueba discrimina. Las 108 llamadas con `skip ≠ −1` miran los puntos ocupados (`hUser`), que no
  vienen en los vectores, y se cuentan aparte.
- **`Ai_CanSee`** es `puede_ver`. Recibe lo que le da el juego: el `Cuerpo`, la foto del fotograma del
  `Animador` y el blanco. Da igual en 1332 de 1342 llamadas. Eran 1250 de 1260 en las entregas anteriores; ahora
  entran también las de 1_3 desde el paso 1440, todas iguales.
  - En las 10 que cambian, la prueba calcula el ojo del C con los datos del nativo: `obj->m`,
    `render.jointPos` y el cuaternión de `pose`. Con ese ojo, el resto del port (`desde_el_ojo`) da lo mismo
    que el nativo.
  - La causa es, pues, el ojo de la pose dibujada: 5 con la pose mezclada y 5 de soldados aún sin dibujar, con
    todas las articulaciones a 0, que ven desde el origen de su matriz (los pies; en el paso justo después de
    nacer, el origen del mundo).
  - Es la divergencia declarada «La simulación coloca con la pose sin mezclar», ampliada a los soldados sin
    dibujar.
- **`Attachment_VertWorldPos`** es `vertice_en_el_mundo`. Compara 387 llamadas, las de `Weapon_GetBarrelPoints`.
  Los vectores no dicen de qué modelo es el acople: vale el arma del nivel cuyo vértice de cañón da la salida.
  Las 101 de `Flash_Draw` colocan el fogonazo al dibujar.
- **`Obj_JointPos`** se compara en 864 llamadas, las de `Obj_UpdateBounds`. Las 456 de
  `Weapon_GetBarrelPoints` (el cohete) usan la pose de la simulación, que es divergencia declarada.

## Excepciones

Todas están contadas en las 28 corridas del nativo: los 22 niveles más `apuntar_1_1`, `apuntar_stick_1_1`,
`lanzar_stick_1_1`, `arma_fija_9_4`, `level2p_12_1` y `apuntar_level2p_12_1`. El conteo está en
`oraculo_moh\t4\cobertura.txt`. Son 57: las 60 de la primera entrega menos las tres de E2, que ahora se
comparan.

- **Inalcanzables (23).**
  - Son 22 órdenes: AddSpeed, Move, Nop9, TurnBack, Nop11, SetAnimChance, Spawn, SetLightColor, SetLightDir,
    SetAmbient, ApplyLights, RandomVarRare, AddSpin, SetRot, XorVar, Nop43, MulVar, Null49, FindNearest,
    StateTo, HasAnim y SendMsg.
  - Más `Obj_XorVar`, a la que solo llama `AnimCmd_XorVar`. `ObjLights_Stub` también es inalcanzable, pero cuenta
    entre las P vacías.
  - La prueba `ordenes_sin_uso` lo demuestra. Ningún programa de los 31 niveles (24 de campaña y 12_1..12_7)
    lleva el código de esas órdenes en el byte alto de ninguna de sus palabras. Tampoco lo lleva ninguna orden
    de disparador de sus modelos.
- **Sin ejecutar (12).** Tienen 0 llamadas en las 28 corridas: AnimCmd_SetMasks, Nop15, ClearFlags, SetAccel,
  LeaveGround, AddRot, SnapToGoal y Alarm, más PadClearPrevious, Ai_GoToPoint, TexAnim_Step y TexAnim_SetFrame.
  - Las pruebas de SetMasks, Nop15 y ClearFlags están escritas y se quedan sin llamadas que comparar.
  - `Ai_GoToPoint` solo la llama `Ai_Step` con `AI_POINT` (corregida la errata `AI_GOTO_POINT` que vio T4R).
  - `TexAnim_Step` y `TexAnim_SetFrame` solo las llaman los guiones (`event.c:362/367`).
- **Solo después de que el soldado difiera (10).** Ai_Chase, Ai_GoToScenePoint y las órdenes GetScenePoint,
  SetScenePoint, SnapToScenePoint, ProbeMove, RequestTo, FaceObj, Delete y AimScenePoint.
  - T4R las recontó y se sostienen: ninguna llamada en un paso anterior o igual al de la primera diferencia de
    su grabación.
  - `AnimCmd_GetQuadrant`, `AnimCmd_FindScenePoint` y `AnimCmd_SendMsgSelf` ya no están aquí: se comparan (E2).
- **Las texturas animadas (3).** `TexAnim_ResetSlot`, `TexAnim_ResetAll` y `TexAnim_Register` caen en la
  divergencia declarada «Se dibuja el nivel entero»: el port carga todos los compartimentos y no tiene plazas.
  Solo se ven al dibujar.
- **P sin comparador (9).**
  - `Gte_SetPlayerMatrix`, `Gte_SetObjMatrix` y `Gte_SetPosRotScale`: el port compone las matrices en la GPU.
    La matriz del modelo sí se compara, en `matrix_from_pos_rot_scale`.
  - `Box_InView` y `Obj_BoundsInView`: recorte de dibujo. `SYS_DRAWN` vale 1 (divergencia declarada «Se dan por
    dibujados»).
  - `Obj_UpdatePose`: lo que calcula se compara en `obj_pose_skeleton`.
  - `TexAnim_ApplyFrame`: sin llamadas.
  - `DrawNoModel_Stub` y `ObjLights_Stub`: vacías en el original.
- **P comparadas (4).**
  - `AnimCmd_PlaySound`: con el comparador de sonidos, en 145 llamadas antes de cualquier diferencia de soldado
    o de sonido.
  - `AnimCmd_SetSemiTrans`, `AnimCmd_SetAlpha` y `RenderObj_SetSemiTrans`: con sus pruebas V, por el estado que
    dejan en el `Animador`.

## Qué probar jugando

1. **1_1, el primer soldado que aparece** (en la grabación, hacia el paso 33, poco más de un segundo de partida).
   - Al aparecer debe girarse hacia ti por el lado corto.
   - Antes del arreglo de la matriz, el port lo giraba al revés en su primer paso (rot.y con el signo
     cambiado).
2. **3_2, los soldados del principio.** Su primer gesto al aparecer (hacia dónde miran y el primer paso que
   dan) debe coincidir con el original. En el C, ese primer paso del programa se decide en el origen, antes de
   colocarlo.
3. **Soldados que andan y giran a la vez** (1_1, 2_4, 7_1, 7_2).
   - Al girar mientras andan, el paso de ese fotograma aún va en la dirección de antes.
   - Debe notarse como una curva un poco más abierta que antes.
   - No deben atravesar esquinas ni quedarse temblando junto a una pared.
4. **Soldados que te buscan con el ángulo** (1_3, 3_4, cualquier soldado que te ve de lado).
   - Deben girarse hacia ti sin quedarse a un grado de distancia ni dar un pequeño vaivén al encararte.
   - Es el arreglo de `Obj_AngleTo`.
5. **Soldados fuera de la vista** (5_1 y 7_1, soldados que aparecen detrás de una pared sin que los mires).
   - En el original, uno que aún no se ha dibujado nunca ve desde los pies. Aquí ve desde la cabeza: es la
     divergencia ampliada.
   - Basta con mirar que no te descubran en sitios absurdos.
6. **Disparos de los soldados** (cualquier nivel con soldados de fusil). Las balas salen de la boca del arma
   que llevan en la mano, no del pecho. `Attachment_VertWorldPos` es igual al nativo en sus 387 llamadas.
7. **Soldados que corren a cubrirse** (4_2, 4_3, 5_3 y 9_2, con puntos de escena). Deben ir al punto de
   cobertura más cercano de cara a ti. `Ai_FindScenePoint` es igual; lo que hacen después aún no se ha
   comparado.
8. **1_3, el perro** (aparece hacia el paso 224, unos 7 s de partida).
   - Al aparecer debe arrancar mirando y andando hacia donde mira su entidad, no hacia el norte del mundo.
   - No debe dar un primer paso torcido.
   - Es E1: el perro nace ya colocado y con la matriz de su entidad.
9. **Morir con soldados cerca** (1_3, 5_1 o 7_1; mejor con varios soldados que te estén viendo). Mira en la
   cámara de la muerte qué hacen después de que caigas, y compáralo con el original:
   - **Siguen sabiendo dónde está tu cuerpo.** Los programas guardan al jugador en una variable, y por ella
     conocen la distancia al cuerpo, si lo ven y tu vida (0). En el port de antes se «olvidaban» de ti de golpe.
     Fíjate en si se acercan al cuerpo, si siguen apuntando o si cambian de animación.
   - **Lo que buscan por tipo no te encuentra muerto** (`AnimCmd_GetQuadrant` y las consultas sin variable): esos
     dan 0, como en el original.
   - En las grabaciones del port, los soldados cambian de conducta 1 o 2 pasos después de tu muerte.
10. **`arma_fija_9_4`, el primer soldado que se ve** (hacia el paso 90, unos 3 s). En el original a
    veces se gira y da un paso, y a veces espera: lo decide el azar, así que en el port puede hacer lo otro. No
    es un fallo.

## Cómo se demostró que fallan antes

### Esta entrega: sin el arreglo, en HEAD

El script `oraculo_moh\t4c\antes.sh` crea el worktree `oraculo_moh\worktrees\t4c_e3` en HEAD (883256e) y le
devuelve a `objeto` el `&& o.vivo`. Allí corre `anim_cmd_query`, `anim_cmd_get_quadrant`, `replay todas` y
`replay oraculo`. Log en `oraculo_moh\t4c\antes\e3.log`:

```
e3 (HEAD 883256e con `&& o.vivo` en objeto):
  anim_cmd_query FAILED: 892 comparadas, 233 distintas; la primera:
    1_3 llamada 2028 (paso 1450): vars[0]: port 0, nativo 255
  anim_cmd_get_quadrant ok (26 comparadas)
  replay todas: 20 grabaciones, 8 distintas (las 8 de 7edf4ed, desde los mismos pasos)
  replay oraculo: 29 grabaciones frente al nativo, 8 cambian respecto a su .estado (las 8 de 7edf4ed)
HEAD (883256e): anim_cmd_query 1125 comparadas, 265 con el jugador muerto; anim_cmd_get_quadrant 26
```

En HEAD pasan las dos (verificación completa, abajo).

### La segunda entrega: quitando cada arreglo en HEAD

El script `oraculo_moh\t4b\antes.sh` crea un worktree en HEAD por arreglo (`oraculo_moh\worktrees\t4b_e1` y
`t4b_e2`) y le quita ese arreglo con `t4b\quitar.py`:
- e1 devuelve el perro de `al_nacer` a como estaba (en el origen, con la identidad);
- e2 quita la condición de vivo de `por_tipo`.

Allí corre `personaje_al_nacer`, `anim_cmd_get_quadrant` y `replay todas`. Los logs están en
`oraculo_moh\t4b\antes\`:

```
e1 (sin el perro de 8b360af): personaje_al_nacer FAILED, 46 comparadas; la distinta:
     1_3 llamada 16 (paso 224): Perro: nativo pos [47579136, 81199104, 397017088] rot [0, 40960000, 0]
     m [[2353, 0, 3352], [0, 4096, 0], [-3352, 0, 2353]]; port pos [0, 0, 0] rot [0, 0, 0] m identidad
     anim_cmd_get_quadrant ok (26)
     replay todas: 2 distintas (escalera_1_3_0 desde el paso 47, piloto_1_3 desde el 753)
e2 (sin el vivo de 813f7e3): anim_cmd_get_quadrant FAILED, 25 comparadas; la distinta:
     1_3 llamada 12 (paso 1520): vars[2], vars[3]: port 3, 108855296; nativo 0, 0
     personaje_al_nacer ok (47)
     replay todas: 3 distintas (piloto_1_1 desde el 3172, piloto_1_3 desde el 4356, piloto_5_1 desde el 2489)
HEAD (84bde77): las dos pasan (47 y 26 comparadas)
```

- **Las trazas que cambian** se explican así, una por arreglo, como dice el commit 84bde77.
- **Lo que no probaban.** `anim_cmd_find_scene_point` y `anim_cmd_send_msg_self` no tienen arreglo. Son
  comparaciones nuevas que dan «igual».
- **Un tropiezo.** La primera corrida de HEAD en `antes.sh` compartía `CARGO_TARGET_DIR` con los worktrees y
  reutilizó lo compilado de e2, así que falló como él. Repetida en el repo con su `target`, pasa. Es el
  `head.log` que queda.

### La primera entrega

El script `oraculo_moh\t4\antes.sh` crea un worktree por arreglo en `oraculo_moh\worktrees\t4_f1..t4_f4`. Cada
uno está en el commit anterior a su arreglo, con el `t4_m04.rs` final copiado. Allí corre `obj_angle_to` y las
tres pruebas `soldado_*`. Salida en `oraculo_moh\t4\antes.log`:

```
f1 (base 142ff46, antes de 8a86315): obj_angle_to FAILED (192 comparadas, el resto distinto);
                                     las tres soldado_* FAILED
f2 (base 8a86315, antes de 4172efd): obj_angle_to ok; las tres soldado_* FAILED
                                     (1_1 rot.y desde el paso 34; 3_2 pos.z desde el 1; 3_2 rot.y desde el 1)
f3 (base 4172efd, antes de 595c152): ..._antes_de_colocarlo ok; ..._matriz_del_paso_anterior FAILED
                                     (3_2 pos.z paso 1); ..._en_el_origen FAILED
f4 (base 595c152, antes de 628a349): las tres primeras ok; soldado_da_su_primer_paso_en_el_origen FAILED
                                     (3_2 rot.y paso 1: nativo −122617856, port 121634816)
```

En HEAD pasan las cuatro. T4R lo repitió quitando cada arreglo por separado en 5822934 (`T4R.md`).

## Commits, en orden

1. 5624fb3 `nativo: Vectores de las funciones de animación (M04)`. El nativo vuelca lo que tocan los
   programas fuera del `Obj` (`render.`, `ai.`, `chan[j].anim.`, triggers, `def.`) y abrevia las listas
   largas de `mem`. `FORMATO.md` lo documenta y `vectores.rs` lo lee.
2. 142ff46 `sim: Lo que miran las pruebas de M04`. Hace públicos `Sig`, `orden`, `Cuerpo::tamano`,
   `centro_de`, `Postura`, `postura` y `mezcla`, sin cambiar lo que hacen.
3. 8a86315 `sim: Obj_AngleTo resta en 16.16 antes de pasar a unidades`.
4. 4172efd `sim: El soldado nace con la matriz sin girar`.
5. 595c152 `sim: El avance del fotograma gira con la matriz del paso anterior`.
6. 628a349 `sim: El primer paso del programa del soldado, en el origen`.
7. 15bdada `oraculo: Pruebas de M04 con vectores del nativo`.
8. c94d501 `replay: Trazas del oráculo con los soldados de M04` (los 14 `.estado` que cambian).
9. da3a053 `sim: Ver, buscar un punto y colocar el cañón, a la vista de las pruebas`. Saca a funciones
   públicas `desde_el_ojo`, `buscar_punto` y `vertice_en_el_mundo`, sin cambiar lo que hacen.
10. 657a2b4 `oraculo: Pruebas de M04 de ver, puntos de la escena y acoples`. Incluye la divergencia ampliada.
11. 5822934 `replay: Trazas de regresión con los soldados de M04`. 18 de las 20 trazas de `grabaciones/` cambian
    por los soldados. En el paso en que se separan, el jugador es igual en las 18.
12. 8b360af `sim: El perro nace colocado y con la matriz de su entidad` (E1).
13. 2b6d4b4 `sim: Las órdenes del personaje, a la vista de las pruebas`. Añade `orden_del_personaje` y `Quien`,
    sin cambiar lo que hace el juego.
14. 813f7e3 `sim: Obj_FindByType no da el jugador muerto`.
15. 20ed6ef `oraculo: Pruebas de M04 del nacimiento y de las órdenes con el mundo`: `personaje_al_nacer`,
    `anim_cmd_get_quadrant`, `anim_cmd_find_scene_point` y `anim_cmd_send_msg_self`. Incluye el texto nuevo de la
    divergencia del ojo sin dibujar.
16. 84bde77 `replay: Trazas con el perro y el jugador muerto de M04`: los `.estado` de 1_3 y 4_3 y 4 trazas de
    regresión.
17. b1bc38b `sim: Un objeto por puntero se da aunque esté muerto` (E1 de T4R).
18. 172302c `oraculo: Prueba de AnimCmd_Query con el jugador vivo o muerto`. Lleva el puntero del jugador del nativo
    a su referencia en `orden_con_el_mundo`, que compara ahora también `AnimCmd_GetQuadrant` con el jugador en una
    variable.
19. 7edf4ed `replay: Trazas con el objeto muerto por puntero`: 8 `.estado` y 8 trazas de regresión.
20. 883256e `oraculo: La vista de AnimCmd_Query solo se aparta por el ojo si el port miró al blanco`.

El mensaje de 8a86315 dice «el ángulo salía 1 o 2 distinto en 192 de 254 llamadas», y fueron 62 distintas y 192
iguales (errata que vio T4R). No reescribo el commit; las cifras buenas están en este informe y en el CSV.

## Verificación

Hecha en 883256e limpio, con `OPENPATTERSON_DISC`, `CARGO_BUILD_JOBS=2` y, para el nativo, `OPENPATTERSON_DECOMP`.
Usé el script `oraculo_moh\t4c\verif.sh` (el de las entregas anteriores). Los logs están en
`oraculo_moh\t4c\verif\`. La corrí terminada entera, después del último commit.

```
cargo fmt --all -- --check                                               OK
cargo clippy --workspace --all-targets -- -D warnings                    OK
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings  OK
cargo test --release --workspace --no-fail-fast                          OK: 38 binarias, 516 pruebas, 0 fallos
pruebas T4 (ORACULO_VECTORES=oraculo_moh\vectores_t4)                  OK: 74 passed
pruebas T3 (vectores_t3)                                                 OK: 9 passed
pruebas T2 (vectores_t2)                                                 OK: 74 passed
pruebas T1 (vectores_t1)                                                 OK: 23 passed
replay todas                                                             20 grabaciones, 0 distintas
replay oraculo                                                           29 grabaciones frente al nativo: 0 iguales, 0 cambian respecto a su .estado
tools/nativo: cargo fmt --check                                          OK
tools/nativo: cargo clippy -- -D warnings                                OK
tools/nativo: cargo test --release (CARGO_TARGET_DIR=oraculo_moh\target) OK: 7+7+7+15+2+1+1+4 pasan
```

- `herramientas\comprobar_funciones.py`: `RESULTADO: OK`.
- **En el CSV** solo cambian las 4 filas T4 que toca esta entrega:
  - `AnimCmd_Query`: pasa a «arreglado» con `anim_cmd_query`;
  - `AnimCmd_GetQuadrant`: la prueba y los commits;
  - `AnimCmd_SetOnObj`: sigue «igual» por traza, con la nota del camino por puntero;
  - `Ai_CanSee`: 1332 llamadas comparadas, antes 1250, con las de 1_3 desde el paso 1440.

  Cambian sus columnas propias (`resultado`, `prueba`, `commit`), y `revisada_por` y `revision_excepcion` quedan
  vacías. Lo comprobé frente a la copia de antes (`oraculo_moh\t4c\funciones.antes_t4c.csv`). Script:
  `t4c\csv_t4c.py`.
- **Pruebas:** T4 tiene una más que en la segunda entrega (73 → 74), y el workspace también (515 → 516).
- **«0 iguales» en el oráculo es lo de siempre.** El azar del port y el del nativo son distintos desde el paso 1.

## Decisiones y riesgos

- **El jugador de `Ai_FindScenePoint` es el del paso anterior de la traza.** Lo justifica el orden de
  `g_pObjectList`: `ObjList_InsertAfterCamera` pone cada objeto nuevo detrás de la cámara, así que el jugador
  piensa después de los soldados. También lo confirma el `updateStamp` del blanco en `Ai_CanSee`.
- **Los acoples sin modelo en los vectores.** La prueba de `Attachment_VertWorldPos` toma el arma por el
  vértice que da la salida. Si dos armas compartieran índice y vértice, la prueba no las distinguiría. Aun
  así, compara exacta la transformación que usa el juego.
- **Las filas T «igual» por traza** citan las llamadas del nativo anteriores a la primera diferencia de un
  soldado, un perro o el jugador en su grabación. El cálculo está en `oraculo_moh\t4\antes_de_diferir.py`,
  con su salida en `.txt` y `.json`. Fuera de esa ventana no se afirma nada.
- **Siguen difiriendo pronto** (primer paso de un soldado, un perro o el jugador, sin floorY):
  - 3_2 en el 1 (el número de soldados; su posición, en el 3);
  - 5_1 y 5_4 en el 3 (el jugador; el soldado de 5_4, en el 26);
  - 4_2 en el 9 (el jugador; el soldado, en el 20); 5_3 en el 15;
  - 2_4 en el 24; 4_3 en el 25; 9_2 en el 28; 7_1 y 7_2 en el 36; 1_2 en el 37; 4_1 en el 42;
  - 7_3 en el 146; 1_1 en el 168; 1_3 en el 247;
  - `arma_fija_9_4` en el 91 (el soldado, por el azar: ver «E2»).

  Lo que sé:
  - En 3_2 el nativo tiene 1 soldado en el paso 1 y el port 3 (aparición).
  - En 4_2 el soldado `000C000A` del port gira 2 pasos antes de que el nativo dé su primer paso de IA (orden
    de la lista o momento de aparición).
  - En 5_1 y 5_4 el primero que difiere es el jugador (`ctl.yaw` en el paso 3).

  Ninguna de esas causas es de M04, pero no he cerrado cada caso. Las funciones de IA que solo corren
  después (Ai_Chase y las de puntos de la escena) quedan sin comparar por traza.
- **El floorY de los soldados nuevos** (nativo 0 hasta su primer suelo) difiere desde antes de T4 y es de
  otro módulo. No lo toqué.
- **La pila de `StopAnim1`.** El C deja `depth` como estaba y el port vacía la pila. Nada la lee con el canal
  parado: `SetAnim1` la reinicia y `Anim_Exec` no corre con el canal parado. La prueba no compara la pila con
  el canal parado. No lo declaro en `divergencias.md` porque no se ve.
- **E1 cuenta aunque `replay oraculo` no lo vea.** El perro de 1_3 coincide igual con y sin el arreglo hasta el
  paso 247. El vector del nativo sí lo muestra, y dos trazas de regresión cambian.
- **La entidad del nacimiento.** Los vectores de `Obj_SetAnim` no dicen de qué entidad es cada llamada, así que
  `personaje_al_nacer` acepta una de su clase en el nivel que dé lo mismo.
  - En el soldado no discrimina entre entidades, porque todos nacen en el origen con la identidad.
  - En el perro sí: 1_3 tiene uno, y su posición y su giro son los del nativo.
- **El jugador muerto en las pruebas.** Para `vivo`, la prueba toma `health > 0` en la traza del nativo del paso
  anterior. El juego usa `!j.vuelo && j.muerte == 0`. Al morir, el C pone `OBJ_DEAD` y `health = 0` a la vez
  (obj_collide.c:127-138).
- **Lo que no compara `orden_con_el_mundo`:**
  - Los otros objetos de la vista: solo pone al jugador.
  - Las 4 llamadas a `AnimCmd_GetQuadrant` cuyo otro objeto sale de una variable y no es el jugador: son otro
    objeto, que no viene en los vectores. Una variable con el jugador sí se compara (172302c).
  - En `AnimCmd_Query`, un sujeto que es otro objeto (por puntero o por tipo), `QRY_HEARS`, `QRY_IN_SIGHTS` y
    `QRY_SELF`.
  - `AnimCmd_FindScenePoint` con `skip ≠ −1`, que va aparte por `hUser`.
  - `AnimCmd_SendMsgSelf` solo tiene vectores de `Msg_Send` en `arma_fija_9_4` y 1_3: las de los otros
    niveles van aparte.
- **`cuadrante` y `obj->m` (para T5, M03).** `Obj_QuadrantOf` (ai_sight.c:12) toma el frente de `obj->m` y
  `cuadrante` (enemigo.rs) el de `rot`. Difieren si el soldado gira en el paso antes de la orden, pero ninguna
  de las 30 llamadas de los vectores lo distingue. No lo cambio: es de otra tanda y no hay dato que falle.
- **`por_tipo` y la instancia del jugador.** El C pide también `instance == id` (`Obj_FindByType`), y el port da
  el jugador para cualquier instancia: con varios jugadores da el que atiende (divergencia de 2P). No lo toqué:
  ninguna llamada de los vectores lo distingue.
- **El jugador muerto, por los dos caminos.** Por tipo (`por_tipo`, `mas_cercano`), las órdenes no lo encuentran;
  por puntero (`objeto`), sí. En los dos casos es como en el C (813f7e3 y b1bc38b). La segunda entrega decía que
  `AnimCmd_Query` y `AnimCmd_SetOnObj` no lo encontraban «como en el C». Eso solo era cierto por tipo, y por la
  variable, que es lo habitual, hacían lo contrario. Era el error E1 de T4R.
- **`AnimCmd_SetOnObj` sobre otro objeto.**
  - El port solo escribe los campos del propio objeto; sobre un `Otro` no hace nada.
  - Las 875 llamadas de los vectores_t4 son todas sobre el propio objeto (sujeto 0 y tipo −1). El camino por
    puntero no sale en ninguna, así que no hay dato que lo compare.
  - Antes de b1bc38b, un puntero a un muerto caía en `Nada` y la orden escribía en el propio objeto. Ahora no.
  - La fila sigue «igual» por traza, y anoto el hueco para quien escriba sobre otros objetos.
- **El momento del `vivo` (N1 de T4R).** La `Vista` es una foto del paso. Si un soldado mata al jugador a media
  lista, los que piensan después en ese paso aún lo ven vivo por tipo, y en el C ven `OBJ_DEAD` enseguida. No lo
  he medido: va con la arquitectura de la `Vista` (T5/T6).
- **La instancia en `s8` (N2 de T4R).** `Obj_FindByType(type, s8 id)` trunca la instancia, y el port no lo hace en
  `consulta` ni en la orden 0x37. Solo importaría con instancias de más de 127, que no hay.
- **El paso 2 de las trazas del nativo.** La traza del nativo no trae el paso 2 (ni el 909 de 5_4). Las pruebas
  que toman el jugador del paso anterior saltan esas llamadas, y lo dicen.

## Lo que necesita la fase siguiente

- **Pruebas V para Ai_Chase, Ai_GoToScenePoint y las órdenes de puntos de la escena.** Los vectores ya están
  en `vectores_t4` (Ai_Chase, GetScenePoint, SetScenePoint…). Por traza no se pueden comparar porque corren
  después de que el soldado difiera. `orden_del_personaje` (2b6d4b4) ya corre una orden con el `Ctx` del juego, y
  `orden_con_el_mundo` lo usa en tres órdenes. Para las demás faltan en la vista los otros objetos y la ocupación
  de los puntos (`hUser`, que no se vuelca: habría que añadirlo al formato del nativo).
- **Las primeras diferencias de soldados que quedan** (lista de arriba). Son de aparición (3_2, 4_2), del
  jugador (5_1, 5_4) o sin determinar. Son del módulo de aparición y del de IA de T5.
- **Las balas de los soldados por `Obj_JointPos`** (el cohete y los soldados sin arma en la mano). Usan la pose
  de la simulación, que es divergencia declarada.
- **Fase de imagen.** Las P sin comparador (`Gte_*`, `Box_InView`, `Obj_BoundsInView`, `Obj_UpdatePose`) y las
  texturas animadas.
- **N1 de T4R, para T5:** `Enemy_OnTouch` toma el lado con `obj->m` y rehace la matriz a medio paso. El port no
  actualiza `rot_matriz` ahí.
- **N2 de T4R:** las cifras «N llamadas antes de diferir» de las T «igual» cuentan también llamadas sobre objetos
  que difieren antes (recogibles, giratorios). Son un máximo, no un número exacto.

## Tabla por función

La prueba va abreviada. Los nombres son de `tools/oraculo/tests/t4_m04.rs`; el texto entero está en la
columna `prueba` o `excepcion` del CSV.

| Función | Método | Resultado | Prueba o motivo | Commit |
|---|---|---|---|---|
| `Obj_ApplyAnimMotion` | T | arreglado | soldado_avanza_con_la_matriz_del_paso_anterior, soldado_con_la_matriz_de_antes_de_colocarlo, personaje_al_nacer; replay oraculo (21278 llamadas antes de diferir) | 4172efd, 595c152, 8b360af, 15bdada, 20ed6ef |
| `Obj_SetAnim` | V | igual | obj_set_anim (1136 llamadas) | 15bdada |
| `ObjDef_RelocAnims` | V | igual | obj_def_reloc_anims (153 llamadas) | 15bdada |
| `Obj_AngleTo` | V | arreglado | obj_angle_to (254 llamadas) | 8a86315, 15bdada |
| `Obj_UpdateAnim` | T | igual | obj_update_anim (966 llamadas); replay oraculo (35129 llamadas antes de diferir) | 15bdada |
| `Obj_CheckAnimTriggers` | T | igual | obj_check_anim_triggers (1320 llamadas); replay oraculo (33972 llamadas antes de diferir) | 15bdada |
| `Ai_AvoidWalls` | T | igual | replay oraculo (725 llamadas antes de diferir) |  |
| `Ai_TurnToward` | T | igual | replay oraculo (927 llamadas antes de diferir) |  |
| `Ai_Chase` | T | excepción | solo después de que el soldado difiera |  |
| `Ai_GoToScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `Ai_GoToPoint` | T | excepción | sin ejecutar (0 llamadas) |  |
| `Ai_FollowPath` | T | igual | replay oraculo (927 llamadas antes de diferir) |  |
| `Ai_Step` | T | arreglado | soldado_da_su_primer_paso_en_el_origen, personaje_al_nacer; replay oraculo (14033 llamadas antes de diferir) | 628a349, 8b360af, 15bdada, 20ed6ef |
| `Ai_FindScenePoint` | V | igual | ai_find_scene_point (872 llamadas) | 657a2b4, 20ed6ef |
| `AnimCmd_Frame` | T | igual | replay oraculo (2224 llamadas antes de diferir) |  |
| `AnimCmd_SetMasks` | V | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_PlaySound` | P | igual | replay oraculo, sonidos (145 llamadas antes de diferir) |  |
| `AnimCmd_SetAccel` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_SetSpeed` | T | igual | replay oraculo (63 llamadas antes de diferir) |  |
| `AnimCmd_AddSpeed` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Move` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Goto` | V | igual | anim_cmd_goto (813 llamadas) | 15bdada |
| `AnimCmd_SetAnim` | V | igual | anim_cmd_set_anim (747 llamadas) | 15bdada |
| `AnimCmd_Nop9` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_TurnBack` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Nop11` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetPartKinds` | T | igual | replay oraculo (355 llamadas antes de diferir) |  |
| `AnimCmd_SetTrigger` | V | igual | anim_cmd_set_trigger (1268 llamadas) | 15bdada |
| `AnimCmd_SetTriggerAlt` | V | igual | anim_cmd_set_trigger_alt (857 llamadas) | 15bdada |
| `Anim_SetTrigger` | V | igual | anim_cmd_set_trigger, anim_cmd_set_trigger_alt | 15bdada |
| `AnimCmd_Nop15` | V | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_SetFlags` | V | igual | anim_cmd_set_flags (66 llamadas) | 15bdada |
| `AnimCmd_ClearFlags` | V | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_LeaveGround` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_SetVar` | V | igual | anim_cmd_set_var (1151 llamadas) | 15bdada |
| `AnimCmd_SetAnimChance` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Spawn` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Wait` | V | igual | anim_cmd_wait (1261 llamadas) | 15bdada |
| `AnimCmd_Delete` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SetLightColor` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetLightDir` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetAmbient` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_ApplyLights` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetSemiTrans` | P | igual | anim_cmd_set_semi_trans (207 llamadas) | 15bdada |
| `AnimCmd_ForceAnim` | V | igual | anim_cmd_force_anim (1125 llamadas) | 15bdada |
| `AnimCmd_RandomVar` | V | igual | anim_cmd_random_var (1174 llamadas) | 15bdada |
| `AnimCmd_SetOnObj` | T | igual | replay oraculo (231 llamadas antes de diferir) |  |
| `PadClearPrevious` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_RandomVarRare` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetSpin` | T | igual | replay oraculo (48 llamadas antes de diferir) |  |
| `AnimCmd_AddSpin` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetRot` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_AddRot` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_GotoB` | V | igual | anim_cmd_goto_b (1260 llamadas) | 15bdada |
| `AnimCmd_If` | V | igual | anim_cmd_if (1121 llamadas) | 15bdada |
| `AnimCmd_XorVar` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_OrVar` | V | igual | anim_cmd_or_var (290 llamadas) | 15bdada |
| `AnimCmd_AndVar` | V | igual | anim_cmd_and_var (78 llamadas) | 15bdada |
| `AnimCmd_Nop43` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_AddVar` | V | igual | anim_cmd_add_var (339 llamadas) | 15bdada |
| `AnimCmd_SubVar` | V | igual | anim_cmd_sub_var (766 llamadas) | 15bdada |
| `AnimCmd_MulVar` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `Ai_CanSee` | V | igual | ai_can_see (1250 llamadas) | 657a2b4 |
| `AnimCmd_Query` | T | igual | replay oraculo (20656 llamadas antes de diferir) |  |
| `Ai_ReleaseScenePoint` | T | igual | replay oraculo (70 llamadas antes de diferir) |  |
| `Ai_ResetSize` | V | igual | ai_reset_size (688 llamadas) | 15bdada |
| `Ai_ClearMoveFlags` | V | igual | ai_clear_move_flags (472 llamadas) | 15bdada |
| `AnimCmd_SetBehaviour` | T | igual | replay oraculo (101 llamadas antes de diferir) |  |
| `AnimCmd_FindNearest` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_FindScenePoint` | T | igual | anim_cmd_find_scene_point (872 llamadas) | 2b6d4b4, 20ed6ef |
| `AnimCmd_GetScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SetScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SnapToScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_GetQuadrant` | T | arreglado | anim_cmd_get_quadrant (26 llamadas) | 813f7e3, 2b6d4b4, 20ed6ef |
| `AnimCmd_Call` | V | igual | anim_cmd_call (1260 llamadas) | 15bdada |
| `AnimCmd_Return` | V | igual | anim_cmd_return (1260 llamadas) | 15bdada |
| `AnimCmd_AimScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SetAnim1` | V | igual | anim_cmd_set_anim1 (475 llamadas) | 15bdada |
| `AnimCmd_StopAnim1` | V | igual | anim_cmd_stop_anim1 (486 llamadas) | 15bdada |
| `AnimCmd_GetAnim1` | V | igual | anim_cmd_get_anim1 (600 llamadas) | 15bdada |
| `AnimCmd_ProbeMove` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_RequestTo` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_StateTo` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_SetAlpha` | P | igual | anim_cmd_set_alpha (160 llamadas) | 15bdada |
| `AnimCmd_SendMsgSelf` | T | igual | anim_cmd_send_msg_self (15 llamadas) | 2b6d4b4, 20ed6ef |
| `AnimCmd_SnapToGoal` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_HasAnim` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_FaceObj` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_ClearTriggers` | V | igual | anim_cmd_clear_triggers (21 llamadas) | 15bdada |
| `AnimCmd_SendMsg` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_Alarm` | T | excepción | sin ejecutar (0 llamadas) |  |
| `AnimCmd_Null49` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `Obj_SetVar` | V | igual | obj_set_var (1320 llamadas) | 15bdada |
| `Obj_XorVar` | V | excepción | inalcanzable (ordenes_sin_uso) |  |
| `Obj_OrVar` | V | igual | obj_or_var (290 llamadas) | 15bdada |
| `Obj_AndVar` | V | igual | obj_and_var (78 llamadas) | 15bdada |
| `Obj_GetVar` | V | igual | obj_get_var (1278 llamadas) | 15bdada |
| `Obj_ClearVars` | V | igual | obj_clear_vars (833 llamadas) | 15bdada |
| `Obj_VarPtr` | V | igual | obj_var_ptr (978 llamadas) | 15bdada |
| `Anim_EvalArg` | V | igual | anim_eval_arg (1308 llamadas) | 15bdada |
| `Anim_Exec` | T | igual | anim_exec (1285 llamadas); replay oraculo (171521 llamadas antes de diferir) | 15bdada |
| `Gte_SetPlayerMatrix` | P | excepción | P sin comparador (dibujo) |  |
| `Gte_SetObjMatrix` | P | excepción | P sin comparador (dibujo) |  |
| `Matrix_FromPosRotScale` | V | igual | matrix_from_pos_rot_scale (1319 llamadas) | 15bdada |
| `Gte_SetPosRotScale` | P | excepción | P sin comparador (dibujo) |  |
| `DrawNoModel_Stub` | P | excepción | vacía en el original |  |
| `ObjLights_Stub` | P | excepción | inalcanzable (ordenes_sin_uso) |  |
| `RenderObj_SetSemiTrans` | P | igual | anim_cmd_set_semi_trans (207 llamadas) | 15bdada |
| `RenderObj_JointToWorld` | V | igual | render_obj_joint_to_world, ai_can_see (549 llamadas) | 15bdada |
| `Obj_JointPos` | V | igual | obj_joint_pos (864 llamadas) | 657a2b4 |
| `Attachment_VertWorldPos` | V | igual | attachment_vert_world_pos (387 llamadas) | 657a2b4 |
| `Box_InView` | P | excepción | P sin comparador (dibujo) |  |
| `Obj_BoundsInView` | P | excepción | P sin comparador (dibujo) |  |
| `RenderObj_SkinVerts` | V | igual | render_obj_skin_verts (1320 llamadas) | 15bdada |
| `Pose_Unpack` | V | igual | pose_unpack (1303 llamadas) | 15bdada |
| `inl_SlerpQuarter` | V | igual | inl_slerp_quarter (1155 llamadas) | 15bdada |
| `inl_SlerpHalf` | V | igual | inl_slerp_half (1177 llamadas) | 15bdada |
| `inl_Slerp3Quarters` | V | igual | inl_slerp_3_quarters (1149 llamadas) | 15bdada |
| `RenderObj_UnpackPose` | V | igual | render_obj_unpack_pose (1320 llamadas) | 15bdada |
| `inl_PoseFrame` | V | igual | inl_pose_frame (1214 llamadas) | 15bdada |
| `Obj_PoseSkeleton` | V | igual | obj_pose_skeleton (1317 llamadas) | 15bdada |
| `Obj_UpdatePose` | P | excepción | P sin comparador (dibujo) |  |
| `TexAnim_ApplyFrame` | P | excepción | sin ejecutar (0 llamadas) |  |
| `TexAnim_ResetSlot` | T | excepción | divergencia «Se dibuja el nivel entero» |  |
| `TexAnim_ResetAll` | T | excepción | divergencia «Se dibuja el nivel entero» |  |
| `TexAnim_Register` | T | excepción | divergencia «Se dibuja el nivel entero» |  |
| `TexAnim_Step` | T | excepción | sin ejecutar (0 llamadas) |  |
| `TexAnim_SetFrame` | T | excepción | sin ejecutar (0 llamadas) |  |
