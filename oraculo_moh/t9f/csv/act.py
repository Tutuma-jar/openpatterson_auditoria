# act.py (t9f, quinto REHAZ de T9): las filas T9 de funciones.csv que cambian en esta ronda, y el veredicto de T9 de
# tandas.csv vacío. Las copias de antes: funciones_antes.csv y tandas_antes.csv. No toca revision_excepcion ni
# revisada_por. Uso: python act.py
import csv

REV = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
T = 'tools/oraculo/tests/'

def mas(viejo, nuevo, sep='; '):
    return nuevo if not viejo else viejo + sep + nuevo

# función -> cambios. Valor str: sustituye; ('+', s): añade a lo que hay.
CAMBIOS = {
    # E1
    'Powerups_Pause': dict(
        ejecucion=('+', 'con un potenciador que corre, pausa_12_5_2075 (pasos 2068-2082 de pila_12_5): en el 2075 muere '
                        'el jugador con FORCE a 1039 y queda en −1038'),
        prueba=T + 't9_partida.rs::powerups_pause (exige un potenciador que corre pausado: 49 llamadas, 1 que pausa); '
               + T + 't9_partida.rs::player_start_death (la pausa de los del rival al morir)',
        commit='3decb88; dc3785a; 48d322c'),
    # E2
    'Powerup_OnTouchDamageDown': dict(
        ejecucion='toma_12_2_633 (pasos 625-641 de pila_12_2): 2 llamadas en el paso 633, una con el que lo toca muerto '
                  'y una que lo coge',
        resultado='igual', excepcion='',
        prueba=T + 't9_recogibles.rs::powerup_on_touch_damage_down (exige que se coja en toma_12_2_633)',
        commit='3decb88; 261f4cc'),
    'Powerup_InitDamageDown': dict(
        ejecucion='toma_12_2_633 (pasos 625-641 de pila_12_2): 1 llamada en el paso 633',
        resultado='igual', excepcion='',
        prueba=T + 't9_level2p.rs::powerup_init_potenciadores',
        commit='3decb88'),
    # Nuevas con llamadas al volver a cruzar las coberturas (t9f/cob)
    'Powerup_OnTouchAir': dict(
        ejecucion='aire_12_5_2849 (pasos 2840-2860 de pila_12_5s7, corrida del piloto de t9f/cob): 2 llamadas en el paso '
                  '2849, una con el que lo toca muerto y una que lo coge',
        resultado='igual', excepcion='',
        prueba=T + 't9_recogibles.rs::powerup_on_touch_air (exige que se coja en aire_12_5_2849)',
        commit='261f4cc'),
    'Powerup_InitAir': dict(
        ejecucion='aire_12_5_2849 (pasos 2840-2860 de pila_12_5s7): 1 llamada en el paso 2849',
        resultado='igual', excepcion='',
        prueba=T + 't9_level2p.rs::powerup_init_potenciadores'),
    # E3
    'Powerups_Update': dict(
        prueba=('+', T + 't9_recogibles.rs::powerups_update también compara lo que deshace Powerup_Expire (los mandos y '
                     'g_PushDir) y exige que vuelvan los mandos: 2 llamadas, el REVERSE de expira_12_2_1891 y el RANDOM '
                     'de expira_12_5_2729'),
        commit=('+', '166dbf1')),
    'Powerup_Expire': dict(
        prueba=('+', T + 't9_recogibles.rs::powerups_update (los mandos y g_PushDir después de quitarlo)'),
        commit=('+', '166dbf1')),
    # Barrido de ramas
    'Powerup_Grant': dict(
        prueba=('+', 'los mandos de REVERSE y RANDOM frente a los de CtlLoadSchemeAltered del nativo (1 y 2)'),
        commit=('+', '41f774d')),
    'Player_DropPowerup': dict(
        ejecucion=('+', 'suelta_12_5_3528, paso 3528'),
        prueba=('+', 'la munición de las cuatro armas en el DropCtl (15 palabras comparadas)'),
        commit=('+', '0e3a9d6')),
    'Player_StartDeath': dict(
        ejecucion=('+', 'con un rival con potenciadores, pausa_12_5_2075, paso 2075'),
        prueba=('+', 'la pausa de los potenciadores del rival (Powerups_Pause en el mismo paso: 1 de 49)'),
        commit=('+', '48d322c')),
    'Player_Reset': dict(
        ejecucion=('+', 'vuelta_12_2_1291'),
        prueba=('+', 'la vuelta de los potenciadores del rival (Powerups_Resume en el mismo paso: 9 de 233)'),
        commit=('+', '48d322c')),
    'Powerup_UpdateHidden': dict(
        ejecucion=('+', 'con recogibles que vuelven, oculto_12_3_1650 y oculto_12_1_1670'),
        prueba=('+', 'exige recogibles que reaparecen (4)'),
        commit=('+', 'f088c7e')),
    'Powerup_OnTouchDrop': dict(
        ejecucion=('+', 'suelta_12_5_3528 (con el DropCtl tipado del nativo actual)'),
        commit=('+', 'f088c7e')),
    'Powerups_ShowList': dict(
        ejecucion=('+', 'pausa_12_5_2075 (un paso que cambia la lista dos veces)'),
        commit=('+', '3decb88')),
    'Player_UpdateDead': dict(
        commit=('+', '3decb88'),
        notas=('+', 'Con las ventanas de pasos (ventana.txt), la vuelta del nativo después de la ventana no se compara.',
               ' ')),
    'Player_Restart': dict(
        prueba=('+', 'al volver a la vida, también la salud, la ranura y ammo, ammoMax y clip de cada ranura'),
        commit=('+', 'f9826e2')),
    'Player_Init': dict(
        prueba=('+', 'también la altura de pie, crossX/crossY y crossRangeX/crossRangeY'),
        commit=('+', 'f9826e2')),
    'Obj_Hurt': dict(
        ejecucion=('+', 'herida_12_2_943 (el herido lleva DAMAGE_DOWN)'),
        prueba=('+', T + 't9_partida.rs::player_on_damage_herida (la baja de los golpes que matan por el camino del '
                     'daño del port, con el dueño del proyectil o de la explosión, frente al Player_AddKills de Obj_Hurt: '
                     '27, 9 propias)'),
        commit='e01bab7; abda022',
        notas=('+', 'Los potenciadores de daño del causante (DAMAGE_UP, DAMAGE_DOWN) no salen en ningún dato: en '
                    'herida_12_2_943 los lleva el herido. e01bab7 corrige la prueba, que leía el ctl de un proyectil '
                    'como si fuera el del jugador.', ' ')),
    'inl_ResetPlayer': dict(
        ejecucion=('+', 'con cabeceo, reinicio_12_1_2524'),
        prueba=('+', 'exige una con el jugador cabeceando (1)'),
        commit='e01bab7'),
    'Player_AimCamera': dict(
        ejecucion=('+', 'con cabeceo, mirada_12_1_210'),
        prueba=('+', 'exige cabeceos distintos de 0 (22 distintos)'),
        commit='e01bab7'),
    'Player_Fire': dict(
        ejecucion=('+', 'con el bazuca, bazuca_12_3_1432'),
        prueba=('+', 'exige disparos de otra ranura que la pistola (ranuras 0 y 2)'),
        commit='e01bab7'),
    'PlayerScaleAim': dict(
        ejecucion=('+', 'con PL_ENEMY_FAR, lejos_12_3_6219'),
        prueba=('+', 'exige el enemigo lejos bajo la mira (18)'),
        commit='8ffbc0b'),
    'PlayerAxisWith': dict(
        ejecucion=('+', 'con el cabeceo digital, cabeceo_12_1_201 (todas las llamadas de los pasos 201-240)'),
        prueba=('+', 'exige valores distintos de 0 (39)'),
        commit='8ffbc0b'),
    'Player_UseWeapon': dict(
        ejecucion=('+', 'con la granada, granada_12_2_186; con el bazuca, bazuca_12_3_1432'),
        prueba=('+', 'exige la granada en la mano (15)'),
        commit='8ffbc0b'),
    'LoadExtraObjDefs': dict(
        prueba=('+', 'también las ObjDef que añade cada uno (g_NumExtraObjDefs antes y después) frente a las del .BSD '
                     'que lee el port'),
        commit='ef88695'),
    'Player_SetStanding': dict(
        prueba=('+', 'también PL_CROUCHED y PL_PITCH_LOCK quitados'),
        commit='20dde6d'),
    'Player_SetCrouching': dict(
        prueba=('+', 'también PL_CROUCHED'),
        commit=('+', '20dde6d')),
    'Match_CharacterName': dict(
        prueba=('+', 'con game::nivel::nombre_personaje, el que usa la aplicación al cargar la partida'),
        commit='4a34c5d',
        notas='La elección del nombre pasó de app a game::nivel::nombre_personaje (4a34c5d) para que la prueba corra '
              'la del port.'),
    'Match_ShowResults': dict(
        prueba=('+', 'también qué voces mete en la cola (banco y muestra de cada entrada de g_SoundQueue: 9)'),
        commit='abda022',
        notas=('+', 'Las 3 partidas con ganador las gana el jugador 2: la rama de ganar el 1 no sale.', ' ')),
    'Player_Control': dict(
        prueba=('+', T + 't9_level2p.rs::partida_dos_jugadores (también ctl.pitch en cada paso: 7094 pasos con cabeceo, '
                     'con el tope del borde y la vuelta al centro)'),
        commit=('+', '8ab5e77')),
    'PlayerPitchCenter': dict(
        prueba=('+', T + 't9_level2p.rs::partida_dos_jugadores (ctl.pitch paso a paso: la vuelta al centro con L3)'),
        commit='8ab5e77'),
    'Player_OnDamage': dict(
        prueba=('+', 'y por el camino del juego, en player_on_damage_herida, knockFrames de todos los golpes y, con el '
                     'otro jugador, el knock y la clase de su pieza (48 empujones)'),
        commit=('+', '08f82f8')),
    'Powerup_Announce': dict(
        ejecucion=('+', 'con dos en la lista, pausa_12_5_2075'),
        prueba=('+', 'exige el texto bajado por la lista ((num − 1) · 0xA: 1)'),
        commit='09b6094'),
    'SoundQueue_Update': dict(
        ejecucion=('+', 'con todas las llamadas de los pasos 1-200, locutor_12_2_25 (mata2_12_2, --vectores-repetidas): '
                        'las tres voces del anuncio del comienzo'),
        resultado='arreglado',
        prueba=('+', 'paso a paso en locutor_12_2_25 jugando la grabación: la cabeza, si espera y hasta cuándo, y las '
                     'voces que toca (200 pasos, 3 voces). Fallaba en el paso 51 antes de ae603ac'),
        commit='ae603ac',
        notas='El port daba por acabada la voz del locutor 3 pasos antes que el original, que espera a que '
              'Sound_Update vea la voz callada (sim::partida::FIN_DE_VOZ).'),
    'Player_CenterCrosshair': dict(
        notas='Trozo de mira_movil (CTL_FREE_AIM), con los centros y rangos de media pantalla de LEVEL2P (0x47, 0x3C, '
              '0x2B) cuando el jugador es de una partida a dos (mira_2p, rango_mira). No salen los topes del margen.'),
    'ResetLevelStats': dict(
        resultado='',
        excepcion='solo en vacío: en LEVEL2P nada suma estadísticas, así que sus 98 llamadas (en el arranque y en cada '
                  'Player_Restart) ponen a 0 lo que ya era 0 (0 de 14 guardadas cambian memoria); el port no las borra '
                  'al reaparecer y da lo mismo'),
    'Decals_Reset': dict(
        resultado='',
        excepcion='solo en vacío: corre una vez por corrida, en la carga, sin calcomanías todavía (0 de 14 guardadas '
                  'con alguna antes)'),
}

