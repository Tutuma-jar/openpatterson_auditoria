# act.py (t9g, sexto REHAZ de T9): las filas T9 de funciones.csv que cambian en esta ronda, y el veredicto de T9 de
# tandas.csv vacío. Las copias de antes: funciones_antes.csv y tandas_antes.csv. No toca revision_excepcion ni
# revisada_por. Parte siempre de funciones_antes.csv (se puede correr varias veces). Uso: python act.py
import csv
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
REV = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
T = 'tools/oraculo/tests/'


def mas(viejo, nuevo, sep='; '):
    return nuevo if not viejo else viejo + sep + nuevo


def sin_comparar(notas):
    """Quita la frase «Sin comparar (corre en el nativo; mutación que vive en T9.md): …» de las notas."""
    return re.sub(r'\s*Sin comparar \(corre en el nativo; mutaci[oó]n que vive en T9\.md\):.*$', '', notas).strip()


# función -> cambios. Valor str: sustituye; ('+', s): añade a lo que hay; ('-',): quita la nota «Sin comparar».
CAMBIOS = {
    # E1
    'Projectile_Create': dict(
        prueba=('+', T + 't9_partida.rs::projectile_create_retroceso (el retroceso WEAPON_PULL_BACK que pone el port, '
                     'con la escala del modelo del cohete, frente a la posición del nativo: los 7 cohetes, exactos); '
                     + T + 't9_partida.rs::projectile_create_a_la_mira (alt y noCollide frente al modo de control: '
                     '2498 llamadas)'),
        commit=('+', 'd23a5e0; 20e8da9'),
        notas=('-',)),
    'Player_Fire': dict(
        prueba=('+', T + 't9_partida.rs::projectile_create_a_la_mira (sim::proyectil::a_la_mira, el disparo a la mira '
                     'de los modos de tiro libre, frente a alt y noCollide de cada Projectile_Create: 2498 llamadas)'),
        commit=('+', '20e8da9'),
        notas=('-',)),
    'Player_ThrowGrenade': dict(
        resultado='arreglado',
        prueba=('+', T + 't9_partida.rs::player_throw_grenade_colocar (sim::proyectil::colocar_granada frente a pos y '
                     'prevPos de la granada: 15 granadas exactas, 2 bajo el suelo; vel.y solo si la subida limita, '
                     'porque la velocidad entera es la física simplificada declarada; azar_12_2 llamada 139, paso '
                     '3199, falla sin 4f999da)'),
        commit=('+', '4f999da; 20e8da9; d8acdfc'),
        notas='El port trazaba el rayo de la mano hacia atrás y World_TraceLine va del punto de atrás a la mano '
              '(4f999da; azar_12_2 paso 3199 da en un triángulo que mira hacia atrás). Sin datos: la vuelta al punto '
              'de atrás si hay alguien entre medias (0 de 15 granadas).'),
    'PlayerBody_UpdateDead': dict(
        prueba=('+', T + 't9_partida.rs::player_body_update_dead_caida (la muestra de la caída, '
                     'sim::jugador::muestra_caida con la semilla del nativo, frente a la voz que suena: caida_12_2_1647, '
                     '_1418, _1684 y caida_12_5_1607, las dos muestras)'),
        commit=('+', '20e8da9'),
        notas=('-',)),
    'Player_NewLife': dict(
        prueba=('+', 'por sim::Mundo::volver, el camino de la partida (también el punto de salida)'),
        commit=('+', 'f96255b; 20e8da9'),
        notas=('-',)),
    'Player_Respawn': dict(
        prueba=('+', 'por sim::Mundo::volver: los potenciadores (3 vueltas que los cambian), la burla del rival y el '
                     'punto de salida'),
        commit=('+', 'f96255b; 20e8da9'),
        notas=('-',)),
    'Player_UpdateDead': dict(
        prueba=('+', T + 't9_partida.rs::player_respawn (PL_CAN_TAUNT del rival antes y después del Player_UpdateDead '
                     'que pide la vida nueva, frente al que deja sim::Mundo::volver: 10 que se la quitan)'),
        commit=('+', '20e8da9'),
        notas=('-',)),
    'ObjDef_InitFromTSP': dict(
        prueba=('+', 'también los hijos de cada nodo del árbol frente a la mem de la llamada (32461 hijos)'),
        commit=('+', '20e8da9'),
        notas='Sin dato del nativo: numFaces de las hojas (el nativo no lo escribe; lo compara '
              'crates/assets/tests/disco.rs).'),
    'PlayerAxisWithFlag': dict(
        prueba=('+', 'también el stick de andar como cabeceo, con sim::jugador::cabeceo_con_andar: si no se lee, *v '
                     'queda a 0 (26 llamadas con el stick a tope sin leerlo)'),
        commit=('+', '5545dcf'),
        notas='El respaldo al stick de andar (AXIS_WALK) es sim::jugador::cabeceo_con_andar.'),
    'Player_HolsterWeapon': dict(
        prueba=('+', 'también la voz de guardar (sim::mundo::sonidos_guardar_recargar) frente a la que hace sonar en '
                     'g_Voices, la del bit que enciende en g_KeyOnMask: 145 llamadas, 126 con la muestra escrita'),
        commit=('+', 'f96255b; 5545dcf'),
        notas=('-',)),
    'Player_Update': dict(
        prueba=('+', T + 't9_partida.rs::player_update_retroceso_y_carga (Armas::retroceder y Armas::gatillo_granada '
                     'paso a paso frente a recoil, recoilAdd, throwCharge, fireHeld, fireWait y throwTimer: 14513 '
                     'pasos con retroceso, 795 con la carga subiendo); ' + T + 't9_partida.rs::player_update_empujon '
                     '(Jugador::empujon: knockFrames y la posición, 8 empujones, 1847 pasos de pie y 4 agachado, '
                     'empujon_12_2_553); ' + T + 't9_recogibles.rs::powerups_update (los potenciadores al final del '
                     'paso por sim::Mundo::cerrar_paso_jugador); ' + T + 't9_level2p.rs::partida_dos_jugadores (el zum '
                     'y PL_SCOPE de cada paso: 98 pasos con la mira, modos_12_2 y modos_12_3; la meta del zum, zoomGoal, '
                     'en 1003 pasos de los jugadores.txt de modos_12_1..5)'),
        commit=('+', 'f96255b; 20e8da9; 911e2e7; dd4766a; 1b01b4d'),
        notas=('-',)),
    'LoadExtraObjDefs': dict(notas=('-',)),
    'PlayerAxisWith': dict(
        equivalente_port='crates/sim/src/jugador.rs:215 (leer); crates/sim/src/jugador.rs:1363 (cabeceo_del_andar: el '
                         'stick de andar como cabeceo)',
        prueba=('+', 'también el stick de andar como cabeceo: el signo de Jugador::cabeceo_del_andar frente a *v cuando '
                     'el original lo lee (level2p_12_1 paso 308; la magnitud es la curva del mando, divergencia '
                     'declarada)'),
        commit=('+', 'c240df3; 77622b4'),
        notas=''),
    'PlayerAxis': dict(
        equivalente_port='crates/sim/src/jugador.rs:215 (leer); crates/sim/src/jugador.rs:222 (lectura)',
        prueba=('+', 'con stick, el signo de EjeDigital::lectura frente a *v cuando el original no da 0 (fuera de la '
                     'zona muerta de la curva del mando, divergencia declarada: 4 de 19 llamadas con stick)'),
        commit=('+', '432f471; e4d6724')),
    # E2
    'Player_UpdateAim': dict(
        prueba=('+', 'también PL_ON_ENEMY con el zum de la mira por encima de 0x190 (no cambia: 98 pasos con zum)'),
        commit=('+', '911e2e7')),
    'Player_SelectWeapon': dict(
        prueba=('+', 'player_select_weapon compara además lo que deja la llamada: vars[16] (PVAR_EMPTY), vars[17], '
                     'zoom, weapon, fireDelay, switching y PL_SCOPE, PL_SMOOTH_ZOOM y PL_AIMING (547 llamadas, 4 que '
                     'salen de la mira, 415 con el cargador vacío)'),
        commit=('+', '911e2e7')),
    'Player_OnTouch': dict(
        prueba=('+', 'los muertos no chocan (sim::jugador::Jugador::choca; 8 o más llamadas con un muerto); el empuje '
                     'por encima del tope en toque_12_4_6665 (pasos 6660-6670 de pot_12_4)'),
        ejecucion=('+', 'toque_12_4_6665 (empuje por encima del tope en los pasos 6665-6667); toque_12_2_1663 y '
                        'toque_12_2_4657 (pasos 1658-1670 y 4655-4715 de mata2_12_2, con un muerto: 80 llamadas)'),
        commit=('+', 'f96255b; 5545dcf'),
        notas=('+', 'Sin dato del nativo: que un muerto no choque solo cuenta cuando resuelve el jugador 1 con el 2 '
                    'muerto, y en esas llamadas (toque_12_2_4657) están a 307 o más por inl_ApproxLen2, con el '
                    'umbral en 300; lo compara crates/sim/src/objetos.rs::tests::un_jugador_muerto_no_aparta.')),
    'inl_MinOf': dict(
        ejecucion=('+', 'toque_12_4_6665 (a > b en los pasos 6665-6667)'),
        prueba=('+', 'con a > b (el tope del empuje, 0x320000) en toque_12_4_6665')),
    # E3
    'Player_DrawScope': dict(
        ejecucion='modos_12_2: 52 llamadas, primera en el paso 57 (98 en 2 corridas de t9b\\modos, con la mira '
                  'telescópica); modos_12_3: 46, primera en el paso 60',
        excepcion='P: lo que dibuja no se compara: el port no tiene OT ni pantalla partida (cada jugador ve su vista '
                  'entera en su equipo, docs/divergencias.md) y el comparador P solo compara los sonidos pedidos '
                  '(informes/N3.md); el port no dibuja los dos rectángulos ni la cruz central de media pantalla',
        notas='El port no dibuja los dos rectángulos ni la cruz central de media pantalla (crates/app/src/hud.rs, '
              'mascara_mira, solo la máscara de la mira).'),
}

