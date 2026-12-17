import csv,io
P='pendiente: falta herramienta (N3)'
R={
 # pendientes por falta de herramienta o escenario (no cuentan como error)
 'Level_ReadOptions@2p': P+': nativo_level2p sin montar',
 'main': P+': nativo_shell (main es el arranque del SLUS, antes de la shell)',
 'srand': P+': nativo_shell (shell/shell_main.c:209)',
 'SetRotMatrix': P+': nativo_shell; el motivo «ningún código la llama» vale solo para LEVEL: la shell la usa (shell/model.c, shell/view.c)',
 'RotTransPers': P+': nativo_shell; la shell la usa (shell/model.c, shell/view.c)',
 'MulMatrix': P+': nativo_shell; la shell la usa (shell/model.c, shell/view.c)',
 'SetTransMatrix': P+': nativo_shell; la shell la usa (shell/model.c, shell/view.c)',
 'MulMatrix0': P+': nativo_shell; la shell la usa (shell/model.c, shell/view.c)',
 'ShutdownSystem': P+': escenario de fin de nivel; el motivo «solo al salir del juego» es inexacto: la llama Level_Exit (main_loop.c:487) al acabar cada nivel',
 # aceptadas
 'Mem_AllocFromSizes': 'aceptada: diseño (el port no tiene montón de la PSX); ojo: g_HeapFree decide el truco de fuego rápido (player.c:1787), a documentar en la tanda del jugador',
 'CdLoadFileBestFit': 'aceptada: diseño (lector ISO 9660 propio; lo leído se valida por los datos cargados)',
 'CdGetRootDir': 'aceptada: diseño (lector ISO 9660 propio)',
 'CdSearchFile': 'aceptada: diseño (lector ISO 9660 propio)',
 'CdFindInDir': 'aceptada: diseño (lector ISO 9660 propio)',
 'sin_1': 'aceptada: interna de rsin/rcos del SLUS (nadie más la llama en src/); cubierta por rsin y rcos (V iguales y gte_cruzado)',
 # rechazadas
 'Frame_IdleWork': 'rechazada: no es inalcanzable: Frame_Sync la llama (idle.c:73) cuando sobra tiempo antes del VSync; es una elección del arnés. Reclasificar como divergencia de tiempo («Nada depende del tiempo de CPU») explicando qué hace el port en su lugar, o pendiente de un arnés con tiempo sobrante',
 'LevelInit_Stub': 'rechazada: sí tiene llamada (Level_InitSystems, main_loop.c:56); es vacía: igual por lectura, como FrameEnd_Stub',
 'Level_Respawn': 'rechazada: corre y no es de diseño; es solo InitNewLife() (main_loop.c:541): darla por igual por lectura con la prueba de InitNewLife o dejarla pendiente de re-comparar cuando otras tandas quiten las diferencias previas',
 'ObjDef_Find': 'rechazada: hay equivalente (Bsd::obj_def, crates/assets/src/bsd/mod.rs:113) y su vuelta decide ramas (explosion.c:498, camera.c:310, anim_cmd.c:88): comparar por V id -> índice/-1 con sus 17-23 llamadas por nivel',
 'Obj_SetPos': 'rechazada: no es inalcanzable: la llama la cámara de persecución (camera.c:601); falta escenario y la cámara no entra en la traza: pendiente de escenario/comparador, no excepción',
 'Obj_ApplyLights': 'rechazada: la llama la orden de animación 27 (anim_cmd.c:614); solo pasa datos a ObjLights_Stub, vacía: igual por lectura (sin efecto), no inalcanzable',
 'Obj_OnGoalSet': 'rechazada: no es inalcanzable: la llama Obj_SetGoal (event.c:409) con entidad; falta escenario (o demostrar con los datos de los niveles que ningún guion la usa)',
 'VectorNormalS': 'rechazada: el nativo sí compila esta rutina (parches/slus_dibujo.txt, punto 3, como asm_VectorNormalS); 0 llamadas en los escenarios: falta escenario (humo, particles.c:538), no «otra versión»',
 'VectorNormal_Core': 'rechazada: sí corre en el nativo, como asm_VectorNormal_Core (el mismo C con el parche): 108 llamadas desde el paso 1 en 1_1, 2_1 y 5_1; comparar con normalizar del port (objetos.rs:553) por los vectores de VectorNormal/asm_VectorNormal',
 'RotMatrixX': 'rechazada: hay herramienta: función pura de libgte, se compara como RotMatrix con --sdk-prueba en gte_cruzado; falta además decir qué hace el port en projectile.c:1201 (equivalente «ninguno»)',
}
rows=list(csv.DictReader(open('funciones.csv',encoding='utf-8',newline='')))
fields=list(rows[0].keys())
n=0;faltan=[]
for r in rows:
    if r['tanda']!='T1' or r['resultado']!='': continue
    e=r['excepcion']
    key=r['funcion']
    if key=='Level_ReadOptions': key='Level_ReadOptions@2p'
    if e.startswith('P: no hay todavía comparador') or e.startswith('V: los vectores del nativo solo traen') or e.startswith('sin escenario') or (key=='Pause_StrafeEdge'):
        r['revision_excepcion']=P; n+=1; continue
    if key in R:
        r['revision_excepcion']=R[key]; n+=1
    else: faltan.append((key,e))
print(n,faltan)
out=io.StringIO()
w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
open('funciones.csv','w',encoding='utf-8',newline='').write(out.getvalue())
