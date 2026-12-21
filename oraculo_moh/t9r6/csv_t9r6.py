# csv_t9r6.py: los cambios de la 6.ª T9R en funciones.csv (revision_excepcion de las filas T9; revisada_por vacía,
# porque la tanda se rehace) y en tandas.csv (veredicto de T9). Copias de antes: funciones_antes_t9r6.csv y
# tandas_antes_t9r6.csv.
import csv, io
A = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
RECHAZADAS = {
 'Player_DrawScope': 'rechazada (T9R 6.ª, E3): no es «sin ejecutar»: la cobertura de t9b\\modos\\modos_12_2 da 52 llamadas (primera en el paso 57) y la de modos_12_3, 46 (paso 60), src/level2p/player.c:1387, con la mira telescópica; el motivo que vale es P (dibuja triángulos, rectángulos y líneas de la GPU), como las demás de dibujo de T9, con la diferencia del port apuntada',
}
NUEVAS = {
 'ResetLevelStats': 'aceptada (T9R 6.ª): solo pone a 0 las estadísticas y las bajas por arma (main_loop.c:243-279); en LEVEL2P nada las suma y 0 de 14 llamadas guardadas cambian memoria; la mutación ahe1 vive por eso',
 'Decals_Reset': 'aceptada (T9R 6.ª): corre una vez por corrida, en la carga (main_loop.c:449), antes de que haya ninguna marca (g_DecalIdx = −1 y flags a 0); 0 de 14 guardadas con alguna antes',
}
MUESTRA = {
 'Compartment_Draw': 'muestra T9R 6.ª: dibujo del compartimento (P); el port dibuja el nivel entero, declarado',
 'FinishCompartmentLoad': 'muestra T9R 6.ª: 0 llamadas en las 282 coberturas LEVEL2P de oraculo_moh (el port carga todos los TSP de una vez)',
 'Pose_Blend': 'muestra T9R 6.ª: se sostiene: en la rama lineal de coseno negativo el port da el cuaternión opuesto (el mismo giro), ±1 de redondeo; lo demás se compara (agq1-agq4 fallan también en pose_blend)',
 'SolidProp_Create': 'muestra T9R 6.ª: 0 llamadas en las 282 coberturas LEVEL2P (las 5 de vectores\\o2_2_1 son de LEVEL)',
 'ResetLevelStats': 'muestra T9R 6.ª: ver arriba',
 'inl_LenXZ': 'muestra T9R 6.ª: la geometría del arma hacia el blanco (player.c:2614), que el port aproxima en coma flotante en app (divergencia declarada «El cuerpo del jugador no gira hacia la mira»)',
 'Level_InitSystems': 'muestra T9R 6.ª: la carga entera en una llamada; lo que deja se compara en sus funciones',
 'InitLevel': 'muestra T9R 6.ª: arranque del nivel; su SetPushDir y lo demás se comparan aparte',
 'Player_Taunt': 'muestra T9R 6.ª: 0 llamadas en las 282 coberturas LEVEL2P',
 'PauseSprites_Link': 'muestra T9R 6.ª: se sostiene: solo engancha las imágenes activas de la pausa (main_loop.c:989) y lo único que toca .active las apaga (main_loop.c:984)',
 'inl_CopyMatrix': 'muestra T9R 6.ª: copia de matriz para el cuerpo visible, que el port no tiene (declarado, Red)',
}
SIN_EXC = {'Powerup_OnTouchDamageDown', 'Powerup_InitDamageDown', 'Powerup_OnTouchAir', 'Powerup_InitAir'}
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
    f = x['funcion']
    if x['excepcion']:
        if f in RECHAZADAS:
            v = RECHAZADAS[f]
        elif f in NUEVAS:
            v = NUEVAS[f]
        else:
            assert v.startswith('aceptada (T9R 5.ª'), (f, v)
            v = 'aceptada (T9R 6.ª, como T9R 5.ª' + v[len('aceptada (T9R 5.ª'):].replace(', como T9R', ',', 1)
            if x['excepcion'].startswith('sin ejecutar'):
                v += '; T9R 6.ª: sigue sin llamadas en las 282 coberturas LEVEL2P de oraculo_moh (todas las carpetas)'
        if f in MUESTRA:
            v += '; ' + MUESTRA[f]
    else:
        assert f in SIN_EXC or v == '', f
        v = ''
    x['revision_excepcion'] = v
    x['revisada_por'] = ''
    if (x['revision_excepcion'], x['revisada_por']) != antes:
        cambios += 1
for f in list(RECHAZADAS) + list(NUEVAS) + list(MUESTRA) + list(SIN_EXC):
    assert any(x['funcion'] == f and x['tanda'] == 'T9' for x in rows), f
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
        x['veredicto'] = 'SE REHACE'
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('tandas.csv: T9 = SE REHACE')
