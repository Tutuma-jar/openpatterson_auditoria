# T5R4: rellena revisada_por y revision_excepcion de las filas T5 vacías en funciones.csv (solo esas dos columnas).
import csv, io

P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
raw = open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw, newline='')))
campos = list(rows[0].keys())

REV = {
    'inl_Jitter': 'aceptada (igual): la prueba llama a enemigo::con_temblor, la de Tiro::temblar; con el juego cambiado '
    '(+1 unidad) falla en todas (T5R4, t5r4/mut/j1_temblor_mas1.log). Límite: enemy_fire no compara el ángulo de los '
    'tiros, y con ese mismo cambio pasa (j1b); el paso de con_temblor a Tiro::desviar solo lo mira inl_jitter',
    'HealthPickup_Init': 'aceptada (igual): la prueba llama a recogible::salud_de_la_clase, la del escenario; con el '
    'botiquín grande como el pequeño fallan 11 (T5R4, t5r4/mut/h1_grande_como_botiquin.log)',
    'Dog_OnDamage': 'aceptada (igual), con el motivo corregido: las 103 llamadas son golpes del jugador con una pieza '
    'que no golpea (kind 1, sin daño), así que tocado_con_pieza devuelve false y ni el daño ni el culatazo se alcanzan; '
    'lo que se compara es el estado, la salud y las variables (sin HERIDO_POR falla, T5R4 g2). Recuento en '
    't5r4/pieza_dano.txt',
    'Enemy_OnDamage': 'aceptada (arreglado), pero la columna prueba dice mal por qué no falla la mutación de la pieza '
    'que no golpea: no es cierto que en los vectores ninguna lleve daño. 33 llamadas (4_3: 8, llamadas 115-128; 9_2: 25, llamadas 9-34) son del '
    'jugador con una pieza kind 1 (PART_NORMAL) y daño 0x50000 (t5r4/pieza_dano.txt). No falla porque '
    'tocado_con_pieza devuelve false con una pieza que no golpea, y golpe_de_pieza no llega a dano_del_causante; las 36 '
    'de un personaje golpean todas. Hay que corregir el texto (menor de T5R4). Con el juego cambiado fallan d1 y g2; '
    'el volumen del culatazo no se compara (g3 pasa)',
    'Enemy_AlertStep': 'rechazada (arreglado): E9 de T5R4. E8 está resuelto (atender_alerta es la función del juego, y '
    'si atiende el primero falla, t5r4/mut/a1_primero.log), pero la reserva del ojo de la prueba decide por su cuenta '
    'si b oye la voz (desde_el_ojo con el alcance de a y el agachado de a.flags2) y aparta toda llamada en que eso '
    'cuadre con el nativo. Con el juego cambiado para que oye_la_voz diga lo contrario, enemy_alert_step pasa: '
    '399 comparadas y 30 apartadas «por el ojo» en vez de 9 (t5r4/mut/a2_oye_al_reves.log)',
}
cambiadas = []
for r in rows:
    if r['tanda'] == 'T5' and r['funcion'] in REV and not r['revisada_por'] and not r['revision_excepcion']:
        r['revision_excepcion'] = REV[r['funcion']]
        r['revisada_por'] = 'T5R'
        cambiadas.append(r['funcion'])
vacias = [r['funcion'] for r in rows if r['tanda'] == 'T5' and not r['revisada_por']]
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader()
w.writerows(rows)
open(P, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('cambiadas', cambiadas, 'vacías', vacias)
