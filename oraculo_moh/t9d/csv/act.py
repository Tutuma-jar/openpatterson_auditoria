# act.py: filas de T9 de funciones.csv que cambia el tercer REHAZ (t9d). Guarda antes una copia en funciones_antes.csv.
import csv, io, shutil
F = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
D = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9d\csv'
shutil.copy(F, D + r'\funciones_antes.csv')
raw = open(F, 'rb').read()
nl = '\r\n' if b'\r\n' in raw else '\n'
txt = raw.decode('utf-8')
filas = list(csv.reader(io.StringIO(txt)))
cab = filas[0]; c = {k: i for i, k in enumerate(cab)}
def fila(nombre):
    r = [f for f in filas[1:] if f[c['funcion']] == nombre and f[c['tanda']] == 'T9']
    assert len(r) == 1, nombre
    return r[0]
def pon(nombre, **kv):
    f = fila(nombre)
    for k, v in kv.items():
        f[c[k]] = v
def suma_commit(nombre, *cs):
    f = fila(nombre); v = f[c['commit']]
    f[c['commit']] = '; '.join([x for x in [v] + list(cs) if x])
REC = 'tools/oraculo/tests/t9_recogibles.rs::'
pon('Powerup_Update',
    ejecucion=fila('Powerup_Update')[c['ejecucion']] + '; con la vida contando, caduca_12_1_301 (pasos 1795-1806): de 10 a 0 y Powerup_Taken en el 1805',
    prueba=REC + 'powerup_update (exige vidas que cuentan y una que llega a 0 y esconde o borra el recogible: caduca_12_1_301)',
    commit='573da0b')
for fn, g, paso, prueba, cm in [
    ('Powerup_OnTouchAchilles', 'mata2_12_5', 1546, 'powerup_on_touch_achilles', 'd796993'),
    ('Powerup_OnTouchBlink', 'muere1_12_2', 1597, 'powerup_on_touch_blink', 'd796993')]:
    extra = ' (y en vuelta_12_5a/b/c, la misma entrada)' if g == 'mata2_12_5' else ''
    pon(fn, ejecucion=f'{g}: 2 llamadas en el paso {paso}{extra}; una aceptada (vuelve=1)',
        resultado='igual',
        prueba=REC + prueba + f' (cogido por el vivo en {g}, paso {paso}: la lista de potenciadores y su duración, la '
        'munición, el cargador, la ranura y el enfundado de los dos jugadores y a quién se anuncia)',
        commit=cm, excepcion='')
for fn, g, paso in [('Powerup_InitAchilles', 'mata2_12_5 (y vuelta_12_5a/b/c)', 1546), ('Powerup_InitBlink', 'muere1_12_2', 1597)]:
    pon(fn, ejecucion=f'{g}: 1 llamada, en el paso {paso}', resultado='igual',
        prueba='tools/oraculo/tests/t9_level2p.rs::powerup_init_potenciadores', excepcion='')
f = fila('Player_OnDamage')
f[c['prueba']] = f[c['prueba']].replace(
    'player_on_damage_herida (hurtAccum, PL_HURT_HARD y hitFrom en cada golpe, y la mitad entre dos llamadas: 2320 llamadas, 170 golpes, 90 fuertes, 152 mitades)',
    'player_on_damage_herida (hurtAccum, PL_HURT_HARD y la mitad entre dos llamadas: 2320 llamadas, 170 golpes, 90 fuertes, '
    '152 mitades; y hitFrom: el golpe_desde que guarda el port, con lo que le pasa danar_jugador, sim::proyectil::golpe_desde, '
    'frente al del nativo en los 170 golpes: 54+4 de bala, 66 de explosión y 46 del otro jugador)')
assert 'golpe_desde' in f[c['prueba']]
suma_commit('Player_OnDamage', '2d14da7')
f = fila('Player_Control')
f[c['prueba']] += ('; tools/oraculo/tests/t9_level2p.rs::partida_dos_jugadores (el girando del port en el modo 1 frente al '
                   'spin.y del nativo: 48 pasos, 12 girando, 2 con el resto de una unidad que el port no lleva)')
suma_commit('Player_Control', '63ee0eb', '56ce18c')
suma_commit('Player_UpdateAim', '63ee0eb')
f = fila('Obj_UpdateBounds')
f[c['notas']] += ('. En LEVEL2P coloca además las piezas del cuerpo (obj_collide.c:1306-1315), que el port no tiene: '
                  'divergencia declarada «Las balas dan en las piezas del arma»')
out = io.StringIO()
w = csv.writer(out, lineterminator=nl)
w.writerows(filas)
open(F, 'wb').write(out.getvalue().encode('utf-8'))
print('ok')
