import csv, io, shutil
P='C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
shutil.copy(P,'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r3/funciones.antes_t1r3.csv')
A='aceptada: '
R={
 'ScaleMatrix': A+'divergencia declarada «Sin escala de objetos» (16029f5): obj->scale entra en obj->m (objects.c:271) y, por la misma escala, en Matrix_FromPosRotScale (obj_collide.c:1241 y 1283, objects.c:1612) y en los acoples sin esqueleto (enemy_attach.c:75 y 166-167); el port no guarda la escala (T1R_3)',
 'RotMatrixY': A+'pendiente de herramienta: solo la llama la cámara (camera.c:420, 593 y 648); la cámara no entra en el volcado (T1R_3)',
 'OuterProduct12': A+'divergencia declarada «El punto de mira de las balas»: arma la vista (camera.c:728-729) que Player_UpdateAim invierte (player.c:2013-2045); el port no invierte la vista (T1R_3)',
 'InitRenderObject': A+'lo que lee la lógica es alpha = 0x80 (Player_OnTouch, player.c:1252): el port lo pone en sim/src/anim.rs:458 y lo lee mundo.rs:431, comparado por el empuje (or); pose = NULL al crear (objects.c:454), así que nada lógico lee la pose de aquí; el resto es reserva (montón y EnemyMeshPool) y malla para dibujar (T1R_3)',
 'Obj_DefaultDraw': A+'divergencias declaradas «La pose de los soldados y perros se calcula en cada paso» (objects.c:156-161) y «Nada se borra fuera de la vista»; lo demás monta la OT (T1R_3)',
 'Obj_DrawModel': A+'divergencias declaradas «Se dan por dibujados» (obj->drawn, SYS_DRAWN en anim_cmd.c:1932) y «Nada se borra fuera de la vista» (objects.c:1838-1846); lo demás monta la OT (T1R_3)',
 'Obj_DrawAll': A+'divergencia declarada «Nada se borra fuera de la vista» (objects.c:1466-1472: MSG_OFFSCREEN y Obj_Delete); lo demás recorre la lista para dibujar (T1R_3)',
}
txt=open(P,encoding='utf-8',newline='').read()
nl='\r\n' if '\r\n' in txt else '\n'
rd=csv.DictReader(io.StringIO(txt,newline=''))
campos=rd.fieldnames; filas=list(rd)
n=0; usadas=set()
for x in filas:
    if x['tanda']!='T1': continue
    x['revisada_por']='T1R'; n+=1
    if x['funcion'] in R and x['resultado'] not in ('igual','arreglado'):
        x['revision_excepcion']=R[x['funcion']]; usadas.add(x['funcion'])
assert n==141 and usadas==set(R), (n, set(R)-usadas)
out=io.StringIO(newline='')
w=csv.DictWriter(out,fieldnames=campos,lineterminator=nl)
w.writeheader(); w.writerows(filas)
open(P,'w',encoding='utf-8',newline='').write(out.getvalue())
print('ok',n)