# Lo que corre en el nativo pero ninguna prueba compara: lo dicen las mutaciones que viven (tabla de T9.md).
SIN_COMPARAR = {
    'ObjDef_InitFromTSP': 'el árbol de nodos y las caras de cada hoja (akt1, akt2): solo se comparan la vuelta, numVerts '
                          'y numNormals',
    'PlayerAxisWith': 'el stick de andar como cabeceo (akw1): la prueba salta las llamadas con stick',
    'PlayerAxisWithFlag': 'el stick de andar como cabeceo (akw3): la prueba salta las llamadas con stick',
    'Player_Fire': 'a dónde apunta la bala en el modo 8 (ajn6)',
    'Player_HolsterWeapon': 'el sonido de enfundar en g_Voices (akh2)',
    'Player_ThrowGrenade': 'dónde se coloca la granada (ajm4, ajm5): solo se cuenta que salga',
    'Player_Update': 'la carga de la granada, throwCharge (ajc11)',
    'Projectile_Create': 'el retroceso WEAPON_PULL_BACK y el dueño del proyectil que crea el port (agj1, agj2)',
    'LoadExtraObjDefs': 'el índice de animación de las ObjDef añadidas (age1)',
    'PlayerBody_UpdateDead': 'cuál de los dos sonidos de la caída suena (ahb7)',
    'Player_NewLife': 'la elección del punto de salida por el camino de la partida (ahn2): la prueba da la del nativo',
    'Player_Respawn': 'el reinicio de los potenciadores por el camino de la partida (ahw1)',
    'Player_UpdateDead': 'que el otro pierda PL_CAN_TAUNT al pedir la vida nueva (ahu3)',
}

