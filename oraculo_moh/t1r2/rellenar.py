import csv,io
A='aceptada: '
R={
 'Mem_AllocFromSizes': A+'diseño: el port no tiene montón de la PSX (ya aceptada en T1R_1)',
 'CdLoadFileBestFit': A+'diseño: lector ISO 9660 propio (ya aceptada en T1R_1)',
 'CdGetRootDir': A+'diseño: lector ISO 9660 propio (ya aceptada en T1R_1)',
 'CdSearchFile': A+'diseño: lector ISO 9660 propio (ya aceptada en T1R_1)',
 'CdFindInDir': A+'diseño: lector ISO 9660 propio (ya aceptada en T1R_1)',
 'sin_1': A+'interna de rsin/rcos del SLUS, cubierta por ellas (ya aceptada en T1R_1)',
 'Level_ReadOptions': A+'pendiente de herramienta: munición de la misión, opciones del mando y g_LevelParams no entran en el volcado (main_loop.c, Level_ReadOptions)',
 'Level_ReadOptions@2p': A+'pendiente de herramienta: la corre level2p_12_1 en nativo_level2p, pero sus efectos no entran en el volcado',
 'Frame_Wait': A+'DrawSync y Frame_Sync (display.c); la parte de lógica es Frame_Sync, comparada aparte por traza',
 'Frame_Flush': A+'DrawOTag de la OT (display.c): solo dibujo',
 'Frame_Begin': A+'ClearOTagR, búfer y SetGeomScreen (display.c): solo dibujo',
 'inl_PushMatrix': A+'guarda los registros de control del GTE (inlines.h); el port no tiene estado del GTE',
 'inl_PopMatrix': A+'restaura los registros de control del GTE (inlines.h); el port no tiene estado del GTE',
 'inl_TriOnScreen': A+'recorte de triángulos al dibujar (free_later.c:65, tsp.c:279)',
 'inl_TriNear': A+'recorte de triángulos al dibujar (free_later.c:63, tsp.c:277)',
 'Level_ResetGraph': A+'ResetGraph/SetGraphDebug: solo GPU',
 'SetBackColor': A+'SET_BACK del GTE para la luz: solo dibujo',
 'PauseSprites_Link': A+'enlaza los sprites del panel en la OT: solo dibujo',
 'Level_ShowEndScreen': A+'imagen de fin de nivel (LoadTexture/MoveImage) y fundido: solo dibujo, al salir',
 'Attachment_Draw': A+'Attachment_SetGteMatrix y RenderObj_Draw: solo dibujo',
 'Attachments_Draw': A+'llama a Attachment_Draw por pieza: solo dibujo',
 'Attachment_SetGteMatrix': A+'matriz de vista por la del acople (objects.c:1851) para dibujar; la del acople sale de acople::colocar, comparada en gte_cruzado',
 'inl_CopyText': A+'textos del panel de la pausa; lo que decide el panel se compara en pausa::tests::igual_que_la_del_nativo',
 'SaveLayers': A+'guarda los textos del panel de la pausa: solo dibujo; la decisión se compara en pausa',
 'ShowMain': A+'panel de la pausa (Panel_Create, Text_Add, MuteVoices): solo dibujo y SPU; la decisión se compara en pausa',
 'ShowConfirm': A+'panel de la confirmación: solo dibujo; la decisión se compara en pausa',
 'PauseSprites_Reset': A+'vacía los sprites del panel: solo dibujo',
 'MuteVoices': A+'SpuSetVoiceVolume/Pitch; el port no tiene SPU (divergencia «En la pausa»)',
 'Frame_IdleStep': A+'divergencia declarada «Nada depende del tiempo de CPU»; la diferencia (un mensaje por llamada, cola en el turno 1, idle.c) está explicada',
 'Frame_IdleWork': A+'divergencia declarada «Nada depende del tiempo de CPU»: Frame_Sync la llama con tiempo sobrante (idle.c:73), que el arnés no da',
 'Frame_VSyncCallback': A+'divergencia declarada «Nada depende del tiempo de CPU»',
 'inl_ObjFromHandle': A+'divergencia declarada «Borrado inmediato y huecos de la tabla», ampliada con la generación; medido con parches/t1_handles.txt: 0 handles caducados en los 22 registros (oraculo_moh\\t1\\rehaz\\h)',
 'ObjFromHandle': A+'como inl_ObjFromHandle: divergencia declarada y medida (0 casos)',
 'Handle_IsObject': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»; los handles no entran en el volcado',
 'Handle_Set': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_Make': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_Index': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_Clear': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_IsStale': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_Register': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_MarkForDelete': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'Handle_DeleteMarked': A+'divergencia declarada «Borrado inmediato y huecos de la tabla»',
 'ObjList_InsertAfterCamera': A+'el port no tiene lista enlazada (divergencia «Borrado inmediato y huecos de la tabla»)',
 'ObjList_Append': A+'el port no tiene lista enlazada (divergencia «Borrado inmediato y huecos de la tabla»)',
 'ObjList_Remove': A+'el port no tiene lista enlazada (divergencia «Borrado inmediato y huecos de la tabla»)',
 'Obj_InViewDist': A+'divergencia declarada «Nada se borra fuera de la vista»',
 'Obj_TickOffscreen': A+'divergencia declarada «Nada se borra fuera de la vista»',
 'ShutdownSystem': A+'apaga SPU, CD, GPU y mandos al acabar el nivel (Level_Exit, main_loop.c:487); el port no tiene ese hardware',
 'Level_Exit': A+'corre al salir desde la pausa; volver a la shell lo hace app, fuera de la simulación',
 'Decals_Reset': A+'pendiente de herramienta: las marcas de bala no entran en el volcado',
 'UpdateLevelStats': A+'pendiente de escenario: solo al ganar el nivel (LVL_WON), y ningún escenario gana',
 'inl_Cheat': A+'divergencia «Pantallas de la shell que faltan»: solo la llaman main_loop.c:982 (alambre) y :1005 (TAF)',
 'SimpleObjectDeleteHandler': A+'pendiente: el volcado ve los borrados, pero los escenarios difieren antes por otras tandas (vida de las balas)',
 'ObjectDeleteHandler': A+'pendiente: como SimpleObjectDeleteHandler',
 'Obj_Delete': A+'pendiente: como SimpleObjectDeleteHandler',
 'ObjDef_Get': A+'índice a puntero, sin estado; la búsqueda (ObjDef_Find) es la que decide',
 'FreeRenderObject': A+'memoria interna (el port no reserva RenderObj); sin efecto en la lógica',
 'AiBlock_Alloc': A+'calloc del AiBlock (objects.c:1940); el port no lo reserva',
 'Obj_SetPos': A+'pendiente de escenario: la llama la cámara (camera.c:601) y no corre en los escenarios',
 'Obj_OnGoalSet': A+'pendiente de escenario: la llama Obj_SetGoal (event.c:409) y no corre en los escenarios',
 'VectorNormalS': A+'pendiente de escenario (humo, particles.c:538); su núcleo VectorNormal_Core sí se compara en gte_cruzado',
 'InitHeap': A+'divergencia declarada «Sin el montón de la consola» (nueva, f97e881)',
 'HeapAlloc': A+'divergencia declarada «Sin el montón de la consola»',
 'free': A+'divergencia declarada «Sin el montón de la consola»',
 'main': A+'pendiente de la tanda de la shell: shell_1_1 difiere en el fotograma 4 (cursor)',
 'srand': A+'divergencia declarada «Semilla de la grabación»',
 'RotTrans': A+'pendiente de herramienta: la cámara no entra en el volcado',
 'RotTransSV': A+'pendiente de herramienta: la cámara no entra en el volcado (camera.c:425)',
 'RotMatrixZ': A+'solo dibujo: blood.c:81, hit_indicator.c:117 y particles.c:163, sin efecto en la lógica',
 'ApplyMatrixSV': A+'solo dibujo: las chispas (particles.c:928 y 1031); los rand() de alrededor no son suyos',
 'SetRotMatrix': A+'ningún C de LEVEL ni LEVEL2P la llama; en la shell solo dibuja modelos .GFX',
 'RotTransPers': A+'ningún C de LEVEL ni LEVEL2P la llama; en la shell solo dibuja modelos .GFX',
 'MulMatrix': A+'ningún C de LEVEL ni LEVEL2P la llama; en la shell solo dibuja modelos .GFX',
 'SetTransMatrix': A+'ningún C de LEVEL ni LEVEL2P la llama; en la shell solo dibuja modelos .GFX',
 'MulMatrix0': A+'ningún C de LEVEL ni LEVEL2P la llama; en la shell solo dibuja modelos .GFX',
 # rechazadas
 'TransMatrix': 'rechazada: el motivo «no decide nada de la lógica» no se sostiene: Obj_UpdateMatrix pone con ella obj->m.t (objects.c:269), que Attachment_Place lee (enemy_attach.c:116), y t1::obj_update_matrix ya compara m.t. Darla por igual por V con esa prueba, o poner un motivo cierto',
 'ScaleMatrix': 'rechazada: el motivo «no decide nada de la lógica» no se sostiene: Obj_UpdateMatrix escala obj->m (objects.c:271) y Obj_Collide gira con obj->m la velocidad del objeto que choca (obj_collide.c:467). El port no modela obj->scale, y el cohete (ObjDef 0x9EED43D5, projectile.c:1256) trae escala 0x1CCCC en 10 niveles (1_1, 2_1, 2_2, 5_4, 7_1-7_3, 9_1, 9_2, 9_4). Declarar la divergencia, o dejarla pendiente de escenario o comparador',
 'RotMatrixY': 'rechazada: en el decomp solo la llama la cámara (camera.c:420, 593 y 648; la de 648 da el floorY de la persecución), no el radar: el hud.rs citado no tiene llamada en C. Dejarla pendiente de herramienta (cámara), como RotTransSV',
 'OuterProduct12': 'rechazada: el motivo «no decide nada de la lógica» no se sostiene: arma la vista (camera.c:728), y Player_UpdateAim la invierte para la mira (player.c:2013-2045: PL_ON_ENEMY y el blanco). Poner como motivo la divergencia declarada «El punto de mira de las balas» (sin la vista invertida)',
 'InitRenderObject': 'rechazada: no monta la OT. Pone render->def, alpha = 0x80 (que lee Player_OnTouch, player.c:1252) y el esqueleto y la pose (objects.c). Decir qué se compara de eso, por ejemplo vía RenderObj_InitByType por traza, o el motivo cierto',
 'Obj_DefaultDraw': 'rechazada: no es solo dibujo: calcula la pose y los límites (Obj_UpdatePose y Obj_UpdateBounds, objects.c:156-161), que usan los acoples y Obj_Collide (obj->bound), y cuenta fuera de pantalla. Citar las divergencias «La pose de los soldados y perros se calcula en cada paso» y «Nada se borra fuera de la vista»',
 'Obj_DrawModel': 'rechazada: no es solo dibujo: pone obj->drawn, que las animaciones leen (SYS_DRAWN, anim_cmd.c:1932), y cuenta fuera de pantalla (objects.c:1838-1846). Citar las divergencias «Se dan por dibujados» y «Nada se borra fuera de la vista»',
 'Obj_DrawAll': 'rechazada: no es solo dibujo: borra los OBJ_DELETE_OFFSCREEN y avisa a su entidad con MSG_OFFSCREEN (objects.c:1466-1472). Citar la divergencia «Nada se borra fuera de la vista»',
}
MAL_SIN_REVISAR={'ObjDef_Find','TransposeMatrix','Obj_UpdateMatrix','RotMatrixX'}
P='C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
rows=list(csv.DictReader(open(P,encoding='utf-8',newline='')))
fields=list(rows[0].keys())
n=0;faltan=[];rech=0;rev=0
for r in rows:
    if r['tanda']!='T1': continue
    key=r['funcion']
    if r['resultado']=='':
        if key=='Level_ReadOptions' and 'level2p' in r['excepcion']: key='Level_ReadOptions@2p'
        if key not in R: faltan.append(key); continue
        r['revision_excepcion']=R[key]; n+=1
        ok=R[key].startswith('aceptada')
        rech+= not ok
    else:
        r['revision_excepcion']=''
        ok= key not in MAL_SIN_REVISAR
    r['revisada_por']='T1R' if ok else ''
    rev+=ok
print('excepciones',n,'rechazadas',rech,'revisadas',rev,'faltan',faltan)
out=io.StringIO()
w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
open(P,'w',encoding='utf-8',newline='').write(out.getvalue())
