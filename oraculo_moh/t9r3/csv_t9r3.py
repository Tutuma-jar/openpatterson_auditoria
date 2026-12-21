# csv_t9r3.py: rellena revisada_por y revision_excepcion de las filas T9 (3.ª T9R, SE REHACE) y el veredicto de T9 en
# tandas.csv. Copias de antes: t9r3\funciones_antes_t9r3.csv y tandas_antes_t9r3.csv.
import csv, sys, io
rev = sys.argv[1]
fp = rev + r'\funciones.csv'
raw = open(fp, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw)))
campos = list(rows[0].keys())
RECH = {
 'Powerup_OnTouchAchilles': 'rechazada (T9R 3.ª, E2): no es «sin ejecutar»: en mata2_12_5 (y sus copias vuelta_12_5a/b/c), paso 1546, el vivo lo coge (OnTouchAchilles=2, Powerup_Grant, Powerup_Announce y Powerup_Taken en el .llamadas.txt), y no hay vectores de la función para compararlo',
 'Powerup_OnTouchBlink': 'rechazada (T9R 3.ª, E2): no es «sin ejecutar»: en muere1_12_2, paso 1597, el vivo lo coge (OnTouchBlink=2, Powerup_Grant, Powerup_Announce y Powerup_Taken en el .llamadas.txt), y no hay vectores de la función para compararlo',
 'Powerup_InitAchilles': 'rechazada (T9R 3.ª, E2): no es «sin ejecutar»: se llama en mata2_12_5 y vuelta_12_5a/b/c (paso 1546), hay vectores (Powerup_InitAchilles.txt) y t9_level2p::powerup_init_potenciadores ya los compara',
 'Powerup_InitBlink': 'rechazada (T9R 3.ª, E2): no es «sin ejecutar»: se llama en muere1_12_2 (paso 1597), hay vectores (Powerup_InitBlink.txt) y t9_level2p::powerup_init_potenciadores ya los compara',
}
ESP = {
 'Player_UpdateDead': 'aceptada (T9R 3.ª): leído player.c:226-245 y 604-697; la raíz (player.c:676-695) y la máscara 0xF0FF (:229-231) siguen al C y tienen prueba (mutaciones raz, rzl, rzs, ry0, r12, rnu, rfr, ml2, mr2, ml3, x03 fallan); lo que queda, la guiñada del cuerpo, es consecuencia de la divergencia aceptada «El cuerpo del jugador no gira hacia la mira» (PlayerBody_Update, sin equivalente)',
 'Obj_ClearPartsTouched': 'aceptada (T9R 3.ª): leído obj_collide.c:826-835, 1306-1315 y 649-651: en LEVEL2P las piezas del jugador son las de body.def->parts, colocadas con la pose del cuerpo vivo (PlayerBody_Update, excepción aceptada); el port solo tiene las del arma, declarado en «Las balas dan en las piezas del arma»',
}
ESP['PlayerBody_UpdateDead'] = ESP['Player_UpdateDead']
n = 0
for x in rows:
    if x['tanda'] != 'T9':
        continue
    antes = (x['revisada_por'], x['revision_excepcion'])
    x['revisada_por'] = ''
    f, e, prev = x['funcion'], x['excepcion'], x['revision_excepcion']
    if not e:
        x['revision_excepcion'] = ''
    elif f in RECH:
        x['revision_excepcion'] = RECH[f]
    elif f in ESP:
        x['revision_excepcion'] = ESP[f]
    elif e.startswith('sin ejecutar'):
        x['revision_excepcion'] = 'aceptada (T9R 3.ª): 0 llamadas, también como asm_, en las 44 coberturas y los 45 .llamadas.txt de vectores_t9 (t9r3\\sin_ejecutar.py)'
    else:
        resto = prev.split(':', 1)[1].strip() if ':' in prev else 'leído el decomp, el motivo se sostiene'
        x['revision_excepcion'] = 'aceptada (T9R 3.ª, como T9R 2.ª): ' + resto
    n += antes != (x['revisada_por'], x['revision_excepcion'])
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(rows)
open(fp, 'w', encoding='utf-8', newline='').write(out.getvalue())
tp = rev + r'\tandas.csv'
traw = open(tp, encoding='utf-8', newline='').read()
tnl = '\r\n' if '\r\n' in traw else '\n'
tr = list(csv.DictReader(io.StringIO(traw)))
for x in tr:
    if x['tanda'] == 'T9':
        x['veredicto'] = 'SE REHACE'; x['informe_revision'] = 'T9R.md'
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=list(tr[0].keys()), lineterminator=tnl)
w.writeheader(); w.writerows(tr)
open(tp, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(n, 'filas T9 cambiadas')
