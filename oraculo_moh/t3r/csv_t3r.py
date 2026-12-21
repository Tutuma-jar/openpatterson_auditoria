import csv,shutil,sys
P='C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
rows=list(csv.DictReader(open(P,encoding='utf-8',newline='')))
campos=list(rows[0].keys())
A='aceptada: '
R='rechazada: '
dec={}
for f in ['Level_InitHud','Player_Draw','Player_DrawAimCross','Player_DrawCrosshair','Player_DrawHud','Player_SetHudIcon','Player_UpdateAmmoText','Player_InitHud']:
    dec[f]=A+'P: el comparador P del oráculo solo compara sonidos y el nativo no vuelca las primitivas del HUD; queda para la fase de imagen'
dec['Player_DrawScope']=A+'P y sin llamadas en las 23 coberturas (0 en todas)'
for f in ['NewLife_Stub','LevelFree_Stub','PlayerDead_Stub']:
    dec[f]=A+'vacía en el decomp (builtin.c:17/21, player.c:2667)'
for f in ['Ladder_Update','Ladder_Create','PendingEntity_Drop','Player_ClimbLadder']:
    dec[f]=A+'divergencia declarada «Escaleras de mano sin el sistema de volúmenes»; solo 2_3, desde el paso 1354, tras la primera diferencia del jugador (1125)'
dec['PendingEntity_Set']=A+'0 llamadas en las 23 coberturas; es del sistema de escaleras declarado (builtin.c:186, Entity_OnLeave). Ojo: el texto dice que 2_3 la usa, y no la usa'
dec['SpawnByType']=A+'despacho por tipo (builtin.c:115-150); lo que crea entra en obj[H] del volcado desde el paso 1 y es de T5/T6'
for f in ['CtlSetAction','CtlActionHeld','CtlActionPressed','CtlLoadScheme','PadButtonsPressed','PadMaskTest','PadHistoryPressed','PadHistoryPush','PadRead','PadUpdate','CtlSetAimMode','CtlGetAimMode']:
    dec[f]=A+'divergencia declarada «Comandos de acción, no de botón» (divergencias.md:165): el port no tiene mando ni esquemas en la simulación'
for f in ['CtlAxisSetup','CtlAxisSetScale','CtlAxisRead','CtlAxisValueWith','CtlAxisDefaultCalibration','CtlAxisDefaultCalibrationAll','CtlAxisApplyCalibration']:
    dec[f]=A+'divergencia declarada «Ejes analógicos lineales» (sin curva ni calibración). Precisión: el mando del nativo es analógico con los sticks siempre a 0x80 (las .entrada), así que la lectura da siempre 0; no es «mando digital»'
dec['PadSetVibration']=A+'divergencia declarada «La vibración del mando»; no entra en el volcado'
dec['PadInit']=A+'plataforma (gilrs en la app)'
dec['PadStop']=A+'0 llamadas en las 23 coberturas; plataforma'
for f in ['Player_Crouch','Player_NextSlot','Player_UpdateMounted','Player_OnDelete','Player_ThrowGrenade','PlayerPitchCenter','Player_HolsterWeapon']:
    dec[f]=A+'0 llamadas en las 23 coberturas de oraculo_moh/t3/w_* (contado por T3R)'
for f in ['Player_UpdateDead','Player_Die']:
    dec[f]=A+'las 12 muertes (9 niveles: 1_3 1450, 4_1 1547, 4_3 679, 5_1 942, 5_3 1009, 5_4 736, 7_1 748, 7_2 1337, 9_2 316) son posteriores a la primera diferencia del jugador de su nivel (305, 125, 267, 3, 80, 3, 135, 114, 51)'
dec['PrintControlConfig']=A+'solo printf de depuración (player.c:913)'
dec['Player_SetHandlers']=A+'solo pone punteros de manejadores (player.c:1143); el port llama directamente'
dec['Player_AimCamera']=A+'solo el lookGoal.y de la cámara y la subdivisión del TSP (player.c:1062): dibujo; «Cámara sin retraso» declarada'
dec['inl_LenXZ']=A+'solo la usa el giro del cuerpo de Player_UpdateAim (player.c:2190-2191), divergencia declarada «El cuerpo del jugador no gira hacia la mira»'
dec['Weapons_SetAmmoText']=A+'solo pone los punteros de los textos de munición (projectile.c:1542)'
dec['Player_CountHit']=A+'por 0 llamadas en las 23 coberturas (la llaman obj_collide.c:150/209). El motivo escrito es falso: g_LevelHits sí se vuelca y se compara'
for f,g in [('Player_AddKills','g_LevelKills'),('Player_CountHitTaken','g_LevelHitsTaken'),('Player_CountMelee','g_LevelMelee')]:
    dec[f]=R+f'el motivo es falso: {g} sí está en el volcado (tools/oraculo/src/volcado.rs:67-72, 132-137) y replay oraculo lo compara paso a paso (sale en los .estado). Hay que compararla por traza o dar otro motivo comprobado'
dec['Player_CountMelee']+=' (g_LevelMelee cuadra en 3_4 con 64 llamadas, 9_4 con 52, 2_3 con 33: sería «igual»)'
dec['Weapon_GetBarrelPoints']=R+'el motivo solo vale para las 1076 llamadas desde Player_UpdateAim; las 59 desde Projectile_Aim (projectile.c:918/922) son de soldados (obj.type 0x1402) y no tienen que ver con el cuerpo del jugador; «las comparan los volcados de proyectiles» no vale, los soldados difieren desde el paso 1. Hace falta prueba V con esos vectores o pasarla explícitamente a T5'
n=0
for r in rows:
    if r['tanda']!='T3': continue
    r['revisada_por']='T3R'
    if not r['resultado']:
        r['revision_excepcion']=dec[r['funcion']]; n+=1
    else:
        r['revision_excepcion']=''
w=csv.DictWriter(open(P,'w',encoding='utf-8',newline=''),fieldnames=campos,lineterminator='\n')
w.writeheader(); w.writerows(rows)
print('excepciones',n)
