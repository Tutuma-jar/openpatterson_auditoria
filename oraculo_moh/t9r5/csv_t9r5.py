# csv_t9r5.py: los cambios de la 5.ª T9R en funciones.csv (revision_excepcion de las filas T9; revisada_por vacía,
# porque la tanda se rehace) y en tandas.csv (veredicto de T9). Copias de antes: funciones_antes_t9r5.csv y
# tandas_antes_t9r5.csv.
import csv, io
A = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
RECHAZADAS = {
 'Powerup_OnTouchDamageDown': 'rechazada (T9R 5.ª, E2): ya no es «sin ejecutar»: la cobertura de expira_12_2_1292 y expira_12_2_1891 (la corrida pila_12_2) da 2 llamadas en el paso 633, con Powerup_CanTake 2, Powerup_Grant 1, Powerup_Announce 1 y Powerup_Taken 1; la prueba on_touch! ya existe (t9_recogibles.rs, Poder::MenosDano) y da 0 llamadas porque faltan sus vectores',
 'Powerup_InitDamageDown': 'rechazada (T9R 5.ª, E2): ya no es «sin ejecutar»: la cobertura de expira_12_2_1292 y expira_12_2_1891 (la corrida pila_12_2) da 1 llamada en el paso 633, desde Player_DropPowerup; powerup_init_potenciadores (t9_level2p.rs) ya la lleva y le faltan sus vectores',
}
MUESTRA = {
 'Player_PoseBody': 'muestra T9R 5.ª: solo posa el cuerpo visible por el cabeceo y la granada (player.c:3310); el port no tiene modelo del jugador (divergencias.md: «Tampoco está Player_PoseBody»)',
 'Decals_Draw': 'muestra T9R 5.ª: dibujo de las marcas, P',
 'DrawCtx_SetViewSize': 'muestra T9R 5.ª: fija la media pantalla (0x21C x 0x78, display.c:21-25), sin pantalla partida en el port',
 'Pause_StrafeEdge': 'muestra T9R 5.ª: 0 llamadas en las 50 coberturas',
 'PlayerBody_InitCam': 'muestra T9R 5.ª: solo fija la articulación y los puntos de CAM_BODY (player.c:1785-1796), que el port no usa (divergencias.md: «La muerte en red es la de LEVEL»)',
 'Player_CountHit': 'muestra T9R 5.ª: solo hits++ (player.c:3441-3446) y nadie lo lee en LEVEL2P (grep: la única otra lectura es de LEVEL, level/player.c:2618)',
 'Player_Create': 'muestra T9R 5.ª: crea el objeto (player.c:1836-1858); tipo, flags, collideMask y handlers no tienen campo propio en el port y lo de Player_Init se compara',
 'Match_End': 'muestra T9R 5.ª: 0 llamadas en las 50 coberturas',
 'PlayerBody_Advance': 'muestra T9R 5.ª: anima el cuerpo visible, que el port no tiene',
 'Camera_FromTargetAnim': 'muestra T9R 5.ª: la cámara CAM_BODY que mira el cuerpo propio (camera.c:83); el port usa la de LEVEL (divergencia declarada)',
 'Obj_PoseSkeletonThunk': 'muestra T9R 5.ª: solo llama a Obj_PoseSkeleton (pose.c:475-477) para el cuerpo visible',
 'Pause_Update': 'muestra T9R 5.ª: se sostiene (la pausa es de la aplicación y está declarada: «La pausa no para la partida en red»), pero el motivo no es exacto: las 14 llamadas guardadas en vectores_t9 dan todas vuelve=0 sin cambiar nada, y en las 50 coberturas no se abre nunca (MuteVoices, OpenWindows y DrawMain, 0 llamadas)',
}
p = A + r'\funciones.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw)))
campos = list(rows[0].keys())
cambios = 0
for x in rows:
    if x['tanda'] != 'T9':
        continue
    antes = (x['revision_excepcion'], x['revisada_por'])
    v = x['revision_excepcion']
    if x['excepcion']:
        if x['funcion'] in RECHAZADAS:
            v = RECHAZADAS[x['funcion']]
        else:
            v = v.replace('aceptada (T9R 4.ª, como T9R 3.ª y 2.ª)', 'aceptada (T9R 5.ª, como T9R 4.ª, 3.ª y 2.ª)', 1)
            v = v.replace('aceptada (T9R 4.ª, como T9R 3.ª)', 'aceptada (T9R 5.ª, como T9R 4.ª y 3.ª)', 1)
            assert v.startswith('aceptada (T9R 5.ª'), (x['funcion'], v)
            if x['excepcion'].startswith('sin ejecutar'):
                v += '; T9R 5.ª: sigue sin llamadas en las 50 coberturas de vectores_t9'
            if x['funcion'] in MUESTRA:
                v += '; ' + MUESTRA[x['funcion']]
    else:
        assert v == '', x['funcion']
    x['revision_excepcion'] = v
    x['revisada_por'] = ''
    if (x['revision_excepcion'], x['revisada_por']) != antes:
        cambios += 1
assert all(any(x['funcion'] == f and x['tanda'] == 'T9' for x in rows) for f in list(RECHAZADAS) + list(MUESTRA))
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('funciones.csv: filas T9 cambiadas', cambios)
p = A + r'\tandas.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw)))
campos = list(rows[0].keys())
for x in rows:
    if x['tanda'] == 'T9':
        x['informe_revision'] = 'T9R.md'
        x['veredicto'] = 'SE REHACE'
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('tandas.csv: T9 SE REHACE')