filas = list(csv.DictReader(open(os.path.join(AQUI, 'funciones_antes.csv'), encoding='utf-8', newline='')))
campos = list(filas[0].keys())
hechas = set()
for f in filas:
    if f['tanda'] != 'T9' or f['funcion'] not in CAMBIOS:
        continue
    for col, v in CAMBIOS[f['funcion']].items():
        if isinstance(v, tuple) and v[0] == '+':
            f[col] = mas(f[col], v[1])
        elif isinstance(v, tuple) and v[0] == '-':
            f[col] = sin_comparar(f[col])
        else:
            f[col] = v
    hechas.add(f['funcion'])
faltan = set(CAMBIOS) - hechas
assert not faltan, faltan
for f in filas:
    if f['tanda'] == 'T9' and 'Sin comparar' in f['notas']:
        print('QUEDA «Sin comparar»:', f['funcion'], f['notas'])
with open(os.path.join(REV, 'funciones.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=campos, lineterminator='\n')
    w.writeheader()
    w.writerows(filas)

t = list(csv.DictReader(open(os.path.join(AQUI, 'tandas_antes.csv'), encoding='utf-8', newline='')))
for x in t:
    if x['tanda'] == 'T9':
        x['veredicto'] = ''
with open(os.path.join(REV, 'tandas.csv'), 'w', encoding='utf-8', newline='') as o:
    w = csv.DictWriter(o, fieldnames=list(t[0].keys()), lineterminator='\n')
    w.writeheader()
    w.writerows(t)
print(len(hechas), 'filas de T9 cambiadas')
