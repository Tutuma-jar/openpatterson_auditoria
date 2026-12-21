# T3 (tercera vez): las filas T3 que cambian con E5, E6 y las dos grabaciones nuevas. Deja vacías revisada_por y
# revision_excepcion en cada fila que cambia.
import csv
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
rows = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
campos = list(rows[0].keys())
RO = 'replay oraculo (grabaciones/oraculo, 22 niveles + apuntar_1_1 + arma_fija_9_4 + apuntar_stick_1_1 + lanzar_stick_1_1 + level2p_12_1 + apuntar_level2p_12_1)'
T3 = 'tools/oraculo/tests/t3_m01.rs::'
MS = T3 + 'mira_stick'
ANTES3 = 'worktree oraculo_moh/worktrees/t3_e5, oraculo_moh/t3/antes3.sh'
J = 'crates/sim/src/jugador.rs'
C = {}
C['src/level/player.c:2285'] = dict(
    equivalente_port=f'{J}:803 (controlar: el stick de andar sin cabeceo); {J}:173 (leer); {J}:191 (stick)',
    ejecucion='apuntar_1_1: 590 llamadas, primera en el paso 61 (ninguna en los 22 niveles); apuntar_stick_1_1: 590 (el stick sin triángulo en los pasos 630-690); apuntar_level2p_12_1 (LEVEL2P): la mira con la cruceta y con el stick y triángulo',
    resultado='arreglado',
    prueba=f'{MS}: apuntar_stick_1_1, R2 y el stick izquierdo al tope sin triángulo en los pasos 630-690 (CtlAxisValueWith(pad, 0, 2, 1): la configuración del cabeceo no lleva botón, control.c:415); el nativo cabecea la vista en 49 pasos del tramo y el port da crossX/crossY, pitch y yaw iguales en los 1798 pasos. Sin e840c64 (el triángulo que pedía 9d29eda) falla en el paso 631 ({ANTES3}). {T3}mira_level2p: la mira de LEVEL2P (9d29eda)',
    commit='9d29eda, e840c64',
    notas='El stick de andar como respaldo, con o sin triángulo; solo el stick (en el comando, ±127 es la cruceta y el stick llega a ±126).')
C['src/level/player.c:2296'] = dict(
    equivalente_port=f'{J}:803 (controlar: el stick de andar sin cabeceo, apuntando); {J}:173 (leer); {J}:191 (stick)',
    ejecucion='nivel_1_1: 1800 llamadas, primera en el paso 1 (38008 en 22 niveles); apuntar_1_1: 1180; lanzar_stick_1_1: 400 (140 apuntando con la granada, el respaldo del stick desde el paso 121)',
    resultado='arreglado',
    prueba=f'{MS}: lanzar_stick_1_1, con la granada (modo de lanzar) R2 y el stick izquierdo al tope sin triángulo en los pasos 150-230 (con PL_AIMING, CtlAxisValueWith); el nativo cabecea la vista en 62 pasos del tramo y el port da pitch y yaw iguales en los 398 pasos (todo el jugador igual). Sin la rama de PlayerAxisWithFlag falla ({ANTES3}). {RO}: jugador.ctl.* y jugador.obj.* paso a paso',
    commit='e840c64',
    notas='La rama del stick de andar solo apuntando (PL_AIMING): en el port, armas.apuntando.')
C['src/level/control.c:282'] = dict(
    equivalente_port=f'{J}:803 (controlar: el stick de andar con la escala del cabeceo); {J}:191 (stick)',
    ejecucion='apuntar_1_1: 460 llamadas, primera en el paso 61 (ninguna en los 22 niveles); apuntar_stick_1_1: 460; lanzar_stick_1_1: 140, desde el paso 121',
    excepcion=f'divergencia declarada «Ejes analógicos lineales»: el stick sin curva ni calibración (proporcional; al tope, 255/256 de la escala, como el original con su calibración de serie). Lo demás se compara: el stick de andar leído con la configuración del cabeceo, sin botón (con o sin triángulo), en {MS} (apuntar_stick_1_1 y lanzar_stick_1_1, la mira y la vista iguales en todos los pasos; con el stick al tope el valor es exacto)',
    revision_excepcion='', revisada_por='',
    notas='Sin función propia: es el respaldo del stick de andar en controlar (e840c64).')
C['src/level/control.c:245'] = dict(
    excepcion='divergencia declarada «Ejes analógicos lineales»: sin calibración ni curva. El mando del nativo es analógico; en las grabaciones los sticks están a 0x80 (la lectura da 0) salvo el stick izquierdo al tope (level2p_12_1, apuntar_level2p_12_1, apuntar_stick_1_1, lanzar_stick_1_1): ahí la curva da 255/256 del máximo, y el port también (e840c64)',
    revision_excepcion='', revisada_por='')
