import csv, json, sys
P='C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
cob=json.load(open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3/cobertura_t3.json'))
def ejec(fn):
    c=cob[fn]; ap=c['ap']
    if c['tot']>0:
        b=c['best']; s=f"nivel_{b[0]}: {b[1][0]} llamadas, primera en el paso {b[1][1]} ({c['tot']} en {c['nl']} niveles)"
        if ap[0]>0: s+=f"; apuntar_1_1: {ap[0]}"
        return s
    if ap[0]>0: return f"apuntar_1_1: {ap[0]} llamadas, primera en el paso {ap[1]} (ninguna en los 22 niveles)"
    return "ninguna llamada en los 22 niveles ni en apuntar_1_1"
RO='replay oraculo (grabaciones/oraculo, 22 niveles + apuntar_1_1 + level2p_12_1)'
TRAZA=RO+': jugador.ctl.{yaw,pitch,crossX,crossY,crossRangeX,crossRangeY,zoom,slot,ammo,clip,knockFrames,lastHitBy} y jugador.obj.* paso a paso'
T3='tools/oraculo/tests/t3_m01.rs::'
F1='7e97a3d'; F3='34dc2cd'; F4='fd67ffa'; OR='854d4e0'
VIEW='; las primeras diferencias del jugador que quedan vienen de soldados ya distintos (golpes, PL_ON_ENEMY) o del salto de la línea de entrada del paso 2 del nativo (5_1, 5_4)'
SIN='sin ejecutar: ninguna llamada en las 23 grabaciones del oráculo; '
NOPRIM='P: el nativo no vuelca primitivas ni el oráculo las compara en T3 (las del HUD las dibuja la app, crates/app/src/hud.rs); queda para la fase de imagen'
ACC='divergencia declarada «Comandos de acción, no de botón» (docs/divergencias.md): el port recibe acciones por paso, sin mando, esquemas ni historial'
EJES='divergencia declarada «Ejes analógicos lineales»: sin calibración ni curva; las grabaciones son de mando digital'
ESC='divergencia declarada «Escaleras de mano sin el sistema de volúmenes»; solo 2_3 la usa (desde el paso 1354), después de su primera diferencia del jugador (paso 1125, golpe de un soldado ya distinto)'
STATS='estadísticas de la partida que no entran en el volcado del oráculo (ni en PlayerCtl comparado); sin prueba propia'
R={}
def igual(fn,p,c=''): R[fn]=('igual',p,c,'')
def arr(fn,p,c): R[fn]=('arreglado',p,c,'')
def exc(fn,e,p=''): R[fn]=('',p,'',e)
for f in ['NewLife_Stub','LevelFree_Stub','PlayerDead_Stub']: exc(f,'función vacía en el original: no hay nada que comparar')
igual('SpawnBuiltin',TRAZA+': el jugador creado da el mismo volcado desde el paso 1')
for f in ['Ladder_Update','Ladder_Create','PendingEntity_Drop','PendingEntity_Set','Player_ClimbLadder']: exc(f,ESC)
exc('SpawnByType','despacho de creación por tipo (guion.rs crear_entidad, mundo.rs); lo que crea (soldados, objetos) lo comparan los volcados de las tandas de esos módulos en replay oraculo; sin prueba propia de T3')
for f in ['CtlSetAction','CtlActionHeld','CtlActionPressed','CtlLoadScheme','PadButtonsPressed','PadMaskTest','PadHistoryPressed','PadHistoryPush','PadRead','PadInit','PadStop','PadUpdate','CtlSetAimMode','CtlGetAimMode']: exc(f,ACC)
R['CtlGetAimMode']=('',"",'',ACC+'; el port usa siempre el modo de apuntar 1, el de serie')
R['CtlSetAimMode']=R['CtlGetAimMode']
exc('PadInit','código de plataforma: el port abre el mando con gilrs (crates/platform/src/mando.rs); '+ACC)
exc('PadStop','código de plataforma sin equivalente (ninguna llamada en las grabaciones)')
for f in ['CtlDigitalSetup','CtlDigitalSetValue','CtlDigitalSetAccel','CtlDigitalUpdate']:
    igual(f,TRAZA+' (las rampas del esquema 1: yaw, pitch y el avance)'+VIEW)
igual('CtlDigitalGetMax',RO+': apuntar_1_1, jugador.ctl.crossX/crossY paso a paso con la mira móvil (sale del máximo de los ejes)')
for f in ['CtlAxisSetup','CtlAxisSetScale','CtlAxisRead','CtlAxisValueWith','CtlAxisDefaultCalibration','CtlAxisDefaultCalibrationAll','CtlAxisApplyCalibration']: exc(f,EJES)
igual('CtlAxisValue',TRAZA+' (la rama digital, la de las grabaciones; la analógica es la divergencia «Ejes analógicos lineales»)'+VIEW)
exc('PadSetVibration','divergencia declarada «La vibración del mando»: se pide en la simulación y la aplica la app; no entra en el volcado')
igual('inl_DistVec',T3+'inl_dist_vec (1071 llamadas)')
igual('inl_DistXZ',T3+'inl_dist_xz (1051 llamadas)')
igual('inl_ToSV',T3+'inl_to_sv (24 llamadas)','b1be862')
igual('Player_Stand',TRAZA+' (altura y ojo de pie desde el paso 1)')
exc('Player_Crouch',SIN+'ninguna grabación se agacha')
for f in ['Player_UpdateDead','Player_Die']: exc(f,'solo se llaman después de la primera diferencia del jugador en su nivel (5_3 desde el paso 1009, con la salud distinta desde el 80): sin comparación válida; la muerte la siguen las grabaciones de replay todas')
arr('PlayerApplyOptions',RO+': sin el arreglo crossRangeX/Y difieren desde el paso 1 en las 23 trazas (nativo 64/30, port 208/86) y apuntar_1_1 crossX desde el 70 y zoom desde el 61 (worktree oraculo_moh/worktrees/t3_sin_zoom)',F1)
exc('Player_NextSlot',SIN+'ninguna grabación cambia de arma con el botón')
exc('Player_UpdateMounted',SIN+'ninguna grabación usa un arma fija')
igual('Player_Update',TRAZA+VIEW)
igual('Player_UseWeapon',TRAZA+' (zoom, munición y cargador)'+VIEW)
igual('Player_OnCollide',TRAZA+' (3_3: 1795 llamadas y el jugador igual los 1800 pasos)')
exc('Player_DrawScope',SIN+NOPRIM)
exc('PrintControlConfig','código de depuración (printf) sin equivalente')
exc('Player_Draw',NOPRIM)
exc('Player_OnDelete',SIN+'el port no borra el jugador como objeto')
igual('Player_GetCtlMode',RO+': el modo decide la mira (fija en los niveles, móvil apuntando en apuntar_1_1) y crossX/crossY/zoom son iguales paso a paso; jugador.ctl.ctlMode no se vuelca')
exc('Player_AimCamera','P: la cámara la monta la app en flotante; divergencia declarada «Cámara sin retraso»; el punto de mira de la simulación (la vista) se compara en jugador.ctl.yaw/pitch')
for f in ['inl_ResetPlayer','Player_Reset','Player_Create']: igual(f,TRAZA+': el estado del jugador al empezar es el del nativo desde el paso 1')
arr('Player_Init',T3+'player_on_damage y '+RO+': lastHitBy empieza en -1 (player.c:1127); antes 0 y la traza difería en el paso 1',F3)
arr('inl_SetupPlayer',RO+': crossRangeX/Y de serie (sin ZOOM AIM); antes 208/86 desde el paso 1',F1)
exc('Player_SetHandlers','el port no usa manejadores: Mundo::paso llama a Jugador::paso; nada que comparar')
igual('Player_OnTouch',TRAZA+' (3_3: 1405 llamadas, el jugador igual los 1800 pasos)')
arr('Player_OnDamage',T3+'player_on_damage (400 llamadas, 28 con la esfera a 400): sin el arreglo falla en 1_1 llamada 3, paso 1645 (boundRadius 400 frente a 200) (worktree oraculo_moh/worktrees/t3_sin_dano)',F3)
for f in ['Player_DrawAimCross','Player_DrawCrosshair','Player_DrawHud','Player_SetHudIcon','Player_UpdateAmmoText','Player_InitHud','Level_InitHud']: exc(f,NOPRIM)
exc('Player_ThrowGrenade',SIN+'ninguna grabación lanza granadas')
igual('Player_Fire',TRAZA+' (munición y cargador)'+VIEW)
igual('Player_SelectWeapon',TRAZA+' (slot, munición y cargador desde el paso 1)')
exc('inl_LenXZ','solo la usa el giro del cuerpo hacia la mira, que el port no tiene: divergencia declarada «El cuerpo del jugador no gira hacia la mira»')
arr('Player_UpdateAim',RO+': la recta sale de la vista del principio del paso (la de la cámara); sin el arreglo 3_4 y 9_4 difieren en yaw desde los pasos 22 y 25 (worktree oraculo_moh/worktrees/t3_sin_vista), con él iguales los 1800 pasos. El giro del cuerpo y el momento frente a los soldados están declarados',F4)
igual('Player_CenterCrosshair',RO+': apuntar_1_1, crossX/crossY iguales en sus 30 llamadas (desde el paso 301; primera diferencia del jugador en el 400, un golpe)')
for f in ['PlayerAxis','PlayerAxisWithFlag','PlayerPitch']: igual(f,TRAZA+VIEW)
igual('PlayerAxisWith',RO+': apuntar_1_1, crossX/crossY paso a paso (la rama digital; el respaldo del stick de andar es la divergencia de ejes)')
igual('PlayerScaleAim',RO+': apuntar_1_1, crossX/crossY paso a paso con PL_SLOW_AIM')
igual('PlayerScale',T3+'player_scale (1320 llamadas)')
exc('PlayerPitchCenter',SIN+'ninguna grabación usa la mira fija con el cabeceo al centro')
igual('Player_Control',TRAZA+VIEW)
for f in ['Player_AddKills','Player_CountHitTaken','Player_CountHit','Player_CountMelee']: exc(f,STATS)
exc('Player_HolsterWeapon',SIN+'ninguna grabación guarda el arma')
igual('Player_AddAmmo',TRAZA+' (ammo/clip al recoger: 4_1 desde el paso 1)'+VIEW)
exc('Weapon_GetBarrelPoints','la boca del arma sale de la vista y no del cuerpo girado: divergencia declarada «El cuerpo del jugador no gira hacia la mira»; las balas las comparan los volcados de proyectiles')
igual('Player_Reload',TRAZA+' (clip y ammo; 4_1 desde el paso 2)'+VIEW)
exc('Weapons_SetAmmoText','texto del HUD que el port lee de la tabla de armas al cargar (crates/assets/src/armas.rs); no entra en el volcado')
rows=list(csv.DictReader(open(P,encoding='utf-8',newline='')))
campos=list(rows[0].keys())
t3=[r for r in rows if r['tanda']=='T3']
falta=[r['funcion'] for r in t3 if r['funcion'] not in R]
assert not falta, falta
for r in t3:
    res,p,c,e=R[r['funcion']]
    r['ejecucion']=ejec(r['funcion']); r['resultado']=res; r['prueba']=p; r['commit']=c; r['excepcion']=e
with open(P,'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=campos,lineterminator='\r\n' if open(P+'.nl','w') and False else '\n'); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(R[r['funcion']][0] or 'excepción' for r in t3), len(t3))
