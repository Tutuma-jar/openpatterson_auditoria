| función | método | resultado | prueba | commit |
| --- | --- | --- | --- | --- |
| Camera_SetEyeExtra | T | excepción |  |  |
| Camera_Shake | T | igual | t8_m07::camera_shake |  |
| Camera_StepOffsets | T | igual | t8_m07::camera_step_offsets; t8_m07::camera_update_muerte |  |
| Camera_PoseModel | T | igual | t8_m07::camera_pose_model; t8_m07::camera_update_muerte |  |
| Camera_FromAnim | T | igual | t8_m07::camera_from_anim; t8_m07::camera_update_muerte |  |
| Camera_Update | T | arreglado | t8_m07::camera_update_muerte; t8_m07::camera_update_primer_paso; t8_m07::camera_vista_animada; t8_m07::camera_shake; disco::la_camara_de_la_muerte | 28d0de1; 6661073 |
| Camera_OnDelete | T | excepción (sin ejecutar) |  |  |
| Camera_ResetOffsets | T | igual | t8_m07::camera_reset_offsets; disco::la_camara_de_la_muerte_agachado |  |
| Obj_Touches | T | excepción (sin ejecutar) |  |  |
| Obj_StopOnHit | T | excepción |  |  |
| Camera_Init | T | igual | t8_m07::camera_init; t8_m07::camera_step_offsets |  |
| Camera_Create | T | excepción |  | af9d699; 6661073 |
| inl_YawDiff | T | excepción (sin ejecutar) |  |  |
| Camera_UpdateLookAt | T | igual | t8_m07::camera_vista_animada |  |
| Camera_Follow | T | igual | t8_m07::camera_vista_animada |  |
| Camera_SetTarget | T | excepción |  |  |
| Camera_BuildMatrix | P | arreglado | t8_m07::camera_build_matrix; t8_m07::camara_de_la_muerte | 0d78df7 |
| Camera_UpdateView | P | excepción |  |  |
| DrawCtx_SetViewSize | P | excepción |  |  |
| DrawCtx_SetEnvs | P | excepción |  |  |
| InitDisplay | P | excepción |  |  |
| DrawFrame | P | excepción |  |  |
| inl_StripVisible | P | excepción (sin ejecutar) |  |  |
| Compartment_DrawWire | P | excepción (sin ejecutar) |  |  |
| Flash_Trigger | T | excepción |  |  |
| Flash_Init | P | igual | t8_m07::flash_init |  |
| Flash_Draw | P | excepción |  |  |
| inl_RenderOwner | P | excepción |  |  |
| inl_OwnerRender | P | excepción (sin ejecutar) |  |  |
| RenderObj_CalcDepth | P | excepción |  |  |
| inl_RootModel | P | excepción |  |  |
| inl_LoadTri | P | excepción |  |  |
| inl_Copy3 | P | excepción |  |  |
| inl_AddTri | P | excepción |  |  |
| inl_InitScratch | P | excepción |  |  |
| inl_OwnOtZ | P | excepción (sin ejecutar) |  |  |
| RenderObj_DrawTris | P | excepción |  |  |
| RenderObj_DrawSkinMesh | P | excepción |  |  |
| RenderObj_DrawSkinMeshAlpha | P | excepción (sin ejecutar) |  |  |
| inl_InitScratchPart | P | excepción |  |  |
| RenderObj_DrawPartTris | P | excepción |  |  |
| inl_MaxS16 | P | excepción |  |  |
| inl_OtClamp | P | excepción (sin ejecutar) |  |  |
| inl_OtMax | P | excepción |  |  |
| inl_Or | P | excepción |  |  |
| RenderObj_Draw | P | excepción |  |  |
| RenderObj_DrawSkinned | P | excepción |  |  |
| RenderObj_DrawSkinnedTwoPass | P | excepción |  |  |
| Moon_InitPrims | P | igual | t8_m07::moon_draw |  |
| Moon_Draw | P | arreglado | t8_m07::moon_draw | ff92751; 3efafdd |
| Sky_DrawStars | P | excepción |  |  |
| Stars_Init | V | igual | t8_m07::stars_init |  |
| InitMoon | P | excepción |  |  |
| Sky_InitGradient | P | excepción |  |  |
| Sky_FillGradient | V | igual | t8_m07::sky_fill_gradient |  |
| Sky_FillGradientAlt | P | igual | t8_m07::sky_fill_gradient_alt |  |
| Sky_DrawGradient | P | excepción |  |  |
| Fatal_ShowCode | P | excepción (sin ejecutar) |  |  |
| inl_NodeInView | P | excepción |  |  |
| inl_CullNode | P | excepción (sin ejecutar) |  |  |
| inl_CullNodeMask | P | excepción |  |  |
| inl_InitCullView | P | excepción |  |  |
| Compartment_CullTree | P | excepción |  |  |
| Compartment_Draw | P | excepción |  |  |
| Decal_InitPrim | P | igual | t8_m07::decal_init_prim |  |
| inl_TriDepth | P | excepción |  |  |
| inl_TriVisible | P | excepción |  |  |
| Decals_Draw | P | excepción |  |  |
| ObjDef_InitFromTSP | V | igual | t8_m07::objdef_init_from_tsp |  |
| StartCompartmentStream | T | excepción (sin ejecutar) |  |  |
| FinishCompartmentLoad | T | excepción (sin ejecutar) |  |  |
| Compartment_LoadNow | T | igual | t8_m07::objdef_init_from_tsp |  |
| DeleteTSPFile | T | excepción (sin ejecutar) |  |  |
| VisNode_Contains | P | excepción |  |  |
| VisNode_Find | P | excepción |  |  |
| VisTree_FindAt | P | excepción |  |  |
| Compartment_VisAtCamera | P | excepción |  |  |
| Scene_VisAtCamera | P | excepción |  |  |
| Vec_Normalize | P | excepción |  |  |
| Plane_Init | T | excepción |  |  |
| Plane_Delete | T | excepción (sin ejecutar) |  |  |
| Plane_FromPoints | P | excepción |  |  |
| View_Init | T | excepción |  |  |
| View_Delete | T | excepción (sin ejecutar) |  |  |
| View_BuildFrustum | P | excepción |  |  |
| Plane_CalcD | P | excepción |  |  |
| Tri_Subdivide | P | excepción |  |  |
| Tri_SubdivideMulti | P | excepción |  |  |
| Tri_Emit | P | excepción |  |  |
| Compartment_DrawPolys | P | excepción |  |  |
| CompTri_Project | P | excepción |  |  |
| CompTri_Shade | P | excepción |  |  |
| Comp_BoxOverlap | P | excepción |  |  |
| Compartment_CullTreeAsm | P | excepción |  |  |
| Skin_TransformBones | V | excepción |  |  |
| Quat_ToMatrix | V | excepción |  |  |
| Ot_Splice | P | excepción |  |  |
| Ot_CheckLoop | P | excepción (sin ejecutar) |  |  |
