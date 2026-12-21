# T5, 3.ª vuelta: las filas que cambian (E5, E6, E7, el desempate y Enemy_OnTouch en vacío).
# Uso: python csv_t5e.py HASH_DE_LAS_TRAZAS
import csv, io, sys
TRAZA = sys.argv[1]
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
raw = open(P, 'rb').read()
crlf = b'\r\n' in raw
txt = raw.decode('utf-8')
filas = list(csv.DictReader(io.StringIO(txt, newline='')))
campos = list(filas[0].keys())
cambios = {}

cambios['Attachment_Launch'] = dict(
    equivalente_port='crates/sim/src/acople.rs:137 (lanzar); crates/sim/src/enemigo.rs:673 (frente)',
    resultado='arreglado',
    prueba='tools/oraculo/tests/t5_m03.rs::attachment_launch (15 llamadas comparadas) (Acople::lanzar con el frente '
    'del jugador, que se compara además con la columna z de la matriz del jugador del nativo, obj.m.m[0][2] y '
    'm[2][2]). Arreglo e7ad0bd: enemigo::frente tomaba el seno y el coseno del giro; el C usa g_pPlayerObj->m '
    '(enemy_attach.c:287-288), que Obj_UpdateMatrix hace con el giro y el cabeceo (RotMatrixYXZ, objects.c:258), y '
    'ahora es proyectil::direccion(giro, cabeceo). Sin el arreglo fallan 11 de las 15, la primera 4_1 llamada 1 '
    '(paso 288): frente x port 3615, nativo 3614 (worktree oraculo_moh/worktrees/t5_rehaz3, t5e/wt3_e5_sin_cabeceo.log); '
    'las otras 4 tienen cabeceo de 12 a 14 y la columna sale igual',
    commit='de3c003, 75124a2, e7ad0bd, 64a24c6',
)
cambios['Enemy_OnDamage'] = dict(
    prueba=None,  # se añade al final
    commit='16f3853, 1889a0f, 1c07b42, 24a472f, 741aadd, d84623b, e7ad0bd',
)
cambios['Enemy_SetAttachments'] = dict(
    equivalente_port='crates/sim/src/enemigo.rs:2920 (ordenar_acoples)',
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_set_attachments (25554 llamadas comparadas) '
    '(EntornoDelPersonaje::ordenar_acoples con el EnemyCtl del nativo y, en 4_2, 4_3, 5_1, 5_3, 7_2, 9_2 y '
    'arma_fija_9_4, el jugador (--vectores-jugador): cada acople, la velocidad de lo que suelta hacia el jugador, y '
    'la de cada granada frente al rumbo (rot.y), la rapidez (speed) y la vel.y de la granada del nativo, que el '
    'nativo vuelca al volver (*granada[H], b06a854), y el azar). Se comparan las 10 granadas de los vectores: las 5 '
    'de ATTC_THROW (5_1 160, 7_2 831 y 1195, arma_fija_9_4 156 y 331) y las 5 de ATTC_THROW_FWD (4_2 396 y 931, '
    '4_3 403, 5_3 234, 9_2 1186). Con la rapidez de ATTC_THROW +1 fallan sus 5; con su vel.y siempre la de cerca, '
    'las 4 de más de 2000 (t5e/wt3_e7_*.log). ATTC_THROW_FWD normaliza con VectorNormalSS como el C '
    '(enemy_attach.c:676-693) desde 162b340, sin dato del nativo que lo distinga. Lo que suelta sale con el frente '
    'del jugador con su cabeceo desde e7ad0bd (attachment_launch lo compara con la matriz del nativo). La suelta '
    'sin articulación (att->joint 0) sale de inl_ObjPart(obj, joint)->pos (enemy_attach.c:706-709) desde 2a48700; '
    'ninguna llamada de los vectores la usa',
    commit='16f3853, 1889a0f, 1c07b42, 2a48700, 09ea2af, 162b340, d84623b, e7ad0bd, b06a854, 64a24c6',
)
cambios['Enemy_AlertOthers'] = dict(
    equivalente_port='crates/sim/src/enemigo.rs:917 (cola_de_alerta); crates/sim/src/mundo.rs:95 (voz_de_alerta)',
    resultado='arreglado',
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_alert_others (974 llamadas comparadas) (mundo::voz_de_alerta con la '
    'lista de objetos del nativo en su orden, g_pObjectList con su tipo y sus bits de variable, frente a la cola '
    'g_AlertQueue del nativo después de la llamada). Vectores de los pasos de los golpes (--vectores-pasos, corrida '
    't5e) de 3_1, 4_1, 4_2, 5_1, 5_3, 7_1 y 9_2: 39 llamadas con el golpe (ST_HIT_FRONT o ST_HIT_BACK) rehacen la '
    'cola, 22 con dos o más compañeros. Se apartan 1020 de las demás grabaciones, que no traen la cola. Arreglo '
    'b522ade: el C recorre g_pObjectList, del más nuevo al más viejo (ObjList_InsertAfterCamera), y el port tomaba '
    'los personajes del más viejo al más nuevo. Sin el arreglo falla 4_2 llamada 16 (paso 357): apuntados port '
    '[786442, 851979], nativo [851979, 786442] (worktree oraculo_moh/worktrees/t5_rehaz3, t5e/wt3_e6_sin_rev.log)',
    commit='b522ade, b06a854, 64a24c6',
)
cambios['Enemy_AlertStep'] = dict(
    equivalente_port='crates/sim/src/mundo.rs:1239 (paso_alerta); crates/sim/src/enemigo.rs:934 (oye_la_voz)',
    resultado='arreglado',
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_alert_step (420 llamadas comparadas) (la cola sin el último '
    'apuntado, y enemigo::oye_la_voz del último con el que da la voz y su foto frente a REQ_ALERTED en su request '
    'después; con los vectores de la corrida t5e). 39 llamadas atienden a alguien (18 con dos o más en la cola) y '
    'en 15 el compañero queda alertado. Se apartan 9 en que el ojo de la pose dibujada (render.jointPos y '
    'render.pose del nativo, RenderObj_JointToWorld) cambia lo que ve: con el ojo del nativo el port da lo mismo '
    'que el nativo en las 9 (divergencia declarada «La simulación coloca con la pose sin mezclar»), y 19 de '
    'grabaciones sin la cola. Arreglo b522ade: se atiende el último apuntado de la cola en el orden del C (antes, '
    'el más nuevo, por el orden de la cola); sin el arreglo, atendiendo el primero, falla 4_2 llamada 7 (paso 358): '
    'apuntados port [786442], nativo [851979] (t5e/wt3_e6_el_primero.log). Con el que da la voz agachado, Ai_CanSee '
    'mira a la mitad de su altura (anim_cmd.c:899-901): sim enemigo::pruebas::la_voz_de_uno_agachado_se_oye_a_su_altura, '
    'que falla sin el arreglo; en los vectores nadie da la voz agachado',
    commit='b522ade, b06a854, 64a24c6, 8bc4dbc',
)
cambios['inl_ObjPart'] = dict(
    notas='El port suelta desde el centro de la pieza `joint` con la pose del paso (2a48700), como el C.',
)
cambios['Enemy_OnTouch'] = dict(
    resultado='',
    prueba='',
    excepcion='solo en vacío: Obj_Collide da 0 en las 5869 llamadas de las 28 corridas (11 con llamadas; 2_1 y 2_2 '
    'contadas enteras en la corrida t5e, las demás en los vectores de vectores_t5): devuelve 0 sin tocar nada, así '
    'que la rama del choque (parar, ST_BUMPED, REQ_HIT_WALL y el giro de AI_WALLS) no corre nunca y replay oraculo '
    'solo compara llamadas vacías. El port sigue al C en esa rama: lado y velocidad con obj->m (enemy_attach.c:752, '
    'obj_collide.c:466-467) desde 24a472f, con sim enemigo::pruebas::el_lado_de_la_caja_va_con_la_matriz y '
    'la_velocidad_contra_una_caja_va_con_la_matriz, que fallan sin el arreglo',
    commit='40d6664, 24a472f',
)
cambios['Obj_FindNearestOfType'] = dict(
    equivalente_port='crates/sim/src/enemigo.rs:2296 (mas_cercano); crates/sim/src/enemigo.rs:775 (el_mas_cercano)',
    excepcion='sin ejecutar: ninguna llamada en las 28 corridas del nativo (22 niveles y 6 grabaciones de más). '
    'Desde 0dd1ac2, en un empate de distancia el port se queda con el más nuevo, como el C (recorre g_pObjectList '
    'y solo cambia con una distancia menor, ai_sight.c:387-414): sim enemigo::pruebas::en_un_empate_gana_el_mas_nuevo, '
    'que falla sin el arreglo',
    commit='0dd1ac2',
)
cambios['Obj_FindNearest'] = dict(
    equivalente_port='crates/sim/src/proyectil.rs:1473 (personaje_cercano); crates/sim/src/enemigo.rs:775 (el_mas_cercano)',
    excepcion='solo corre en las grabaciones después de la primera diferencia del soldado o del jugador (nivel_4_3: '
    '2 desde el paso 493, soldado distinto desde el 25; nivel_4_2: 1 desde el paso 519, soldado distinto desde el 9): '
    'sin comparación válida en replay oraculo. Desde 0dd1ac2, en un empate de distancia el port se queda con el más '
    'nuevo, como el C (ai_sight.c:419-452): sim enemigo::pruebas::en_un_empate_gana_el_mas_nuevo, que falla sin el '
    'arreglo',
    commit='0dd1ac2',
)
n = 0
for f in filas:
    if f['tanda'] != 'T5' or f['funcion'] not in cambios:
        continue
    c = cambios[f['funcion']]
    for k, v in c.items():
        if k == 'prueba' and v is None:
            f['prueba'] = f['prueba'] + '. El casco que salta sale con el frente del jugador con su cabeceo desde ' \
                'e7ad0bd (attachment_launch lo compara con la matriz del nativo); con los cabeceos de estos vectores ' \
                'sale igual'
            continue
        f[k] = v
    f['revisada_por'] = ''
    f['revision_excepcion'] = ''
    n += 1
assert n == len(cambios), n
for f in filas:
    if f['tanda'] == 'T5' and f['funcion'] in ('Enemy_SetAttachments', 'Enemy_AlertStep', 'Enemy_AlertOthers'):
        pass
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if crlf else '\n')
w.writeheader()
w.writerows(filas)
open(P, 'wb').write(out.getvalue().encode('utf-8'))
print('filas cambiadas:', n)
