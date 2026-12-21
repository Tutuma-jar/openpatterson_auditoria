# muestra.py: la muestra del 10 % de la 4.ª T9R (semilla 20261220), de las «igual» y de las excepciones de T9.
# Quita antes del sorteo las filas que ya salieron en las muestras de T9R_1, T9R_2 y T9R_3.
import csv, math, random, sys
VISTAS = {'Pickup_FindKind', 'Powerup_InitSwapAmmo',
          'Powerup_OnTouchDrop', 'LoadExtraObjDefs', 'Powerups_ShowList', 'PlayerPitchCenter', 'Player_AddKills',
          'Obj_Hurt', 'Player_HolsterWeapon', 'Powerup_UpdateHidden', 'Powerup_OnTouchForce',
          'Powerup_Update', 'Powerup_Taken', 'Powerup_Expire', 'Powerup_InitReverse', 'Powerup_InitFreeze', 'inl_ToSV',
          'Powerup_InitForce', 'Player_GetCtlMode', 'inl_ResetPlayer',
          'Frame_Flush', 'DrawConfirm', 'PrintControlConfig', 'Pose_SlerpQuarter', 'Player_OnCollide',
          'Player_SetHandlers', 'Player_DrawAimCross', 'Player_DrawHud', 'Player_UpdateBodyMatrix', 'Level_Respawn',
          'inl_AddNode', 'PlayerBody_InitHead', 'DrawSplitLine'}
r = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
t = sorted([x for x in r if x['tanda'] == 'T9'], key=lambda x: x['id'])
igual = [x for x in t if x['resultado'] == 'igual']
exc = [x for x in t if x['excepcion']]
rnd = random.Random(20261220)
mi = rnd.sample([x for x in igual if x['funcion'] not in VISTAS], math.ceil(len(igual) / 10))
me = rnd.sample([x for x in exc if x['funcion'] not in VISTAS], math.ceil(len(exc) / 10))
print(len(t), 'filas;', len(igual), 'igual;', len(exc), 'con excepción')
for titulo, m in (('IGUAL', mi), ('EXCEPCION', me)):
    print('==', titulo)
    for x in m:
        print(x['funcion'], '|', x['id'], '|', x['equivalente_port'][:80], '|', x['prueba'][:300], '|', x['excepcion'][:300])
