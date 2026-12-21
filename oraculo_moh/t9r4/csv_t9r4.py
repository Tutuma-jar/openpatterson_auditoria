# csv_t9r4.py: los cambios de la 4.ª T9R en funciones.csv (revision_excepcion de las filas T9; revisada_por vacía,
# porque la tanda se rehace) y en tandas.csv (veredicto de T9). Copias de antes: funciones_antes_t9r4.csv y
# tandas_antes_t9r4.csv.
import csv, io
A = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
MUESTRA = {
 'AnnounceMatchStart': 'muestra T9R 4.ª: el C son tres SoundQueue_Push con constantes (player.c:3485-3489) y el port encola las mismas tres voces (partida.rs:626-628); sound_queue_push compara la cola con los argumentos del nativo',
 'Level_Run': 'muestra T9R 4.ª: el bucle del nivel; cada paso lo compara partida_dos_jugadores',
 'PlayerBody_PickHurtAnim': 'muestra T9R 4.ª: solo elige ctl->bodyAnim (player.c:413-450), la animación del cuerpo visible que el port no tiene',
 'AnimCmd_Nop73': 'muestra T9R 4.ª: 0 llamadas en las 45 coberturas',
 'Sound_CalcVolume': 'muestra T9R 4.ª: volumen de un sonido, P',
 'Player_ShowScore': 'muestra T9R 4.ª: dibuja el marcador, P',
 'Ladder_Update': 'muestra T9R 4.ª: en LEVEL2P solo llama a inl_LadderCheck con los dos jugadores (builtin.c:71-74)',
 'Radar_InitFrame': 'muestra T9R 4.ª: solo prepara primitivas LINE_F2 (radar.c:9-40), P',
 'MuteVoices': 'muestra T9R 4.ª: 0 llamadas en las 45 coberturas',
 'ShutdownSystem': 'muestra T9R 4.ª: 0 llamadas en las 45 coberturas',
 'Frame_Wait': 'muestra T9R 4.ª: espera del fotograma, sin equivalente en wgpu',
 'inl_InitCullView': 'muestra T9R 4.ª: 0 llamadas en las 45 coberturas',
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
        v = v.replace('aceptada (T9R 3.ª, como T9R 2.ª)', 'aceptada (T9R 4.ª, como T9R 3.ª y 2.ª)', 1)
        v = v.replace('aceptada (T9R 3.ª)', 'aceptada (T9R 4.ª, como T9R 3.ª)', 1)
        assert v.startswith('aceptada (T9R 4.ª'), (x['funcion'], v)
        if x['excepcion'].startswith('sin ejecutar'):
            v += '; T9R 4.ª: sigue sin llamadas en las 45 coberturas de vectores_t9'
        if x['funcion'] in MUESTRA:
            v += '; ' + MUESTRA[x['funcion']]
    else:
        # Las cuatro filas de E2 de la 3.ª revisión ya no son excepción (pasan a «igual»).
        v = ''
    x['revision_excepcion'] = v
    x['revisada_por'] = ''
    if (x['revision_excepcion'], x['revisada_por']) != antes:
        cambios += 1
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
