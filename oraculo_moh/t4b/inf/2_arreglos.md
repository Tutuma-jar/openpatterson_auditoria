## Arreglos

Los seis están en `crates/sim/src/enemigo.rs`. Sus pruebas leen el estado del nativo: los vectores de
`tools/oraculo/tests/t4_m04.rs` y las trazas `.nativo` de `grabaciones/oraculo`. Cada una falla sin su arreglo
(ver «Cómo se demostró que fallan antes»). Los dos primeros son de esta entrega.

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


