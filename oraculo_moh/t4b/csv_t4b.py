# Rehechura de T4: rellena de nuevo las filas que cambian (ejecucion, resultado, prueba, commit, excepcion) y
# deja vacíos revisada_por y revision_excepcion de esas filas. Uso: python csv_t4b.py <t4.log> [csv]
import csv, re, sys
P = sys.argv[2] if len(sys.argv) > 2 else 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
cmp = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\w+): (\d+) llamadas comparadas', log, re.M)}
T4 = 'tools/oraculo/tests/t4_m04.rs::'
E1, OP, FT, PR3 = '8b360af', '2b6d4b4', '813f7e3', '20ed6ef'
NAC = (f"{T4}personaje_al_nacer ({cmp['personaje_al_nacer']} llamadas comparadas: Obj_SetAnim desde "
       'Entity_SpawnPosed, soldados en el origen con la matriz identidad y el perro de 1_3 colocado con la matriz '
       'de su entidad; sin el arreglo del perro falla: worktree oraculo_moh/worktrees/t4b_e1)')
MUNDO = (' con orden_del_personaje (el Ctx del juego), el cuerpo del objeto del nativo y el jugador de la traza del '
         'nativo al acabar el paso anterior; incluye arma_fija_9_4 (vectores_t4/arma_fija_9_4)')
C = {
    'Obj_ApplyAnimMotion': ('arreglado', None, '4172efd, 595c152, ' + E1 + ', 15bdada, ' + PR3, '',
                            '; el perro nace con la matriz de su entidad (dog.c:131-132): ' + NAC),
    'Ai_Step': ('arreglado', None, '628a349, ' + E1 + ', 15bdada, ' + PR3, '',
                '; el perro da su primer paso ya colocado (Dog_Create): ' + NAC),
    'AnimCmd_GetQuadrant': ('arreglado', T4 + f"anim_cmd_get_quadrant ({cmp['AnimCmd_GetQuadrant']} llamadas "
                            'comparadas' + MUNDO + '; las 4 en que el otro objeto sale de una variable, aparte). '
                            'Obj_FindByType (objects.c:1931) no da el jugador muerto (OBJ_DEAD): en 1_3, paso '
                            '1520, el port daba cuadrante 3 y el nativo 0 y 0; sin el arreglo falla: worktree '
                            'oraculo_moh/worktrees/t4b_e2', FT + ', ' + OP + ', ' + PR3, '', None),
    'AnimCmd_FindScenePoint': ('igual', T4 + f"anim_cmd_find_scene_point ({cmp['AnimCmd_FindScenePoint']} llamadas "
                               'comparadas' + MUNDO + '; las 108 con skip distinto de −1 miran hUser, que no viene '
                               'en los vectores, aparte)', OP + ', ' + PR3, '', None),
    'AnimCmd_SendMsgSelf': ('igual', T4 + f"anim_cmd_send_msg_self ({cmp['AnimCmd_SendMsgSelf']} llamadas "
                            'comparadas' + MUNDO + ', frente al Msg_Send del nativo; solo hay vectores de Msg_Send '
                            'de arma_fija_9_4 y 1_3: las de los otros niveles, aparte)', OP + ', ' + PR3, '', None),
    'Ai_FindScenePoint': ('igual', T4 + f"ai_find_scene_point ({cmp['Ai_FindScenePoint']} llamadas comparadas), "
                          'con el jugador de la traza del nativo, también en arma_fija_9_4; las 108 que miran los '
                          'puntos ocupados (skip distinto de −1), sin hUser en los vectores, aparte', '657a2b4, ' + PR3,
                          '', None),
}
rows = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
campos = list(rows[0].keys())
hechas = 0
for r in rows:
    if r['tanda'] != 'T4':
        continue
    f = r['funcion']
    if f == 'Ai_GoToPoint':
        e = r['excepcion'].replace('AI_GOTO_POINT', 'AI_POINT')
        if e != r['excepcion']:
            r['excepcion'] = e
            r['revisada_por'] = r['revision_excepcion'] = ''
            hechas += 1
        continue
    if f not in C:
        continue
    res, p, c, e, mas = C[f]
    r['resultado'] = res
    r['prueba'] = p if p is not None else r['prueba'] + mas
    r['commit'] = c
    r['excepcion'] = e
    if f in ('AnimCmd_GetQuadrant', 'AnimCmd_FindScenePoint', 'AnimCmd_SendMsgSelf'):
        r['ejecucion'] = r['ejecucion']
    r['revisada_por'] = r['revision_excepcion'] = ''
    hechas += 1
with open(P, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=campos, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print('filas cambiadas', hechas)
