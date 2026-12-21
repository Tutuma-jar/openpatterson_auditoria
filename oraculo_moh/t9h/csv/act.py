# act.py (t9h, séptimo REHAZ de T9): las filas T9 de funciones.csv que cambian en esta ronda, y el veredicto de T9 de
# tandas.csv vacío. Las copias de antes: funciones_antes.csv y tandas_antes.csv. No toca revision_excepcion ni
# revisada_por. Parte siempre de funciones_antes.csv (se puede correr varias veces). Uso: python act.py
import csv
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
REV = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
T = 'tools/oraculo/tests/'
VOZ = ('campo a campo con la voz que escribe el nativo en g_Voices (snd, bank, baseVolume, volRand, pitch, pitchRand, '
       'loop, range, flags y el emisor obj, los que trae la memoria)')


def mas(viejo, nuevo, sep='; '):
    return nuevo if not viejo else viejo + sep + nuevo


def anuncio(n):
    return dict(prueba=('+', f'{T}t9_recogibles.rs: la voz del anuncio anidado ({n}), {VOZ}'), commit=('+', '0d63eff'))


CAMBIOS = {
    # E1
    'Player_OnTouch': dict(
        prueba=('+', 'la pareja con el jugador 0 muerto (OBJ_DEAD, onTouch NULL por player.c:286): resuelve el '
                     'jugador 1 con el 0 muerto y el port no los separa (muerte 2 en choques); 24 llamadas, 19 a '
                     'menos de 300 (toque_12_2_1663 pasos 1660-1670 y pausa_12_5_2075 pasos 2075-2082), y las 1475 '
                     'con otros objetos (vuelve 0 y move sin cambiar)'),
        commit=('+', '8a4f32e'),
        notas=lambda n: re.sub(r'\s*;?\s*Sin dato del nativo:.*$', '', n).strip()),
    # E2
    'Player_HolsterWeapon': dict(
        prueba=('+', f'{T}t9_jugador.rs::player_holster_weapon: la voz entera, {VOZ}: 145 llamadas (baseVolume en 75, '
                     'obj en 142)'),
        commit=('+', '8a4f32e; f82293d')),
    # Barrido de voces y la tabla de armas de LEVEL2P
    'Player_Fire': dict(
        resultado='arreglado',
        prueba=('+', f'{T}t9_partida.rs::player_fire: la voz del disparo (sim::proyectil::sonido_de_disparo), {VOZ}: '
                     '81 voces; el casquillo (DelayedSound_Create) frente a g_NumDelayedSounds: si el nativo lo suelta, el '
                     'port puede (sim::proyectil::casquillo_al_disparar): 44 sueltos y 37 sin soltar; la tirada no, por la '
                     'divergencia declarada «Dos generadores aleatorios»'),
        commit=('+', '5d95517; f82293d; 9ab5835; cc0cb09; 7322275'),
        notas='El port tomaba las armas de la partida de la tabla g_Weapons de LEVEL.BIN (0x80093640) y LEVEL2P tiene '
              'la suya (0x8008F920, symbols.level2p.txt:375), con otros fireSnd/fireBank, reloadSnd/reloadBank y '
              'damage en las armas 2-6 y 8-12 (5d95517; la Colt sonaba snd 0 del banco del modelo en vez de snd 2 '
              'del banco 2: cambio_12_2 llamada 123, paso 62).'),
    'Powerup_OnTouchAmmo': dict(
        resultado='arreglado',
        prueba=('+', f'la recarga de Player_AddAmmo y el anuncio, {VOZ}: 302 voces, sin tolerancia'),
        commit=('+', '5d95517; 0d63eff'),
        notas='La recarga de las armas de tipo 8 y 6 sonaba snd 1 del banco del modelo en vez de snd 11/3 del banco 2: '
              'el port tomaba la tabla g_Weapons de LEVEL.BIN y no la de LEVEL2P (5d95517; apuntar_level2p_12_1 '
              'llamada 1, paso 811).'),
    'Player_OnDamage': dict(
        prueba=('+', f'{T}t9_partida.rs::player_on_damage_voces: el quejido y el golpe por el camino del juego, {VOZ}: '
                     '227 voces (la muestra de la segunda no, por la divergencia declarada «Dos generadores aleatorios»)'),
        commit=('+', '530cb4c; 9ab5835'),
        notas=('+', 'El quejido de LEVEL2P es Sound_Play(ctl->pad + 4, (rand() * 3) >> 15, self, 0x10000, 0, 0x8000, '
                    '0x1999) (player.c:2103); el port tocaba el de la campaña, que no suena en la partida (530cb4c; '
                    'azar_12_1 llamada 129, paso 2503).')),
    'SoundQueue_Update': dict(
        prueba=('+', f'las 3 voces del anuncio en Mundo::sonidos, {VOZ}'),
        commit=('+', 'ea05e69; 9ab5835'),
        notas=('+', 'Las voces del locutor no llegaban a Mundo::sonidos: paso_sonidos las limpiaba justo después de '
                    'partida_antes (ea05e69).')),
    'Player_ThrowGrenade': dict(
        prueba=('+', f'{T}t9_partida.rs::player_throw_grenade_voz: la voz de la granada, {VOZ}: 15 voces'),
        commit=('+', 'f82293d; 9ab5835')),
    'Player_StartDeath': dict(
        prueba=('+', f'el grito y SND0_AIR de empezar_muerte, {VOZ}: 49 voces'), commit=('+', '9ab5835')),
    'PlayerBody_UpdateDead': dict(
        prueba=('+', f'paso_cuerpo con el cuerpo de la llamada y la semilla de antes, {VOZ}: 4 voces'),
        commit=('+', 'f82293d; 9ab5835')),
    'Player_UpdateDead': dict(
        prueba=('+', f'{T}t9_partida.rs::player_update_dead: la caída de cada paso con la semilla de la llamada, {VOZ}: '
                     '20 voces'),
        commit=('+', 'f82293d; 9ab5835')),
    'Player_SelectWeapon': dict(
        prueba=('+', f'{T}t9_level2p.rs::player_select_weapon: la voz de sacar el arma (sim::mundo::sonido_sacar), '
                     f'{VOZ}'),
        commit=('+', 'f82293d; 0d63eff')),
    'Powerup_Announce': dict(prueba=('+', f'{T}t9_recogibles.rs::powerup_announce: {VOZ}: 181 voces'),
                             commit=('+', '0d63eff')),
    'Powerup_OnTouchHealth': dict(prueba=('+', f'la voz del anuncio, {VOZ}: 10 voces'), commit=('+', '0d63eff')),
    'Powerup_OnTouchDrop': anuncio('10 voces, con la recarga'),
    'Powerup_OnTouchRandom': anuncio('2 voces'),
    'Powerup_OnTouchDamageUp': anuncio('2 voces'),
    'Powerup_OnTouchAchilles': anuncio('1 voz'),
    'Powerup_OnTouchBlink': anuncio('1 voz'),
    'Powerup_OnTouchAir': anuncio('1 voz'),
    'Powerup_OnTouchDamageDown': anuncio('1 voz'),
    'Powerup_OnTouchForce': anuncio('1 voz'),
    'Powerup_OnTouchFireRate': anuncio('1 voz'),
    'Powerup_OnTouchRicochet': anuncio('1 voz'),
    'Powerup_OnTouchFreeze': anuncio('1 voz'),
    'Powerup_OnTouchReverse': anuncio('1 voz'),
    'Powerup_OnTouchSlow': anuncio('1 voz'),
    'Powerup_OnTouchSwapAmmo': anuncio('1 voz'),
}

filas = list(csv.DictReader(open(os.path.join(AQUI, 'funciones_antes.csv'), encoding='utf-8', newline='')))
campos = list(filas[0].keys())
hechas = set()
for f in filas:
    if f['tanda'] != 'T9' or f['funcion'] not in CAMBIOS:
        continue
    for col, v in CAMBIOS[f['funcion']].items():
        if callable(v):
            f[col] = v(f[col])
        elif isinstance(v, tuple) and v[0] == '+':
            f[col] = mas(f[col], v[1])
        else:
            f[col] = v
    hechas.add(f['funcion'])
faltan = set(CAMBIOS) - hechas
assert not faltan, faltan
for f in filas:
    if f['tanda'] == 'T9' and f['funcion'] == 'Player_OnTouch':
        assert 'Sin dato del nativo' not in f['notas'], f['notas']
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
