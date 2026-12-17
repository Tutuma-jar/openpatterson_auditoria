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
| `AnimCmd_SetOnObj` | T | igual | replay oraculo (231 llamadas antes de diferir) | b1bc38b |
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
| `Ai_CanSee` | V | igual | ai_can_see (1332 llamadas) | 657a2b4 |
| `AnimCmd_Query` | T | arreglado | anim_cmd_query (1125 llamadas, 265 con el jugador muerto); replay oraculo (20656 llamadas antes de diferir) | b1bc38b, 172302c, 883256e |
| `Ai_ReleaseScenePoint` | T | igual | replay oraculo (70 llamadas antes de diferir) |  |
| `Ai_ResetSize` | V | igual | ai_reset_size (688 llamadas) | 15bdada |
| `Ai_ClearMoveFlags` | V | igual | ai_clear_move_flags (472 llamadas) | 15bdada |
| `AnimCmd_SetBehaviour` | T | igual | replay oraculo (101 llamadas antes de diferir) |  |
| `AnimCmd_FindNearest` | T | excepción | inalcanzable (ordenes_sin_uso) |  |
| `AnimCmd_FindScenePoint` | T | igual | anim_cmd_find_scene_point (872 llamadas) | 2b6d4b4, 20ed6ef |
| `AnimCmd_GetScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SetScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_SnapToScenePoint` | T | excepción | solo después de que el soldado difiera |  |
| `AnimCmd_GetQuadrant` | T | arreglado | anim_cmd_get_quadrant (26 llamadas) | 813f7e3, 2b6d4b4, 20ed6ef, b1bc38b, 172302c, 883256e |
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