filas = list(csv.DictReader(open(REV + r'\funciones.csv', encoding='utf-8', newline='')))
cols = list(filas[0].keys())
hechas = set()
for f in filas:
    c = CAMBIOS.get(f['funcion'])
    if not c or f['tanda'] != 'T9':
        continue
    for k, v in c.items():
        if isinstance(v, tuple):
            f[k] = mas(f[k], v[1], v[2] if len(v) > 2 else '; ')
        else:
            f[k] = v
    hechas.add(f['funcion'])
assert hechas == set(CAMBIOS), set(CAMBIOS) - hechas
otras = set()
for f in filas:
    if f['tanda'] == 'T9' and f['funcion'] in SIN_COMPARAR:
        f['notas'] = mas(f['notas'], 'Sin comparar (corre en el nativo; mutación que vive en T9.md): '
                         + SIN_COMPARAR[f['funcion']] + '.', ' ')
        otras.add(f['funcion'])
assert otras == set(SIN_COMPARAR), set(SIN_COMPARAR) - otras
hechas |= otras
w = csv.DictWriter(open(REV + r'\funciones.csv', 'w', encoding='utf-8', newline=''), fieldnames=cols,
                   lineterminator='\n')
w.writeheader()
w.writerows(filas)
print(len(hechas), 'filas cambiadas')

t = list(csv.DictReader(open(REV + r'\tandas.csv', encoding='utf-8', newline='')))
for x in t:
    if x['tanda'] == 'T9':
        x['veredicto'] = ''
w = csv.DictWriter(open(REV + r'\tandas.csv', 'w', encoding='utf-8', newline=''), fieldnames=list(t[0].keys()),
                   lineterminator='\n')
w.writeheader()
w.writerows(t)
print('tandas.csv: veredicto de T9 vacío')
