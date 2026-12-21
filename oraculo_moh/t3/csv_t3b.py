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

# --- T3 rehecha (REHAZ T3, informe T3R) ---
F1b='9d29eda'; FE='3f34f5e'; FS='5488da9'; FST='d6ca1d5'
WT='worktree oraculo_moh/worktrees/t3_rehacer, oraculo_moh/t3/antes2.sh'
EJES='divergencia declarada «Ejes analógicos lineales»: sin calibración ni curva. El mando del nativo es analógico; en las grabaciones los sticks están a 0x80 (la lectura da 0) salvo andar con triángulo, que va por el stick al tope (level2p_12_1, apuntar_level2p_12_1): ahí la curva da 255/256 del máximo y el port el máximo, sin cambio en la mira'
for f in ['CtlAxisSetup','CtlAxisSetScale','CtlAxisRead','CtlAxisValueWith','CtlAxisDefaultCalibration','CtlAxisDefaultCalibrationAll','CtlAxisApplyCalibration']: exc(f,EJES)
exc('PendingEntity_Set',SIN+'2_3 entra en la escalera (Ladder_Create y PendingEntity_Drop en el paso 1354) y no sale de su volumen antes del final, que es cuando se llama (Entity_OnLeave); '+ESC.replace('solo 2_3 la usa','la escalera solo sale en 2_3'))
arr('Player_OnDamage',T3+'player_on_damage (483 llamadas: 28 con la esfera a 400 y 70 con la ametralladora fija, de fija_9_4). Sin 34dc2cd falla en 1_1 llamada 3, paso 1645 (boundRadius 400 frente a 200; worktree oraculo_moh/worktrees/t3_sin_dano). Sin 3f34f5e (Jugador::toca_arma_fija vacía) falla en fija_9_4 llamada 1, paso 172 (lastHitBy -12345 frente a 6002) ('+WT+'). '+RO+': arma_fija_9_4 iguala lastHitBy desde el toque (paso 172) hasta el primer golpe de un soldado ya distinto (216). Sin hacer: la rama del proyectil propio (player.c:1311-1316), que en el port no puede darse (la granada no se traza contra su tirador)',F3+', '+FE)
exc('Player_UpdateMounted','solo corre en arma_fija_9_4 (el nativo se sube en el paso 240), después de la primera diferencia del jugador en esa grabación (paso 216: salud, golpe de un soldado ya distinto desde el paso 91): sin comparación válida. La subida la decide montar (arma_fija.rs), cuyo toque compara player_on_damage')
arr('PlayerApplyOptions',RO+': sin 7e97a3d crossRangeX/Y difieren desde el paso 1 en las trazas de LEVEL (nativo 64/30, port 208/86) y apuntar_1_1 crossX desde el 70 y zoom desde el 61 (worktree oraculo_moh/worktrees/t3_sin_zoom). En 2P (LEVEL2P, 0xF de alto), con la mira vertical de LEVEL2P (9d29eda): '+T3+'mira_level2p',F1+', '+F1b)
arr('PlayerAxisWith',T3+'mira_level2p y '+RO+': apuntar_level2p_12_1 (mira con la cruceta y, en los pasos 630-690, con el stick izquierdo y triángulo: CtlAxisValueWith(pad, 0, 2, 1), que faltaba) y apuntar_1_1, crossX/crossY iguales en todos los pasos. Sin 9d29eda falla mira_level2p ('+WT+')',F1b)
arr('Player_Control',TRAZA+VIEW+'. La mira móvil de la partida a dos (centro 0x47, 60 líneas por max) y el stick de andar con triángulo: '+T3+'mira_level2p, crossX/crossY de LEVEL2P iguales en los 1798 pasos de apuntar_level2p_12_1; sin 9d29eda falla ('+WT+')',F1b)
arr('Player_CenterCrosshair',RO+': apuntar_1_1, crossX/crossY iguales en sus 30 llamadas (desde el paso 301; primera diferencia del jugador en el 400, un golpe); en 2P (0x3C, centro 0x47) '+T3+'mira_level2p con la mira libre de apuntar_level2p_12_1 (pasos 300-329)',F1b)
arr('Player_UpdateAim',RO+': la recta sale de la vista del principio del paso (la de la cámara); sin el arreglo 3_4 y 9_4 difieren en yaw desde los pasos 22 y 25 (worktree oraculo_moh/worktrees/t3_sin_vista), con él iguales los 1800 pasos. En 2P el centro de la vista es la línea 0x3C (9d29eda). El giro del cuerpo y el momento frente a los soldados están declarados',F4+', '+F1b)
igual('Player_Stand',T3+'player_stand (99 llamadas, de Player_Reset y PlayerApplyOptions): altura 240, boundLocal.vy -100 y ojo -240, lo de Jugador::levantarse; con pad -1, la altura 0 de standHeight sin iniciar, que la siguiente llamada del mismo paso ya ve en 240. Con el ojo de agachado en levantarse falla ('+WT+')',FS)
MEL=RO+': g.g_LevelMelee igual en todos los pasos de las 9 grabaciones que golpean sin que difiera antes (1_1, 1_2, 2_3, 2_4, 3_2, 3_4, 7_3, 9_4, apuntar_1_1: de 11 a 64 golpes cada una). En las demás (1_3, 4_1, 4_2, 4_3, 5_3, 5_4, 7_1, 7_2, 9_2) la primera diferencia llega después de que difieran los soldados (pasos 1 a 224, siempre antes)'
igual('Player_CountMelee',MEL+'. En LEVEL2P no suma g_LevelMelee (d6ca1d5): '+T3+'estadisticas_level2p')
igual('Player_CountHitTaken',RO+': g.g_LevelHitsTaken paso a paso en las 27 grabaciones; donde el jugador recibe golpes, la primera diferencia es la del primer golpe de un soldado que ya difiere (1_1 254 tras 33, 1_3 305 tras 224, 5_3 80 tras 11, 9_2 51 tras 25, arma_fija_9_4 220 tras 91…: en las 16 grabaciones, después). En 2P no se llama (d6ca1d5, '+T3+'estadisticas_level2p)')
igual('Player_AddKills',RO+': g.g_LevelKills paso a paso; igual en todos los pasos de 21 de las 27 grabaciones. En 4_1, 4_2, 4_3, 5_3, 7_1 y 9_2 la primera diferencia (pasos 187 a 1500) es una baja de un soldado que ya difería (desde los pasos 11 a 25). Las bajas de cada jugador de 2P (partida.rs sumar_bajas) son de la tanda T9')
exc('Player_CountHit',SIN+'solo la llama Obj_Hurt cuando un proyectil del jugador da por primera vez a un perro, objeto o blanco (obj_collide.c:148-151) o cuando muere lo que golpeó cuerpo a cuerpo (:208-212), y ninguna grabación lo hace; los aciertos a soldados los suma enemy.c:239 en línea. g.g_LevelHits se compara en replay oraculo')
exc('Weapon_GetBarrelPoints','las 1076 llamadas desde Player_UpdateAim: la boca del arma sale de la vista y no del cuerpo girado, divergencia declarada «El cuerpo del jugador no gira hacia la mira». Las 59 desde Projectile_Aim (projectile.c:918/922) son de soldados (obj.type 0x1402, enemigo.rs cana) y pasan a la tanda T5: vectores en oraculo_moh/vectores_t3/*/Weapon_GetBarrelPoints.txt (desde Projectile_Aim; part, rear, tip y out)')
EXTRA={
 'Player_OnDamage':'; arma_fija_9_4: 83 llamadas (70 con la ametralladora fija, desde el paso 172)',
 'Player_UpdateMounted':'; arma_fija_9_4: 40 llamadas, primera en el paso 241',
 'PlayerAxisWith':'; apuntar_level2p_12_1 (LEVEL2P): la mira con la cruceta y con el stick y triángulo',
}
rows=list(csv.DictReader(open(P,encoding='utf-8',newline='')))
campos=list(rows[0].keys())
t3=[r for r in rows if r['tanda']=='T3']
falta=[r['funcion'] for r in t3 if r['funcion'] not in R]
assert not falta, falta
cambiadas=[]
for r in t3:
    res,p,c,e=R[r['funcion']]
    nuevo=dict(ejecucion=ejec(r['funcion'])+EXTRA.get(r['funcion'],''),resultado=res,prueba=p,commit=c,excepcion=e)
    if any(r[k]!=v for k,v in nuevo.items()):
        cambiadas.append(r['funcion'])
        r.update(nuevo)
        r['revisada_por']=''; r['revision_excepcion']=''
with open(P,'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=campos,lineterminator='\n'); w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(R[r['funcion']][0] or 'excepción' for r in t3), len(t3))
print('cambiadas:',len(cambiadas),cambiadas)
