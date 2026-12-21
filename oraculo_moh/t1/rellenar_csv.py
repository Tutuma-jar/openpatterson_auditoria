# Rellena las filas T1 de revision/funciones.csv (solo ejecucion, resultado, prueba, commit, excepcion).
import csv, glob, os, sys

REV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
COB = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/o2/nat/*.cobertura.txt'

cov = {}
for f in glob.glob(COB):
    lvl = os.path.basename(f).split('.')[0].replace('nivel_', '')
    for l in open(f, encoding='utf-8'):
        if l.startswith('#'):
            continue
        p = l.rstrip('\n').split('\t')
        if len(p) < 3:
            continue
        if int(p[1]) > 0:
            cov.setdefault(p[0], {})[lvl] = (int(p[1]), int(p[2]))

ALIAS = {'rand': 'psx_rand', 'srand': 'psx_srand', 'free': 'psx_free'}
T1 = 'tools/oraculo/tests/t1_m13.rs::'
GC = 'tools/nativo/tests/gte_cruzado.rs::libgte_del_port_frente_al_slus_del_disco'
OR21 = 'tools/replay oraculo::grabaciones/oraculo/nivel_2_1.estado'
OR11 = 'tools/replay oraculo::grabaciones/oraculo/nivel_1_1.estado'

ARREGLADO = {
    'ratan2': ('68f9329', GC + '; ' + T1 + 'ratan2'),
    'SquareRoot0': ('68f9329', GC + '; ' + T1 + 'square_root0'),
    'SquareRoot12': ('68f9329', GC + '; ' + T1 + 'square_root12'),
    'RotMatrix': ('68f9329', GC),
    'RotMatrixYXZ': ('68f9329', GC + '; ' + T1 + 'obj_update_matrix'),
    'inl_Rand': ('88a5b66', 'crates/sim/src/rand.rs::tests::el_producto_se_desborda_en_32_bits; ' + T1 + 'inl_rand'),
    'Player_Restart': ('580a5ce', OR21),
    'InitNewLife': ('848a8ff', 'crates/sim/src/cielo.rs::tests::gasta_511_numeros; ' + OR21),
}
IGUAL_V = {
    'rsin': T1 + 'rsin', 'rcos': T1 + 'rcos', 'rand': T1 + 'rand',
    'Obj_UpdateMatrix': T1 + 'obj_update_matrix', 'Obj_RotMatrix': T1 + 'obj_update_matrix; ' + GC,
    'Vec_ApproxDistXZ': T1 + 'vec_approx_dist_xz',
    'libc_abs': T1 + 'libc_abs', 'libc_labs': T1 + 'libc_labs',
}
# Las de inlines.h con escalares: se añaden si pasan con los vectores rehechos (argv).
for n in sys.argv[1:]:
    IGUAL_V[n] = T1 + n.lower()

# T que corren en 2_1 y cuyo efecto se compara: 1799 pasos iguales salvo la semilla (sonido, T7) y el paso de
# la traza en que aparece el soldado (la cola de mensajes se vacía en Frame_Sync, tras tomar la traza).
IGUAL_T21 = set('''Level_ReadOptions Frame_IdleStep Frame_Sync Frame_VSyncCallback inl_Abs inl_Min inl_Max inl_Min3
inl_Max3 inl_ObjFromHandle Level_InitSystems MainLoop ResetLevelStats Player_NewLife Decals_Reset InitLevel
Pause_Update Level_Run inl_Cheat level_entry SimpleObjectDeleteHandler ObjectDeleteHandler Obj_InViewDist
Obj_TickOffscreen ObjDef_Get RenderObj_InitByType FreeRenderObject Obj_InitDefaults Obj_Create
ObjList_InsertAfterCamera FrameEnd_Stub ObjList_Remove Obj_Delete Obj_UpdateAll Obj_CollideAll Obj_SavePrevPos
Obj_Move SpawnEntityByType Obj_FindByType AiBlock_Alloc Entity_SpawnPosed Handle_IsObject Handle_Set Handle_Make
Handle_Index Handle_Clear Handle_IsStale Handle_Register Handle_MarkForDelete Handle_DeleteMarked InitHeap
HeapAlloc free RotTransSV'''.split())
IGUAL_T11 = {'ObjList_Append', 'ObjFromHandle', 'RotTrans'}

NO_COMPILADAS = {'sin_1', 'SetRotMatrix', 'RotTransPers', 'MulMatrix', 'SetTransMatrix', 'MulMatrix0'}

P_SIN_COMPARADOR = ('P: no hay todavía comparador de primitivas ni de órdenes de la SPU (el nativo no vuelca la OT '
                    'ni el port la suya en el mismo formato); queda para la fase siguiente')
V_PUNTEROS = ('V: los vectores del nativo solo traen los punteros (la matriz del GTE y lo apuntado no se vuelcan); '
              'hace falta ampliar --vectores para compararla aislada')

EXC = {
    'Frame_IdleWork': 'inalcanzable en el nativo: el VSync del arnés llega sin espera, así que Frame_Sync no entra en '
                      'el bucle de relleno; el trabajo que hace (MsgSys_ProcessPendingMessages, SpawnQueue_Flush) se '
                      've por Frame_IdleStep',
    'LevelInit_Stub': 'inalcanzable: función vacía sin llamadas en el decomp',
    'ShutdownSystem': 'inalcanzable en el oráculo: solo al salir del juego',
    'UpdateLevelStats': 'sin escenario: solo al acabar el nivel (ningún escenario de 1800 pasos llega)',
    'Level_Exit': 'sin escenario: solo al acabar el nivel',
    'Pause_StrafeEdge': 'sin escenario: menú de pausa (ninguna grabación pausa)',
    'Pause_YawEdge': 'sin escenario: menú de pausa',
    'inl_CopyText': 'sin escenario: menú de pausa',
    'SaveLayers': 'sin escenario: menú de pausa',
    'MuteVoices': 'sin escenario: menú de pausa',
    'ShowMain': 'sin escenario: menú de pausa',
    'ShowConfirm': 'sin escenario: menú de pausa',
    'PauseSprites_Reset': 'sin escenario: menú de pausa',
    'Level_ShowEndScreen': 'sin escenario: pantalla de fin de nivel',
    'Obj_SetPos': 'inalcanzable en los escenarios: 0 llamadas en los 17 niveles que corre el nativo',
    'Obj_ApplyLights': 'inalcanzable en los escenarios: 0 llamadas en los 17 niveles',
    'Obj_OnGoalSet': 'inalcanzable en los escenarios: 0 llamadas en los 17 niveles',
    'VectorNormalS': 'inalcanzable: el nativo usa el ensamblador del SLUS (asm_VectorNormal*), no esta versión en C',
    'VectorNormal_Core': 'inalcanzable: el nativo usa asm_VectorNormal_Core del SLUS',
    'main': 'inalcanzable en nativo_level: el arnés entra por level_entry',
    'srand': 'de la shell: nativo_level no la llama (0 llamadas); la semilla viene del arnés',
    'Level_Respawn': 'corre en 5 niveles, siempre después de diferencias anteriores (semilla, soldados) que no son de '
                     'M13; sin comparar aislada',
    'RotMatrixX': 'corre solo en 2 niveles (6 llamadas) y tras otras diferencias; RotMatrix (X·Y·Z) cubierta en '
                  'gte_cruzado, RotMatrixX no tiene vector propio',
    'Mem_AllocFromSizes': 'memoria del original: el port no reparte un montón de la PSX (diseño)',
    'CdLoadFileBestFit': 'el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente que comparar (diseño)',
    'CdGetRootDir': 'el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente (diseño)',
    'CdSearchFile': 'el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente (diseño)',
    'CdFindInDir': 'el port lee el disco con su lector ISO 9660 (crate disc): no hay equivalente (diseño)',
    'ObjDef_Find': 'el port resuelve los ObjDef por índice al cargar (assets), no por búsqueda de id; sin equivalente '
                   'que llamar con el vector',
}
for n in ('inl_DotSV', 'inl_DotRow', 'inl_Dist', 'inl_QuatToMatrix', 'inl_Scale', 'ApplyRotMatrix',
          'ApplyMatrixLV', 'TransposeMatrix', 'MulMatrix2'):
    EXC.setdefault(n, V_PUNTEROS)


def ejec(n):
    c = cov.get(ALIAS.get(n, n), {})
    if not c:
        return ''
    tot = sum(v for v, _ in c.values())
    for k in ('2_1', '1_1'):
        if k in c:
            return f'nivel_{k}: {c[k][0]} llamadas, primera en el paso {c[k][1]} ({tot} en {len(c)} niveles)'
    k = sorted(c)[0]
    return f'nivel_{k}: {c[k][0]} llamadas, primera en el paso {c[k][1]} ({tot} en {len(c)} niveles)'


filas = list(csv.DictReader(open(REV, encoding='utf-8')))
cols = list(filas[0].keys())
cuenta = {}
for f in filas:
    if f['tanda'] != 'T1':
        continue
    n = f['funcion']
    e = ejec(n)
    for k in ('ejecucion', 'resultado', 'prueba', 'commit', 'excepcion'):
        f[k] = ''
    if n in ARREGLADO:
        f['ejecucion'], f['resultado'], f['commit'], f['prueba'] = e, 'arreglado', *ARREGLADO[n]
    elif n in IGUAL_V:
        f['ejecucion'], f['resultado'], f['prueba'] = e, 'igual', IGUAL_V[n]
    elif n in IGUAL_T21 and e.startswith('nivel_2_1'):
        f['ejecucion'], f['resultado'], f['prueba'] = e, 'igual', OR21
    elif n in IGUAL_T11 and e:
        f['ejecucion'], f['resultado'], f['prueba'] = e, 'igual', OR11
    elif n in NO_COMPILADAS:
        f['ejecucion'] = e
        f['excepcion'] = ('inalcanzable: el nativo no la compila (el decomp la tiene en el SDK pero ningún código del '
                          'nivel la llama; 0 llamadas)')
    elif n in EXC:
        f['ejecucion'], f['excepcion'] = e, EXC[n]
    elif f['metodo'] == 'P':
        f['ejecucion'], f['excepcion'] = e, P_SIN_COMPARADOR
    else:
        f['ejecucion'], f['excepcion'] = e, 'SIN CLASIFICAR'
    r = f['resultado'] or ('excepcion' if f['excepcion'] else '?')
    cuenta[r] = cuenta.get(r, 0) + 1
    if f['excepcion'] == 'SIN CLASIFICAR':
        print('sin clasificar:', n, f['metodo'])

with open(REV, 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=cols, lineterminator='\n')
    w.writeheader()
    w.writerows(filas)
print(cuenta)
