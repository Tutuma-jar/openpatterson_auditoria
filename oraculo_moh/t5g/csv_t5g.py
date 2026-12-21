# T5, 5.ª vuelta (E9 y huecos): las filas cuyas pruebas cambian, y luego los números de línea de todas las T5
# (lineas.py). En cada fila que cambia, revisada_por y revision_excepcion quedan vacías.
import csv, io, subprocess, sys
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
raw = open(P, 'rb').read()
crlf = b'\r\n' in raw
filas = list(csv.DictReader(io.StringIO(raw.decode('utf-8'), newline='')))
campos = list(filas[0].keys())
c = {}
c['Enemy_AlertStep'] = dict(
    equivalente_port='crates/sim/src/mundo.rs:112 (atender_alerta); crates/sim/src/mundo.rs:123 (atender_alerta_con); '
    'crates/sim/src/mundo.rs:1280 (paso_alerta); crates/sim/src/enemigo.rs:934 (oye_la_voz); '
    'crates/sim/src/enemigo.rs:945 (oye_la_voz_desde)',
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_alert_step (420 llamadas comparadas) (mundo::atender_alerta, la misma '
    'función que llama Mundo::paso_alerta, con la cola del nativo antes y sus dos personajes, el que da la voz y el '
    'último apuntado, como Enemigo: la cola que deja el juego frente a la del nativo después, a quién atiende frente '
    'a b.handle, y la petición que el juego pone a b frente a su request después en el nativo; con los vectores de '
    'la corrida t5e). 39 llamadas atienden a alguien (18 con dos o más en la cola) y en 15 el compañero queda '
    'alertado. Se apartan 19 de grabaciones sin la cola y las 9 de ALERTA_POR_EL_OJO, fijadas en la prueba: 5_3 '
    'llamadas 5-12 (pasos 255-262) y 9_2 llamada 47 (paso 1149). En ellas el C mira desde la última pose dibujada '
    '(render.jointPos y render.pose, RenderObj_JointToWorld) y el juego desde la del fotograma: divergencia declarada '
    '«La simulación coloca con la pose sin mezclar». En esas 9 la petición del juego tiene que salir distinta de la del '
    'nativo, y la del juego con el ojo del nativo (mundo::atender_alerta_con, la misma función con el ojo dado), igual; '
    'en cualquier otra llamada la petición del juego se compara sin más, y la prueba exige que se aparten exactamente '
    '9. Arreglo b522ade: se atiende el último apuntado de la cola en el orden del C. E8 (63f360a, 8f7f9b3, 53bcc6c): la '
    'prueba no saca ella la cola. E9 (073f833, 7e53ddd): la reserva del ojo la decide el juego y solo en las 9. '
    'Cambiando el juego (worktree oraculo_moh/worktrees/t5_rehaz5, t5g/wt7.sh y wt8.sh sobre 7e53ddd): con '
    '!oye_la_voz fallan 39, la primera 4_1 llamada 7 (paso 124), petición port 65536, nativo 0; con la rama del ojo '
    'dado al revés fallan las 9, la primera 5_3 llamada 5 (paso 255); si atiende el primero fallan 18, la primera 4_2 llamada 7 '
    '(paso 358); sin sacar, 39; sin poner la petición, 15; sin campo de visión (fov 0x800), 5 (t5g/wt7_*.log, '
    'wt8_*.log). El alcance de la vista (a->ai->sightRange) solo se distingue a la baja: con 0x7FFF pasa (ningún '
    'compañero está cerca del límite) y con la cuarta parte fallan 8 (wt8_e9_alcance_cuarto.log). Con el '
    'que da la voz agachado, Ai_CanSee mira a la mitad de su altura (anim_cmd.c:899-901): sim '
    'enemigo::pruebas::la_voz_de_uno_agachado_se_oye_a_su_altura; en los vectores nadie da la voz agachado',
    commit='b522ade, b06a854, 64a24c6, 8bc4dbc, 63f360a, 8f7f9b3, 40de8c2, 53bcc6c, 073f833, 7e53ddd',
)
c['Enemy_Fire'] = dict(
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_fire (35346 llamadas comparadas) (EntornoDelPersonaje::disparar con el '
    'EnemyCtl del nativo y sus acoples: fireState, esperas, ráfaga, pausa, REQ_BURST_END, azar, fogonazo y tiros; 167 '
    'con el azar del tono del arma (los tiros de ráfaga): se compara todo lo demás y solo se aparta el azar: el tono de '
    'Sound_StartVoice (sound.c:269) lo pone la aplicación, divergencia declarada «Dos generadores aleatorios»). Desde '
    '7e53ddd, cada tiro frente a la bala o el cohete que estrena el nativo (318 en los vectores, de las líneas mem del '
    'objeto nuevo): la velocidad del juego frente a velocidad(direccion(rot.y, rot.x), speed) del nativo, que lleva el '
    'rumbo, el cabeceo con la dispersión (inl_Jitter) y la rapidez; la boca (prevPos, Weapon_GetBarrelPoints) y la '
    'posición tras Bullet_PullBack. Y el sonido del disparo frente a la voz que arranca el nativo (g_Voices: muestra, '
    'banco, baseVolume, tono y su azar). Se apartan 4 llamadas en que algún campo del tiro no sale en mem porque el '
    'hueco reciclado ya lo tenía, si lo demás cuadra; de las voces, 353 campos no salen en mem por lo mismo, y en 1 '
    'llamada (9_2 llamada 1053, paso 378) el nativo no tiene voz libre (Sound_FindFreeVoice da -1): no arranca ninguna '
    'y se cuenta aparte. Cambiando el juego (worktree oraculo_moh/worktrees/t5_rehaz5, t5g/wt7.sh): con_temblor con una '
    'unidad de más falla en 309, la primera 1_1 llamada 218 (paso 251); el cabeceo de la dispersión al revés, 304; el '
    'disparo a medio volumen, 109 (t5g/wt7_*.log)',
    commit='16f3853, 1889a0f, 1c07b42, d84623b, 7e53ddd',
)
c['inl_Jitter'] = dict(
    prueba='tools/oraculo/tests/t5_m03.rs::inl_jitter (503 llamadas comparadas) (enemigo::con_temblor, la que usa '
    'el disparo del soldado en Tiro::temblar; antes la prueba hacía la suma por su cuenta). Cambiando el juego '
    '(con_temblor en medias unidades y sin pasar la dispersión a 16 bits) fallan 497 (t5f/wt5_jitter.log). Desde '
    '7e53ddd enemy_fire compara también la dirección de cada tiro con la del nativo: con con_temblor una unidad de más, '
    'enemy_fire falla en 309 (t5g/wt7_temblor_mas_uno.log)',
    commit='de3c003, 75124a2, 6810a03, 40de8c2, 7e53ddd',
)
c['HealthPickup_Init'] = dict(
    prueba='tools/oraculo/tests/t5_m03.rs::health_pickup_init (23 llamadas comparadas) (recogible::salud_de_la_clase, '
    'la que usa el escenario al leer las clases de recogible; antes la prueba miraba la tabla por su cuenta; desde '
    '7e53ddd, si el juego no da salud para la clase, la cantidad tiene que quedar como estaba en el nativo, en vez de '
    'apartar la llamada). Cambiando el juego: el botiquín grande como el pequeño, fallan 11 (t5f/wt5_salud.log); sin '
    'salud para el grande, 11 (t5g/wt7_salud_sin_grande.log)',
    commit='de3c003, 75124a2, 1e297a6, 40de8c2, 7e53ddd',
)
DANO = ('crates/sim/src/enemigo.rs:2043 (danar); crates/sim/src/proyectil.rs:2401 (danar_enemigo); '
        'crates/sim/src/proyectil.rs:3201 (herida_de_proyectil); crates/sim/src/proyectil.rs:3213 (herida_de_explosion); '
        'crates/sim/src/proyectil.rs:3067 (pieza_del_jugador_golpea); crates/sim/src/proyectil.rs:3087 '
        '(tras_pieza_del_jugador); crates/sim/src/proyectil.rs:3047 (golpe_de_pieza); crates/sim/src/proyectil.rs:3105 '
        '(tras_golpe_de_pieza); crates/sim/src/enemigo.rs:2809 (dano_del_causante)')
JUEGO = ('Desde 7e53ddd la prueba no arma nada del golpe: la herida de la bala o la explosión la arman '
         'proyectil::herida_de_proyectil y herida_de_explosion (las de Mundo::danar_enemigo: el daño, el tipo del '
         'causante, de dónde viene, si solo quita salud y si golpea con una pieza), con el proyectil o la explosión del '
         'nativo; el golpe del jugador, pieza_del_jugador_golpea y tras_pieza_del_jugador, las de '
         'Mundo::tocado_por_jugador, que dejan las piezas del arma del jugador gastadas o normales (se comparan todas '
         'con las del nativo después). ')
PIEZA = ('La pieza que no golpea (IS_HIT_PART en dano_del_causante) no se ve en T5: de los 615 golpes del jugador, 582 '
         'son con una pieza de clase 1 sin daño y 33 con una pieza de clase 1 y daño 0x50000 (4_3, 8: llamadas 115-128, '
         'pasos 1501-1519; 9_2, 25: llamadas 9-34, pasos 1113-1150); con una pieza que no golpea, tocado_con_pieza '
         'devuelve false (proyectil.rs:2999) y golpe_de_pieza vuelve antes de dano_del_causante. Los 3 culatazos son de '
         'clase 5. Las 36 explosiones (TYPE_EXPLOSION) golpean con una pieza de clase 5 y las 10 balas no tienen pieza. '
         'Esa rama solo se alcanza en el golpe de un personaje al jugador (proyectil.rs:2934), que es de T6 '
         '(t5g/piezas_causante.txt)')
c['Enemy_OnDamage'] = dict(
    equivalente_port=DANO,
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_on_damage (561 llamadas comparadas) (Enemigo::danar con balas y '
    'explosiones, y el golpe cuerpo a cuerpo del jugador: estado, salud, OBJ_DEAD, variables, azar, acoples y las '
    'voces que arranca (g_Voices: muestra, banco, baseVolume, tono y su azar), también en los culatazos; 4 con el azar '
    'del tono del casco o del culatazo: se compara todo lo demás y solo se aparta el azar: el tono de Sound_StartVoice '
    '(sound.c:269) lo pone la aplicación, divergencia declarada «Dos generadores aleatorios»; 7 campos de voz no salen '
    'en mem porque la voz ya los tenía; en los 2 cascos que saltan, la velocidad en planta es la del nativo, porque sale '
    'hacia donde mira el jugador (g_pPlayerObj->m, enemy_attach.c:287-288), que no está en estos vectores, y la '
    'vertical, el giro y lo demás se comparan; attachment_launch compara ese frente con la matriz del jugador). '
    'Arreglo 741aadd: el culatazo del jugador marcaba ST_HIT_ABOVE o ST_HIT_BELOW por la altura; el C los mira con la '
    'pieza del causante después de Obj_DisarmParts (obj_collide.c:736-766) y el jugador lleva siempre OBJ2_DISARMS '
    '(player.c:1112-1114), así que no marca ninguno. Sin el arreglo falla 4_3 llamada 114 (paso 1500). El lado del '
    'golpe (Obj_FacesAlong) mira obj->m desde 24a472f, sin dato del nativo que lo distinga. ' + JUEGO +
    'Cambiando el juego (worktree oraculo_moh/worktrees/t5_rehaz5, t5g/wt7.sh sobre 7e53ddd): el culatazo a medio '
    'volumen falla en 2, la primera 9_2 llamada 8 (paso 1112), voz 7 port 65536, nativo 131072; con otro azar del tono, '
    '2; el casco o la cabeza a medio volumen, 1 (4_3 llamada 114); la bala como de un personaje (de_actor), 9, la '
    'primera 4_1 llamada 1 (paso 122); la bala desde su posición y no desde prevPos, 10; sin volver la pieza del '
    'jugador a normal, 3. No se distinguen: el daño y la pieza de la explosión (de las 36, 32 dan a un soldado ya sin '
    'salud y 4 en la cabeza, que mata con cualquier daño), y dejar gastadas las piezas que golpean del arma (en los 3 '
    'culatazos solo la pieza 0 golpea, y el culatazo la deja normal). En la 4.ª vuelta (t5f/wt5.sh): sin el daño del '
    'causante fallan 9; siempre por cuatro, 1; con la pieza siguiente en las variables, 515; con el culatazo solo al '
    'perro, 3. ' + PIEZA,
    commit='16f3853, 1889a0f, 1c07b42, 24a472f, 741aadd, d84623b, e7ad0bd, 6810a03, 40de8c2, 00ee621, 7e53ddd',
)
c['Dog_OnDamage'] = dict(
    equivalente_port=DANO,
    prueba='tools/oraculo/tests/t5_m03.rs::dog_on_damage (103 llamadas comparadas) (Enemigo::danar y el golpe del '
    'jugador con pieza_del_jugador_golpea y tras_pieza_del_jugador: estado, salud, variables, las piezas del jugador y '
    'las voces; el lado del golpe con obj->m desde 24a472f, sin dato del nativo que lo distinga). ' + JUEGO +
    'Las 103 son golpes del jugador con una pieza de clase 1 sin daño: tocado_con_pieza devuelve false, así que ni el '
    'daño ni el culatazo se alcanzan; se compara lo que sí hace (estado, salud, las variables de quién y dónde). '
    'Cambiando el juego: con la pieza siguiente en las variables fallan las 103 (t5f/wt5_pieza_mas_1.log); los cambios '
    'del daño, del culatazo y de las piezas no cambian ninguna, por eso, y los compara Enemy_OnDamage. ' + PIEZA,
    commit='16f3853, 1889a0f, 24a472f, 741aadd, d84623b, 6810a03, 40de8c2, 00ee621, 7e53ddd',
)
n = 0
cambiadas = []
for f in filas:
    if f['tanda'] != 'T5' or f['funcion'] not in c:
        continue
    for k, v in c[f['funcion']].items():
        f[k] = v
    f['revisada_por'] = ''
    f['revision_excepcion'] = ''
    cambiadas.append(f['funcion'])
assert len(cambiadas) == len(c), cambiadas
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if crlf else '\n')
w.writeheader(); w.writerows(filas)
open(P, 'wb').write(out.getvalue().encode('utf-8'))
print('filas con texto nuevo:', cambiadas)
