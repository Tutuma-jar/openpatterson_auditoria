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

