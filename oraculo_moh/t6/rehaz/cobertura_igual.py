# Cada «igual»/«arreglado» de T6 con las mutaciones del juego que hacen fallar su prueba (T6 y T6R).
import csv, re
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
cub={}
def pon(fs, m):
    for f in fs: cub.setdefault(f.strip(),[]).append(m)
for l in open(B+'t6/mut/tabla_mut.md',encoding='utf-8'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>5 and c[4].startswith('falla'):
        pon(c[3].split(','), re.sub(r'`|\.log','',c[5]))
pon(['Trigger_SendEnterPlayer','Trigger_SendLeavePlayer'], 'volumen_al_reves')
T6R={'cola_al_reves':['QueueMessage','MsgSys_ProcessNextMessage'],'cola_sin_emisor':['QueueMessage'],'cola_sin_otro':['QueueMessage'],
 'cola_uno_por_paso':['MsgSys_ProcessNextMessage'],'cola_desde_atras':['MsgSys_ProcessNextMessage'],'no_logico':['Script_Run','inl_ScriptPeek'],
 'spawn_otra':['Func_Spawn','Entity_Spawn'],'spawn_once_nunca_crea':['Entity_SpawnOnce','Func_Spawn'],'registros_tope_40':['CreateHandlerRegData','AllocateHandlerRegistration'],
 'mandar_filtro5_consigo':['SendMessage','Msg_Send'],'jugador_sin_entidad':['SpawnEntity','CreateCameraAndPlayer'],'inicio_otro_numero':['FindPlayerStart','SpawnEntity'],
 'jugador_init_una_vez':['Msg_Initialize','Scene_InitEntityScripts'],'dos_init_una_vez':['Msg_Initialize'],'sale_jugador_nada':['Trigger_SendLeavePlayer'],
 'base_sale_es_entra':['Trigger_OnLeave'],'caja_radio_mas':['Trigger_InBox'],'arma_sin_raiz0':['FixedGun_Update'],'arma_sin_stick_izq':['FixedGun_Update'],
 'arma_sin_cruceta':['FixedGun_Update'],'colores_vuelta_tarde':['Scene_UpdateAnimColors'],'caminos_yz':['LoadPaths'],'clase2_sin_primero':['Entity_RelocClass2'],
 'objdef_colored_34':['ObjDef_Relocate']}
for m,fs in T6R.items(): pon(fs,'T6R:'+m)
CARGA={'SceneDef_RelocAnims':'first_key + 1','SceneDef_RelocAnimKeys':'cuaterniones corridos','SceneDef_RelocBones':'child de +0x10',
 'SceneDef_RelocSkinMeshes':'polígonos corridos','SceneDef_RelocSkinVertSets':'conjunto 1 corrido','SceneDef_RelocSkinVertGroups':'un vértice menos',
 'ObjDef_Relocate':'bones + 1 y otras tres','LoadPropertySets':'pad de +0','Entity_RelocBase':'tags de +0x4C','Entity_RelocClass2':'health de +0x5D',
 'Entity_RelocClass3':'obj_defs al revés','Entity_RelocClass6':'x6c de +0x68','Scene_InitEntities':'def_offset + 4','LoadPaths':'key de +2',
 'FindPlayerStart':'ángulos y, z cambiados','Obj_SetBoundsFromBox':'limites_caja + 0x1F'}
for f,m in CARGA.items(): pon([f],'carga: '+m)
pon(['LoadScene'],'carga_sin_herencia')
filas=[r for r in csv.DictReader(open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv',encoding='utf-8')) if r['tanda']=='T6' and r['resultado'] in('igual','arreglado')]
print('| Función | Resultado | Mutaciones que fallan |'); print('|---|---|---|')
falta=[]
for r in filas:
    ms=cub.get(r['funcion'])
    if not ms: falta.append(r['funcion'])
    print(f"| `{r['funcion']}` | {r['resultado']} | {', '.join('`'+m+'`' for m in dict.fromkeys(ms or ['—']))} |")
import sys; print(len(filas),'filas; sin mutación:',falta,file=sys.stderr)
