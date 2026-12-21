# T5R3: rellena revisada_por y revision_excepcion de las filas T5 vacías en funciones.csv (solo esas dos columnas).
import csv, io

P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
raw = open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw, newline='')))
campos = list(rows[0].keys())

REV = {
    'Obj_FindNearestOfType': 'aceptada: 0 llamadas en las 28 corridas (t5/cobertura.txt). El desempate de 0dd1ac2 es '
    'fiel a ai_sight.c:387-414 (recorre g_pObjectList, del más nuevo al más viejo, y solo cambia con <); su prueba de '
    'sim falla sin el arreglo (T5R3, t5r3/mut/m6_empate_sim.log)',
    'Obj_FindNearest': 'aceptada: 3 llamadas, 0 antes de la primera diferencia (4_2 desde el paso 519, 4_3 desde el '
    '493; t5/antes_de_diferir.txt). Desempate de 0dd1ac2 fiel a ai_sight.c:420-452, misma prueba de sim',
    'Enemy_OnDamage': 'aceptada (arreglado): el casco sale con el frente con cabeceo (E5, e7ad0bd), comparado en '
    'attachment_launch: sin el cabeceo fallan 11 de 15 (T5R3 m1). 741aadd y E4 siguen como los dejó T5R2',
    'Attachment_Launch': 'aceptada (arreglado): el frente es la columna z de la m del jugador '
    '(enemy_attach.c:287-288) y la prueba lo compara con obj.m del nativo; sin el cabeceo fallan 11 de 15 (T5R3 m1). '
    'Riesgo para T6: la prueba da al port el rot.x del nativo; en el juego el port usa Jugador::cabeceo (ctl->pitch), y '
    'en modos 7-8 Player_UpdateAim mueve rot.x con spin.x (player.c:2004-2007, 2199-2211; spin.x no nulo en los '
    'vectores de 9_2)',
    'inl_ObjPart': 'aceptada: 0 llamadas en las 28 corridas; la nota obsoleta («suelta desde los pies») está '
    'corregida. Sigue el riesgo del fotograma de ObjPart.pos que apuntó T5R2',
    'Enemy_SetAttachments': 'aceptada (igual): las 10 granadas se comparan con el nativo (rumbo, rapidez, vel.y). '
    'T5R3 lo repitió con otras mutaciones: sin el +5 de más allá de 1300 fallan 5, con el umbral de vel.y en 2500 '
    'fallan 5, y E2 con el rumbo −1 falla en las 5 de ATTC_THROW_FWD (t5r3/mut/m5*, m7)',
    'Enemy_OnTouch': 'aceptada: solo en vacío. Las 5869 llamadas cuadran con la cobertura (t5/cobertura.txt, 11 '
    'corridas: 1_3 814, 2_1 1795, 2_2 1784, 3_1 288, 3_4 320, 4_2 31, 4_3 332, 5_1 276, 5_3 82, 7_1 16, 9_2 131) y '
    'todas tienen vuelve=0; con f == 0 no se toca nada (enemy_attach.c:730-736)',
    'Enemy_AlertOthers': 'aceptada (arreglado): sin el .rev() de cola_de_alerta fallan 11 llamadas (T5R3 m2). En las 7 '
    'corridas con la lista, los personajes van del más nuevo al más viejo también dentro de un paso (handle mayor '
    'antes), como ObjList_InsertAfterCamera (objects.c:866-869)',
    'Enemy_AlertStep': 'rechazada (arreglado): E8 de T5R3. enemy_alert_step hace por su cuenta el pop de la cola, así '
    'que no prueba el Mundo::paso_alerta del port: si este atiende el primero en vez del último, no falla ninguna '
    'prueba (t5r3/mut/m3_*). La mutación «el primero» de T5 estropeaba la prueba (t5e/wt3.sh:35-42), no el juego. '
    'oye_la_voz y el agachado, bien',
}
cambiadas = []
for r in rows:
    if r['tanda'] == 'T5' and r['funcion'] in REV and not r['revisada_por'] and not r['revision_excepcion']:
        r['revision_excepcion'] = REV[r['funcion']]
        r['revisada_por'] = 'T5R'
        cambiadas.append(r['funcion'])
vacias = [r['funcion'] for r in rows if r['tanda'] == 'T5' and not r['revisada_por']]
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader()
w.writerows(rows)
open(P, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('cambiadas', len(cambiadas), cambiadas)
print('T5 sin revisada_por', vacias)