C['src/level/player.c:1281'] = dict(
    prueba=None,  # se completa abajo
    commit='34dc2cd, 3f34f5e, e590326')
C['src/level/player.c:410'] = dict(
    excepcion='solo corre en arma_fija_9_4 (el nativo se sube en el paso 240), después de la primera diferencia del jugador en esa grabación (paso 216: salud, golpe de un soldado ya distinto desde el paso 91): sin comparación válida. La subida la decide montar (arma_fija.rs); su toque lo compara la traza de arma_fija_9_4 (lastHitBy desde el paso 172), y toca_arma_fija, player_on_damage',
    revision_excepcion='', revisada_por='')
C['src/level/player.c:2611'] = dict(
    excepcion='sin ejecutar: ninguna llamada en las 28 grabaciones del oráculo; solo la llama Obj_Hurt cuando un proyectil del jugador da por primera vez a un perro, objeto o blanco (obj_collide.c:148-151) o cuando muere lo que golpeó cuerpo a cuerpo (:208-212), y ninguna grabación lo hace; los aciertos a soldados los suma enemy.c:239 en línea. g.g_LevelHits se compara en replay oraculo',
    revision_excepcion='', revisada_por='')
C['src/level/player.c:386'] = dict(
    ejecucion='ninguna llamada en los 22 niveles ni en apuntar_1_1; lanzar_stick_1_1: 2 llamadas, primera en el paso 61',
    resultado='igual', excepcion='', revision_excepcion='', revisada_por='',
    prueba=f'{RO}: lanzar_stick_1_1 cambia de arma con el botón (círculo, paso 61): jugador.ctl.slot pasa a 1 (la granada) en el paso 79 en los dos, y todo el jugador (jugador.ctl.*, jugador.obj.*) es igual en los 398 pasos')
C['src/level/player.c:2642'] = dict(
    ejecucion='ninguna llamada en los 22 niveles ni en apuntar_1_1; lanzar_stick_1_1: 1 llamada, en el paso 61',
    resultado='igual', excepcion='', revision_excepcion='', revisada_por='',
    prueba=f'{RO}: lanzar_stick_1_1 guarda el arma con el botón (círculo, paso 61) y saca la granada: jugador.ctl.slot pasa a 1 en el paso 79 en los dos, y todo el jugador (jugador.ctl.*, jugador.obj.*) es igual en los 398 pasos')
C['src/level/player.c:1494'] = dict(
    ejecucion='ninguna llamada en los 22 niveles ni en apuntar_1_1; lanzar_stick_1_1: 322 llamadas, primera en el paso 79 (con la granada en la mano, sin lanzarla)',
    excepcion='sin lanzar: solo corre en lanzar_stick_1_1 con la granada en la mano y sin soltar el disparo (released 0 y throwTimer 0: sale al principio), y ahí el jugador es igual en los 398 pasos; el lanzamiento (la animación, la espera y Grenade_Create) no lo hace ninguna grabación',
    revision_excepcion='', revisada_por='')
C['src/level/player.c:2365'] = dict(commit='9d29eda, e840c64')
n = 0
for r in rows:
    c = C.get(r['id'])
    if not c or r['tanda'] != 'T3':
        continue
    antes = dict(r)
    for k, v in c.items():
        if v is not None:
            r[k] = v
    if r['id'] == 'src/level/player.c:1281':
        add = ' El muerto ya no toca el arma (Player_Die quita onDamage, player.c:221; desde que se procesa la muerte, el paso siguiente al golpe): crates/game/tests/disco.rs::el_muerto_no_toca_la_ametralladora_fija, que falla sin e590326 (' + ANTES3 + '). Ninguna grabación del nativo lo da: el jugador no muere junto al arma, y el nativo se cae cuando muere subido a ella (paso 290 de fija_9_4)'
        if 'el_muerto_no_toca' not in r['prueba']:
            r['prueba'] = r['prueba'] + '.' + add
    if r['id'] == 'src/level/player.c:2365':
        r['prueba'] = r['prueba'].replace('y el stick de andar con triángulo:', 'y el stick de andar (con triángulo en LEVEL2P):') + f'. El stick de andar sin triángulo, con la mira móvil y en el modo de lanzar: {MS} (e840c64)'
    if r != antes:
        r['revisada_por'] = ''
        r['revision_excepcion'] = ''
        n += 1
w = csv.DictWriter(open(P, 'w', encoding='utf-8', newline=''), fieldnames=campos)
w.writeheader()
w.writerows(rows)
print(n, 'filas cambiadas')
