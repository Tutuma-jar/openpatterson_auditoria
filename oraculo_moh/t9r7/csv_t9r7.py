# csv_t9r7.py: los cambios de la 7.ª T9R en funciones.csv (revision_excepcion de las filas T9 con excepción;
# revisada_por vacía, porque la tanda se rehace) y en tandas.csv (veredicto de T9). Copias de antes:
# funciones_antes_t9r7.csv y tandas_antes_t9r7.csv.
import csv, io
A = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
MUESTRA = {
 'SpawnByType': 'muestra T9R 7.ª: 0 llamadas en las 299 coberturas LEVEL2P',
 'Level_ShowEndScreen': 'muestra T9R 7.ª: 0 llamadas en las 299 coberturas LEVEL2P',
 'Level_SetState': 'muestra T9R 7.ª: 0 llamadas en las 299 coberturas LEVEL2P',
 'AnnounceLeader': 'muestra T9R 7.ª: 123 llamadas, solo desde Match_ShowResults (player.c); qué voces encola lo compara match_show_results (aho2 falla; aho1, gana el jugador 1, no sale)',
 'InitDisplay': 'muestra T9R 7.ª: dibujo y pantalla partida, declarado',
 'DrawFrame': 'muestra T9R 7.ª: dibujo, declarado',
 'FreeRenderObject': 'muestra T9R 7.ª: memoria del original',
 'PlayerBody_AnimSpeed': 'muestra T9R 7.ª: el cuerpo visible animado no existe en el port (declarado, Red)',
 'Level_ResetGraph': 'muestra T9R 7.ª: gráficos de la PS1',
 'inl_PadPressed': 'muestra T9R 7.ª: inline del flanco de SELECT (player.c:1021, 1077), que la llamada no trae',
 'PlayerBody_Update': 'muestra T9R 7.ª: el cuerpo de los demás no se anima (declarado, Red)',
 'Frame_Begin': 'muestra T9R 7.ª: dibujo, declarado',
}
p = A + r'\funciones.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw)))
campos = list(rows[0].keys())
n = 0
for x in rows:
    if x['tanda'] != 'T9':
        continue
    v = x['revision_excepcion']
    if x['excepcion']:
        if v.startswith('aceptada (T9R 6.ª, como '):
            v = 'aceptada (T9R 7.ª, como T9R 6.ª, ' + v[len('aceptada (T9R 6.ª, como '):]
        elif v.startswith('aceptada (T9R 6.ª)'):
            v = 'aceptada (T9R 7.ª, como T9R 6.ª)' + v[len('aceptada (T9R 6.ª)'):]
        elif v.startswith('rechazada (T9R 6.ª, E3)'):
            assert x['funcion'] == 'Player_DrawScope'
            v = ('aceptada (T9R 7.ª): P, con sus 98 llamadas (t9b\\modos\\modos_12_2 y _3) y la diferencia del port '
                 'apuntada; corrige E3 de T9R 6.ª')
        else:
            raise SystemExit((x['funcion'], v))
        if x['excepcion'].startswith('sin ejecutar'):
            v += '; T9R 7.ª: sigue sin llamadas en las 299 coberturas LEVEL2P de oraculo_moh'
        if x['funcion'] in MUESTRA:
            v += '; ' + MUESTRA[x['funcion']]
    else:
        v = ''
    if v != x['revision_excepcion'] or x['revisada_por']:
        n += 1
    x['revision_excepcion'] = v
    x['revisada_por'] = ''
for f in MUESTRA:
    assert any(x['funcion'] == f and x['tanda'] == 'T9' and x['excepcion'] for x in rows), f
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('funciones.csv:', n, 'filas T9 cambian')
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
