# T5R5: rellena revisada_por y revision_excepcion de las filas T5 vacías en funciones.csv (solo esas dos columnas).
# Las 48 que solo cambian de línea recuperan la revisión de antes (t5g/funciones_antes.csv); las 6 de texto nuevo, nueva.
import csv, io, re

P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
ANTES = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t5g\funciones_antes.csv'
raw = open(P, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw, newline='')))
campos = list(rows[0].keys())
antes = {r['id']: r for r in csv.DictReader(open(ANTES, encoding='utf-8', newline=''))}

M1 = ('Menor M1 de T5R5: «615 golpes del jugador» son 618 (582 + 33 + 3 culatazos; 618 + 36 explosiones + 10 balas = '
      '664, t5r5/motivos.txt)')
REV = {
    'Enemy_AlertStep': 'aceptada (arreglado): E9 resuelto. La reserva del ojo la decide el juego '
    '(mundo::atender_alerta_con) y solo en las 9 fijadas; con !oye_la_voz en el juego fallan 39, con la rama del ojo '
    'dado al revés o ignorada, 9, atendiendo el primero 18, sin petición 15, alcance /4 8 (T5R5, t5r5/mut/a*.log). '
    'El alcance mayor no lo distingue ningún dato (distancia máxima 1777 frente a 3000) y replay no cambia en ninguna '
    'grabación con él (t5r5/replay)',
    'Enemy_Fire': 'aceptada (igual): los tiros se comparan con los del nativo (velocidad, boca, posición) y el sonido '
    'con su voz; con el juego cambiado fallan con_temblor +1 (309), el cabeceo al revés (304), el rumbo sin dispersión '
    '(305), medio volumen (109) y otro azar del tono (110) (T5R5, t5r5/mut/j*, v0*.log). Las 4 apartadas solo se '
    'apartan si lo comparable cuadra',
    'inl_Jitter': 'aceptada (igual): con con_temblor +1 fallan inl_jitter (503) y enemy_fire (309) (T5R5, '
    't5r5/mut/j01_*.log)',
    'HealthPickup_Init': 'aceptada (igual): ya no aparta; sin salud para el grande fallan 11 y sin salud para ninguna '
    '23 (T5R5, t5r5/mut/h0*.log)',
    'Enemy_OnDamage': 'aceptada (arreglado): la herida la arma el juego (herida_de_proyectil, herida_de_explosion) y '
    'las piezas del jugador también; con el juego cambiado fallan de_actor (9), desde pos (10), el daño de la bala '
    '/2 o +1 (8), la explosión con daño 0 (4) o desde otro sitio (3), sin volver la pieza a normal (3), las voces '
    '(v03-v05) y sin HERIDO_POR (6) (T5R5, t5r5/mut). Las explosiones a medio daño o sin pieza y las piezas sin '
    'gastar pasan con el motivo bien contado en las 664 llamadas (t5r5/motivos.txt). ' + M1 + '. Menor M2: la frase '
    '«En la 4.ª vuelta: sin el daño del causante fallan 9» ya no vale: la rama None de dano_del_causante no la usa el '
    'juego (la bala lleva p.dano en golpe_en) y con ella cambiada pasa (d01); el daño de la bala sí se compara (x10, '
    'x11)',
    'Dog_OnDamage': 'aceptada (igual): las 103 son golpes del jugador con una pieza que no golpea; sin HERIDO_POR falla '
    '(T5R5, t5r5/mut/g02_*.log); el culatazo, las voces y las piezas no se alcanzan (v03, v05, g01, x05 pasan y replay '
    'no cambia con g01 ni x05). ' + M1,
}
cambiadas, recuperadas = [], []
for r in rows:
    if r['tanda'] != 'T5' or r['revisada_por'] or r['revision_excepcion']:
        continue
    if r['funcion'] in REV:
        r['revision_excepcion'] = REV[r['funcion']]
        r['revisada_por'] = 'T5R'
        cambiadas.append(r['funcion'])
        continue
    a = antes[r['id']]
    solo = (re.sub(r'\d+', '#', a['equivalente_port']) == re.sub(r'\d+', '#', r['equivalente_port'])
            and a['prueba'] == r['prueba'] and a['commit'] == r['commit'] and a['excepcion'] == r['excepcion'])
    if solo:
        r['revisada_por'] = a['revisada_por']
        r['revision_excepcion'] = a['revision_excepcion']
        recuperadas.append(r['funcion'])
vacias = [r['funcion'] for r in rows if r['tanda'] == 'T5' and not r['revisada_por']]
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader()
w.writerows(rows)
open(P, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('nuevas', len(cambiadas), cambiadas)
print('recuperadas', len(recuperadas))
print('vacías', vacias)
