# Tercera entrega de T4: rellena las filas que cambian (resultado, prueba, commit) y deja vacíos revisada_por y
# revision_excepcion de esas filas. Uso: python csv_t4c.py <t4.log> [csv]
import csv, re, sys
P = sys.argv[2] if len(sys.argv) > 2 else 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
cmp = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\w+): (\d+) llamadas comparadas', log, re.M)}
muertos = {m.group(1): int(m.group(2)) for m in re.finditer(r'^(\w+): (\d+) iguales con el jugador muerto', log, re.M)}
T4 = 'tools/oraculo/tests/t4_m04.rs::'
FIX, PRU = 'b1bc38b', '172302c, 883256e'
VIVO = ('Ctx::objeto da el objeto de un puntero aunque esté muerto, como el C (anim_cmd.c:999-1025, 664-677, '
        '1525-1527: el puntero no mira OBJ_DEAD); solo las búsquedas por tipo (Obj_FindByType, '
        'Obj_FindNearestOfType) saltan los muertos')
C = {
    'AnimCmd_Query': ('arreglado',
        f"{T4}anim_cmd_query ({cmp['AnimCmd_Query']} llamadas comparadas con orden_del_personaje (el Ctx del juego), "
        'el cuerpo del objeto del nativo y el jugador de la traza del nativo al acabar el paso anterior, con el puntero '
        'del jugador del nativo llevado a su referencia; ' + f"{muertos['AnimCmd_Query']} con el jugador muerto "
        '(vectores_t4/1_3 hasta el paso 1580); las consultas de vista con el blanco de Ai_CanSee del nativo; aparte '
        'QRY_HEARS, QRY_IN_SIGHTS, QRY_SELF, el ojo de la pose dibujada y los pasos sin el jugador en la traza). '
        + VIVO + '; sin el arreglo falla: worktree oraculo_moh/worktrees/t4c_e3. Además, replay oraculo: 20656 '
        'llamadas del nativo antes de la primera diferencia de un soldado, un perro o el jugador (19 grabaciones)',
        FIX + ', ' + PRU),
    'AnimCmd_SetOnObj': ('igual',
        'replay oraculo (grabaciones/oraculo, 28 grabaciones): soldados y armas; 231 llamadas del nativo antes de la '
        'primera diferencia de un soldado, un perro o el jugador en su grabación (2 grabaciones). Las 875 llamadas de '
        'los vectores_t4 son sobre el propio objeto (sin puntero); el camino por puntero sigue al C desde ' + FIX
        + ' (' + VIVO + '), sin llamadas del nativo que lo comparen',
        FIX),
    'AnimCmd_GetQuadrant': ('arreglado',
        f"{T4}anim_cmd_get_quadrant ({cmp['AnimCmd_GetQuadrant']} llamadas comparadas con orden_del_personaje (el Ctx "
        'del juego), el cuerpo del objeto del nativo y el jugador de la traza del nativo al acabar el paso anterior; '
        'incluye arma_fija_9_4 (vectores_t4/arma_fija_9_4); con el otro objeto en una variable se compara si es el '
        'jugador, y las 4 de los vectores son otro objeto, aparte). Obj_FindByType (objects.c:1931) no da el jugador '
        'muerto (OBJ_DEAD): en 1_3, paso 1520, el port daba cuadrante 3 y el nativo 0 y 0; sin el arreglo falla: '
        'worktree oraculo_moh/worktrees/t4b_e2. Por puntero, ' + VIVO + ' (' + FIX + ')',
        '813f7e3, 2b6d4b4, 20ed6ef, ' + FIX + ', ' + PRU),
    'Ai_CanSee': ('igual',
        f"{T4}ai_can_see ({cmp['Ai_CanSee']} llamadas comparadas; con las de 1_3 desde el paso 1440); las que "
        'cambian dan lo mismo con el ojo del nativo: el ojo de la pose dibujada, divergencia declarada «La simulación '
        'coloca con la pose sin mezclar»',
        '657a2b4'),
}
rows = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
campos = list(rows[0].keys())
n = 0
for r in rows:
    if r['tanda'] == 'T4' and r['funcion'] in C:
        res, pru, com = C[r['funcion']]
        r['resultado'], r['prueba'], r['commit'] = res, pru, com
        r['revisada_por'] = r['revision_excepcion'] = ''
        n += 1
with open(P, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=campos, lineterminator='\n')
    w.writeheader(); w.writerows(rows)
print('filas cambiadas', n)
