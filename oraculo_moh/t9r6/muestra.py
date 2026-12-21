# muestra.py (T9R 6.ª): la muestra del 10 % (semilla 20261219), de las «igual» y de las excepciones de T9.
# Quita antes del sorteo las filas que ya salieron en las muestras de T9R_1 a T9R_4.
import csv, math, random, sys
VISTAS = {'Pickup_FindKind', 'Powerup_InitSwapAmmo',
          'Powerup_OnTouchDrop', 'LoadExtraObjDefs', 'Powerups_ShowList', 'PlayerPitchCenter', 'Player_AddKills',
          'Obj_Hurt', 'Player_HolsterWeapon', 'Powerup_UpdateHidden', 'Powerup_OnTouchForce',
          'Powerup_Update', 'Powerup_Taken', 'Powerup_Expire', 'Powerup_InitReverse', 'Powerup_InitFreeze', 'inl_ToSV',
          'Powerup_InitForce', 'Player_GetCtlMode', 'inl_ResetPlayer',
          'Frame_Flush', 'DrawConfirm', 'PrintControlConfig', 'Pose_SlerpQuarter', 'Player_OnCollide',
          'Player_SetHandlers', 'Player_DrawAimCross', 'Player_DrawHud', 'Player_UpdateBodyMatrix', 'Level_Respawn',
          'inl_AddNode', 'PlayerBody_InitHead', 'DrawSplitLine',
          # T9R_4
          'Player_NewLife', 'Powerups_Resume', 'inl_Rival', 'SoundQueue_Push', 'inl_SetupPlayer', 'PlayerAxisWith',
          'Powerups_Update', 'Powerup_Grant', 'Match_ReadLimits',
          'AnnounceMatchStart', 'Level_Run', 'PlayerBody_PickHurtAnim', 'AnimCmd_Nop73', 'Sound_CalcVolume',
          'Player_ShowScore', 'Ladder_Update', 'Radar_InitFrame', 'MuteVoices', 'ShutdownSystem', 'Frame_Wait',
          'inl_InitCullView',
          # T9R_5
          'inl_ApproxLen2', 'inl_LadderCheck', 'Powerup_OnTouchFreeze', 'Player_Fire', 'Powerup_Announce',
          'Match_WeaponSet', 'Player_CenterCrosshair', 'Powerups_Pause', 'Powerup_InitFireRate',
          'Player_PoseBody', 'Decals_Draw', 'DrawCtx_SetViewSize', 'Pause_StrafeEdge', 'PlayerBody_InitCam',
          'Player_CountHit', 'Player_Create', 'Match_End', 'PlayerBody_Advance', 'Camera_FromTargetAnim',
          'Obj_PoseSkeletonThunk', 'Pause_Update'}
r = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
t = sorted([x for x in r if x['tanda'] == 'T9'], key=lambda x: x['id'])
igual = [x for x in t if x['resultado'] in ('igual', 'arreglado')]
exc = [x for x in t if x['excepcion']]
rnd = random.Random(20261219)
mi = rnd.sample([x for x in igual if x['funcion'] not in VISTAS], math.ceil(len(igual) / 10))
me = rnd.sample([x for x in exc if x['funcion'] not in VISTAS], math.ceil(len(exc) / 10))
print(len(t), 'filas;', len(igual), 'igual;', len(exc), 'con excepción; vistas', len(VISTAS))
for titulo, m in (('IGUAL', mi), ('EXCEPCION', me)):
    print('==', titulo)
    for x in m:
        print(x['funcion'], '|', x['id'], '|', x['equivalente_port'][:120], '|', x['prueba'][:400], '|', x['excepcion'][:400])
