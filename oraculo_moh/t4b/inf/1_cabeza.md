# T4 — M04: animación, matrices, poses y texturas animadas (informe, rehecho tras T4R)

Sesión T4 de la auditoría de openpatterson_rust frente al nativo del decomp (`tools/nativo`). Base: 336bf24
(cierre de T3). Son las 128 funciones de `anim.c`, `anim_cmd.c`, `matrix.c`, `pose.c` y `tex_anim.c`: 61 V,
54 T y 13 P. Commits 5624fb3 a 84bde77, todos locales y sin push.

- **La primera entrega** (5624fb3 a 5822934) está en `T4_1.md`. La revisión `T4R.md` la devolvió por dos errores:
  - **E1:** los arreglos del nacimiento del soldado se aplicaban también al perro.
  - **E2:** tres excepciones «solo después de que el soldado difiera» tenían llamadas antes.
- **Esta entrega** (8b360af a 84bde77) corrige los dos. Lo que T4R aceptó (los cuatro arreglos del soldado, el
  cambio del nativo y las «igual») sigue igual.

## Resumen

- **71 funciones con comparación real contra datos del nativo:**
  - 67 dan «igual» y 4 «arreglado»: `Obj_AngleTo`, `Obj_ApplyAnimMotion`, `Ai_Step` y, nuevo,
    `AnimCmd_GetQuadrant`.
  - Las otras 57 llevan excepción con su motivo comprobado y contado.
  - Ninguna «igual» queda sin comparar.
- **E1, el perro nace colocado** (8b360af).
  - `Dog_Create` (dog.c:131-132) hace `Obj_PlaceAtEntity` y `Obj_UpdateMatrix` antes de volver a
    `Entity_SpawnPosed`. Por eso el perro da su primer paso del programa ya en su sitio, y su matriz lleva el
    giro de su entidad.
  - El origen y la matriz identidad (4172efd, 628a349) quedan solo para el soldado. `al_nacer` dice cómo deja
    la creación a cada clase. No hay más clases que pasen por `Enemigo`: `ClaseActor` es soldado o perro.
  - **Prueba nueva:** `personaje_al_nacer` compara 47 llamadas a `Obj_SetAnim` desde `Entity_SpawnPosed`.
    Sin el arreglo falla en el perro de 1_3, paso 224: el nativo lo tiene en su sitio, con `rot.y` 625 y la
    matriz girada, y el port lo tenía en el origen con la identidad.
- **E2, las tres excepciones rechazadas ya se comparan.** Lo hacen con el código del juego: el `Ctx` del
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
- **Efecto en las trazas** (84bde77):
  - Los `.estado` de 1_3 y 4_3 solo mejoran (menos pasos distintos y dos sonidos más iguales en 1_3), y
    ninguna primera diferencia se adelanta.
  - Cambian 4 de las 20 trazas de regresión. Por el perro: escalera_1_3_0 y piloto_1_3. Por el jugador
    muerto: piloto_1_1, piloto_1_3 y piloto_5_1. Lo sé porque quité cada arreglo en su worktree.
- **La divergencia del ojo sin dibujar** dice ahora lo del origen del mundo en el paso justo después de nacer,
  como pidió T4R.
