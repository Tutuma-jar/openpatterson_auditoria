# act.py: filas de T9 de funciones.csv que cambia el cuarto REHAZ (t9e), y el veredicto de T9 en tandas.csv (vacío).
# Guarda antes copias en funciones_antes.csv y tandas_antes.csv.
import csv, io, shutil
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
F = R + r'\funciones.csv'; T = R + r'\tandas.csv'
D = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9e\csv'
shutil.copy(F, D + r'\funciones_antes.csv'); shutil.copy(T, D + r'\tandas_antes.csv')
def leer(p):
    raw = open(p, 'rb').read()
    return list(csv.reader(io.StringIO(raw.decode('utf-8')))), ('\r\n' if b'\r\n' in raw else '\n')
def escribir(p, filas, nl):
    out = io.StringIO(); csv.writer(out, lineterminator=nl).writerows(filas)
    open(p, 'wb').write(out.getvalue().encode('utf-8'))
filas, nl = leer(F)
c = {k: i for i, k in enumerate(filas[0])}
def fila(nombre):
    r = [f for f in filas[1:] if f[c['funcion']] == nombre and f[c['tanda']] == 'T9']
    assert len(r) == 1, nombre
    return r[0]
def suma_commit(nombre, *cs):
    f = fila(nombre); v = f[c['commit']]
    f[c['commit']] = '; '.join([x for x in [v] + list(cs) if x])
REC = 'tools/oraculo/tests/t9_recogibles.rs::'
f = fila('Powerups_Update')
f[c['ejecucion']] += ('; con potenciadores en la lista, expira_12_2_1292, expira_12_2_1891, expira_12_5_2729 y '
                      'expira_12_5_3167 (los pasos de alrededor de cada vez que se quita uno, de las corridas de piloto '
                      'pila_12_2 y pila_12_5): 34 llamadas con lista, 27 con alguno que corre')
f[c['prueba']] = (REC + 'powerups_update (exige llamadas que descuentan, alguna en que uno llega a 0 y se quita, alguna '
                  'con flag que quita uno que corre, la del Player_Reset de expira_12_2_1292 en el paso 1291, y alguna '
                  'con dos: 7868 llamadas, 27 que cuentan, 3 que llegan a 0, 1 con flag, 7 con dos); '
                  'crates/sim/src/partida.rs::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco (el último ocupa el hueco, '
                  'con tres: en el nativo nunca hay más de dos)')
suma_commit('Powerups_Update', 'b0f9e25', 'db6df94')
f = fila('Powerup_Expire')
f[c['ejecucion']] += '; y 4 más en expira_12_2_1292, expira_12_2_1891, expira_12_5_2729 y expira_12_5_3167 (10 en total)'
f = fila('Player_Reset')
f[c['notas']] += (' Con la lista con un potenciador que corre (el Player_Reset de expira_12_2_1292, paso 1291), que '
                  'Powerups_Update quita con flag.')
f = fila('Player_OnDamage')
viejo = ('player_on_damage_herida (hurtAccum, PL_HURT_HARD y la mitad entre dos llamadas: 2320 llamadas, 170 golpes, 90 '
         'fuertes, 152 mitades; y hitFrom: el golpe_desde que guarda el port, con lo que le pasa danar_jugador, '
         'sim::proyectil::golpe_desde, frente al del nativo en los 170 golpes: 54+4 de bala, 66 de explosión y 46 del '
         'otro jugador)')
assert viejo in f[c['prueba']]
f[c['prueba']] = f[c['prueba']].replace(viejo,
    'player_on_damage_herida (hurtAccum, PL_HURT_HARD y la mitad entre dos llamadas: 2320 llamadas, 170 golpes, 90 '
    'fuertes, 152 mitades; y hitFrom por el camino del juego: el proyectil, la explosión o el otro jugador de cada golpe '
    'le dan al jugador del port, sim::Mundo::proyectil_da_al_jugador, explosion_da_al_jugador y golpe_entre_jugadores '
    'hasta danar_jugador, y lo que guarda en golpe_desde se compara con el hitFrom del nativo en los 170 golpes: 54+4 de '
    'bala, 66 de explosión y 46 del otro jugador, 98 de ellos con prevPos distinto de pos)')
suma_commit('Player_OnDamage', 'fec9d66')
f = fila('Player_Control')
viejo = ('tools/oraculo/tests/t9_level2p.rs::partida_dos_jugadores (el girando del port en el modo 1 frente al spin.y del '
         'nativo: 48 pasos, 12 girando, 2 con el resto de una unidad que el port no lleva)')
assert viejo in f[c['prueba']]
f[c['prueba']] = f[c['prueba']].replace(viejo,
    'tools/oraculo/tests/t9_level2p.rs::partida_dos_jugadores (el girando del port frente al spin.y del nativo: en el '
    'modo 1, 96 pasos, 24 girando, 4 con el resto de una unidad que el port no lleva; en el modo 0, los 44 pasos con '
    'PL_ANIM_NO_AIM, 8 girando solo porque se mueve la mira, en mira0_12_2)')
suma_commit('Player_Control', '77ec0ca')
suma_commit('Player_UpdateAim', '77ec0ca')
escribir(F, filas, nl)
tf, tnl = leer(T)
ct = {k: i for i, k in enumerate(tf[0])}
r = [x for x in tf[1:] if x[ct['tanda']] == 'T9']
assert len(r) == 1
r[0][ct['veredicto']] = ''
escribir(T, tf, tnl)
print('ok')
