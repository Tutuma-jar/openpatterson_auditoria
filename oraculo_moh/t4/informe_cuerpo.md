## Arreglos

Los cuatro están en `crates/sim/src/enemigo.rs`. Sus pruebas leen el estado del nativo: los vectores de
`Obj_AngleTo` y las trazas `.nativo` de `grabaciones/oraculo`. Cada prueba falla en el commit anterior a su
arreglo y pasa después (ver «Cómo se demostró que fallan antes»).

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

### El soldado nace con la matriz sin girar (4172efd)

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

### `Ai_Step` y el primer paso del programa: en el origen (628a349)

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

## Comparaciones nuevas sin arreglo

Las pruebas con vectores del nativo comparan funciones del port que antes no se podían llamar. Para ello se
movieron trozos de código a funciones públicas, sin cambiar lo que hacen (142ff46, da3a053):

- **`Ai_FindScenePoint`** es `buscar_punto`. Compara 730 llamadas con los puntos del nivel y el jugador de la
  traza del nativo al acabar el paso anterior. Usar ese paso es correcto: en los vectores de `Ai_CanSee`, el
  `updateStamp` del jugador va un paso por detrás del soldado. 35 de esas llamadas devuelven un punto y no −1,
  así que la prueba discrimina. Las 108 llamadas con `skip ≠ −1` miran los puntos ocupados (`hUser`), que no
  vienen en los vectores, y se cuentan aparte.
- **`Ai_CanSee`** es `puede_ver`. Recibe lo que le da el juego: el `Cuerpo`, la foto del fotograma del
  `Animador` y el blanco. Da igual en 1250 de 1260 llamadas.
  - En las 10 que cambian, la prueba calcula el ojo del C con los datos del nativo: `obj->m`,
    `render.jointPos` y el cuaternión de `pose`. Con ese ojo, el resto del port (`desde_el_ojo`) da lo mismo
    que el nativo.
  - La causa es, pues, el ojo de la pose dibujada: 5 con la pose mezclada y 5 de soldados aún sin dibujar, con
    todas las articulaciones a 0, que ven desde los pies.
  - Es la divergencia declarada «La simulación coloca con la pose sin mezclar», ampliada a los soldados sin
    dibujar.
- **`Attachment_VertWorldPos`** es `vertice_en_el_mundo`. Compara 387 llamadas, las de `Weapon_GetBarrelPoints`.
  Los vectores no dicen de qué modelo es el acople: vale el arma del nivel cuyo vértice de cañón da la salida.
  Las 101 de `Flash_Draw` colocan el fogonazo al dibujar.
- **`Obj_JointPos`** se compara en 864 llamadas, las de `Obj_UpdateBounds`. Las 456 de
  `Weapon_GetBarrelPoints` (el cohete) usan la pose de la simulación, que es divergencia declarada.

## Excepciones

Todas están contadas en las 28 corridas del nativo: 22 niveles más `apuntar_1_1`, `apuntar_stick_1_1`,
`lanzar_stick_1_1`, `arma_fija_9_4`, `level2p_12_1` y `apuntar_level2p_12_1`. El conteo está en
`oraculo_moh\t4\cobertura.txt`.

- **Inalcanzables (23).**
  - Son 22 órdenes: AddSpeed, Move, Nop9, TurnBack, Nop11, SetAnimChance, Spawn, SetLightColor, SetLightDir,
    SetAmbient, ApplyLights, RandomVarRare, AddSpin, SetRot, XorVar, Nop43, MulVar, Null49, FindNearest,
    StateTo, HasAnim y SendMsg.
  - Más `Obj_XorVar`, que solo llama `AnimCmd_XorVar`. `ObjLights_Stub` también es inalcanzable, pero cuenta
    entre las P vacías.
  - La prueba `ordenes_sin_uso` lo demuestra. Ningún programa de los 31 niveles (24 de campaña y 12_1..12_7)
    lleva el código de esas órdenes en el byte alto de ninguna de sus palabras. Tampoco lo lleva ninguna orden
    de disparador de sus modelos.
  - Que no esté en ninguna palabra es más fuerte que no estar en una orden: no depende de descodificar bien
    los largos.
- **Sin ejecutar (12).** Son AnimCmd_SetMasks, Nop15, ClearFlags, SetAccel, LeaveGround, AddRot, SnapToGoal y
  Alarm, más PadClearPrevious, Ai_GoToPoint, TexAnim_Step y TexAnim_SetFrame. Tienen 0 llamadas en las 28
  corridas.
  - Las pruebas de SetMasks, Nop15 y ClearFlags están escritas y se quedan sin llamadas que comparar.
  - `Ai_GoToPoint` solo la llama `Ai_Step` con `AI_GOTO_POINT`.
  - `TexAnim_Step` y `TexAnim_SetFrame` solo las llaman los guiones (`event.c:362/367`).
- **Solo después de que el soldado difiera (13).** Son Ai_Chase, Ai_GoToScenePoint y las órdenes
  FindScenePoint, GetScenePoint, SetScenePoint, SnapToScenePoint, GetQuadrant, ProbeMove, RequestTo,
  SendMsgSelf, FaceObj, Delete y AimScenePoint.
  - Todas sus llamadas del nativo llegan cuando el soldado ya es distinto en esa grabación. Ejemplo:
    `Ai_Chase` en 5_4 empieza en el paso 63, y el soldado difiere desde el 3.
  - Cada fila da los pasos.
  - `Ai_FindScenePoint` sí tiene prueba propia.
- **Las texturas animadas (3).** `TexAnim_ResetSlot`, `TexAnim_ResetAll` y `TexAnim_Register` caen en la
  divergencia declarada «Se dibuja el nivel entero»: el port carga todos los compartimentos y no tiene plazas.
  Solo se ven al dibujar.
- **P sin comparador (9).**
  - `Gte_SetPlayerMatrix`, `Gte_SetObjMatrix` y `Gte_SetPosRotScale`: el port compone las matrices en la GPU.
    La matriz del modelo sí se compara en `matrix_from_pos_rot_scale`.
  - `Box_InView` y `Obj_BoundsInView`: recorte de dibujo. `SYS_DRAWN` vale 1, divergencia declarada «Se dan por
    dibujados».
  - `Obj_UpdatePose`: lo que calcula se compara en `obj_pose_skeleton`.
  - `TexAnim_ApplyFrame`: sin llamadas.
  - `DrawNoModel_Stub` y `ObjLights_Stub`: vacías en el original.
- **P comparadas (4).**
  - `AnimCmd_PlaySound`: con el comparador de sonidos, en 145 llamadas antes de cualquier diferencia de soldado
    o de sonido. En 3_4 y 9_4, los 1799 pasos tienen los mismos sonidos.
  - `AnimCmd_SetSemiTrans`, `AnimCmd_SetAlpha` y `RenderObj_SetSemiTrans`: con sus pruebas V, por el estado que
    dejan en el `Animador`.

