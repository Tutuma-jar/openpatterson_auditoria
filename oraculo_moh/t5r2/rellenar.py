# T5R2: rellena revisada_por y revision_excepcion de filas T5 en funciones.csv (solo esas dos columnas).
import csv, io, sys

P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
raw = open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw, newline='')))
campos = list(rows[0].keys())

REV = {
    'inl_ObjPart': 'aceptada: 0 llamadas en las 28 corridas (T5R lo contó); la única que la usa es la suelta con att->joint 0 '
    'de Enemy_SetAttachments (enemy_attach.c:706-709), que tampoco corre (en las 73 sueltas de los vectores todo acople '
    'tiene articulación). El port la sigue desde 2a48700 con la pose del paso; el C lee ObjPart.pos del último '
    'Obj_UpdateBounds (objects.c:1078, tras el onUpdate): riesgo abierto de un fotograma, sin datos. La columna notas '
    'sigue diciendo «suelta desde los pies»: ya no es cierto',
    'EnemyMeshPool_Alloc': 'aceptada: divergencia declarada «Sin límite de soldados vivos»; el motivo nuevo es el que '
    'sostuvo T5R (Enemy_Create no crea con g_EnemyPoolsUsed >= 4, enemy.c:498; las 76 llamadas acaban en un soldado '
    'o un perro creado)',
    'Enemy_SetAttachments': 'rechazada (igual): E5 (lo que suelta sale con el frente del jugador sin su cabeceo; el C '
    'usa g_pPlayerObj->m, enemy_attach.c:287-288) y E7 (las 4 llamadas con ATTC_THROW, 5_1 160, 7_2 831 y '
    'arma_fija_9_4 156 y 331, no tienen el jugador en los vectores: de su granada solo se mira que salga, aunque el '
    'informe dice que se compara). 741aadd, E2 y E3 bien (T5R2)',
    'Enemy_OnDamage': 'rechazada (arreglado): 741aadd es fiel (obj_collide.c:736-766, s apunta a src->parts y '
    'Obj_DisarmParts la gasta; sin él falla 4_3 llamada 114, repetido); E4 bien; pero el casco que salta usa el frente '
    'del jugador sin su cabeceo (E5: Attachment_Launch con g_pPlayerObj->m, enemy.c:255)',
    'Attachment_Launch': 'rechazada (igual): E5. La rama hacia delante usa obj->m.m[0][2] y m[2][2] del jugador '
    '(enemy_attach.c:287-288), que lleva el cabeceo (Obj_UpdateMatrix, objects.c:263-267); el port usa [rsin(rot.y), '
    'rcos(rot.y)] (enemigo::frente). En los 15 vectores la m del nativo difiere de la del giro solo (hasta 22 en 9_2); '
    'coincide el resultado por la rapidez 10',
    'Enemy_AlertOthers': 'rechazada (igual): E6. El C recorre g_pObjectList, del más nuevo al más viejo (spawn.c: '
    'ObjList_InsertAfterCamera; en los vectores obj[0009].next = obj[0008]); el port toma los 5 primeros de '
    'vista.otros, del más viejo al más nuevo (mundo.rs:1104-1119), y Enemy_AlertStep saca el último: otro orden y, '
    'con más de 5, otros compañeros. La rama del golpe no corre antes de la primera diferencia (Enemy_OnDamage y '
    'Dog_OnDamage tienen 0 llamadas antes): las 12161 llamadas son todas en vacío',
    'Enemy_AlertStep': 'rechazada (igual): E6. Antes de la primera diferencia la cola siempre está vacía (solo la llena '
    'la rama del golpe de Enemy_AlertOthers): las 9056 llamadas son en vacío, y la cola del port va en orden inverso',
}
# Filas que T5 dejó sin revisar y no llevan error: solo revisada_por.
SIN_ERROR = {'Dog_OnDamage', 'Enemy_UpdateAttachments', 'Enemy_Fire', 'Enemy_OnTouch'}

cambiadas = []
for r in rows:
    if r['tanda'] != 'T5':
        continue
    f = r['funcion']
    if f in REV:
        r['revision_excepcion'] = REV[f]
        r['revisada_por'] = 'T5R'
        cambiadas.append(f)
    elif f in SIN_ERROR:
        r['revisada_por'] = 'T5R'
        cambiadas.append(f)
vacias = [r['funcion'] for r in rows if r['tanda'] == 'T5' and not r['revisada_por']]
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader()
w.writerows(rows)
open(P, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('cambiadas', len(cambiadas), cambiadas)
print('T5 sin revisada_por', vacias)
