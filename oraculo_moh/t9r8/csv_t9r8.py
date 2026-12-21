# csv_t9r8.py (T9R 8.ª): revisada_por vacía en las filas T9 (la tanda se rehace); revision_excepcion de las 117 con
# excepción, con la lectura de esta revisión en las 12 de la muestra; tandas.csv: T9 = SE REHACE.
import csv, io
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
MUESTRA = {
 'Frame_DrawView2': 'sin equivalente: la pantalla partida no existe en el port (divergencia declarada, Red)',
 'InitNewLife': 'una llamada es la RAM entera; lo que deja lo comparan decals_reset, reset_level_stats, player_new_life y partida_dos_jugadores',
 'Powerup_ShowRefused': '0 llamadas en las 182 coberturas LEVEL2P de oraculo_moh',
 'SolidProp_Update': '0 llamadas en las 182 coberturas LEVEL2P (las 1795 de oraculo_moh son de LEVEL)',
 'Player_ClimbLadder': 'su entrada es el eje de andar con su aceleración, que la llamada no trae; los ejes y la subida se comparan aparte',
 'PlayerBody_LocalMotion': 'sin equivalente: el cuerpo visible no se anima (divergencia declarada)',
 'DrawCtx_SetEnvs': 'sin equivalente: la pantalla partida no existe en el port',
 'Player_UpdateMounted': '0 llamadas en las 182 coberturas LEVEL2P; sin armas fijas en LEVEL2P',
 'Obj_TickOffscreen': 'sin equivalente: nada se borra fuera de la vista (divergencia declarada)',
 'Obj_InitDefaults': 'sin equivalente: el port crea las entidades con Default',
 'inl_TriVisible': 'P: dibujo (cribado de triángulos), sin comparador',
 'Player_Draw': 'P: dibujo, el cuerpo del otro es el modelo sin animar (divergencia declarada)',
}
p = R + r'\funciones.csv'
txt = open(p, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
campos = list(filas[0].keys())
n = m = 0
for f in filas:
    if f['tanda'] != 'T9':
        continue
    f['revisada_por'] = ''
    if not f['excepcion']:
        continue
    r = f['revision_excepcion']
    if r.startswith('aceptada (T9R 7.ª'):
        r = 'aceptada (T9R 8.ª, como T9R 7.ª' + r[len('aceptada (T9R 7.ª'):]
        n += 1
    if f['funcion'] in MUESTRA:
        r = r.replace('aceptada (T9R 8.ª, como', 'aceptada (T9R 8.ª, muestra: ' + MUESTRA[f['funcion']] + '; como', 1)
        m += 1
    f['revision_excepcion'] = r
crlf = '\r\n' in txt
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if crlf else '\n')
w.writeheader(); w.writerows(filas)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
t = R + r'\tandas.csv'
s = open(t, encoding='utf-8', newline='').read()
s2 = s.replace('T9,M08 M09,T9.md,T9R.md,,', 'T9,M08 M09,T9.md,T9R.md,SE REHACE,', 1)
assert s2 != s
open(t, 'w', encoding='utf-8', newline='').write(s2)
print('revision_excepcion al día:', n, '; con lectura de la muestra:', m)
