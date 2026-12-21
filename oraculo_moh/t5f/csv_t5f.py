# T5, 4.ª vuelta (E8): las filas cuyas pruebas llaman ahora al juego en lo que antes copiaban.
import csv, io
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
raw = open(P, 'rb').read()
crlf = b'\r\n' in raw
filas = list(csv.DictReader(io.StringIO(raw.decode('utf-8'), newline='')))
campos = list(filas[0].keys())
cambios = {}
cambios['Enemy_AlertStep'] = dict(
    equivalente_port='crates/sim/src/mundo.rs:112 (atender_alerta); crates/sim/src/mundo.rs:1263 (paso_alerta); '
    'crates/sim/src/enemigo.rs:934 (oye_la_voz)',
    prueba='tools/oraculo/tests/t5_m03.rs::enemy_alert_step (420 llamadas comparadas) (mundo::atender_alerta, la misma '
    'función que llama Mundo::paso_alerta, con la cola del nativo antes y sus dos personajes, el que da la voz y el '
    'último apuntado, como Enemigo: la cola que deja el juego frente a la del nativo después, a quién atiende frente '
    'a b.handle, y la petición que el juego pone a b frente a su request después en el nativo; con los vectores de '
    'la corrida t5e). 39 llamadas atienden a alguien (18 con dos o más en la cola) y en 15 el compañero queda '
    'alertado. Se apartan 9 en que el ojo de la pose dibujada (render.jointPos y render.pose del nativo, '
    'RenderObj_JointToWorld) cambia lo que ve: con el ojo del nativo el port da lo mismo que el nativo en las 9 '
    '(divergencia declarada «La simulación coloca con la pose sin mezclar»), y 19 de grabaciones sin la cola. '
    'Arreglo b522ade: se atiende el último apuntado de la cola en el orden del C. E8 (63f360a, 8f7f9b3, 53bcc6c): la '
    'prueba ya no saca ella la cola; cambiando el juego (worktree oraculo_moh/worktrees/t5_rehaz4, t5f/wt6.sh): si '
    'atender_alerta atiende el primero falla, la primera 4_2 llamada 7 (paso 358), apuntados port [786442], nativo '
    '[851979] (18 llamadas); si no saca a nadie fallan 39; sin poner la petición fallan 6; con la petición siempre, '
    '33 (t5f/wt6_e8_*.log). Con el que da la voz agachado, Ai_CanSee mira a la mitad de su altura '
    '(anim_cmd.c:899-901): sim enemigo::pruebas::la_voz_de_uno_agachado_se_oye_a_su_altura; en los vectores nadie '
    'da la voz agachado',
    commit='b522ade, b06a854, 64a24c6, 8bc4dbc, 63f360a, 8f7f9b3, 40de8c2, 53bcc6c',
)
cambios['inl_Jitter'] = dict(
    equivalente_port='crates/sim/src/enemigo.rs:2805 (con_temblor); crates/sim/src/enemigo.rs:2773 (temblar)',
    prueba='tools/oraculo/tests/t5_m03.rs::inl_jitter (503 llamadas comparadas) (enemigo::con_temblor, la que usa '
    'el disparo del soldado en Tiro::temblar; antes la prueba hacía la suma por su cuenta). Cambiando el juego '
    '(con_temblor en medias unidades y sin pasar la dispersión a 16 bits) fallan 497 (t5f/wt5_jitter.log)',
    commit='de3c003, 75124a2, 6810a03, 40de8c2',
)
cambios['HealthPickup_Init'] = dict(
    equivalente_port='crates/sim/src/recogible.rs:59 (salud_de_la_clase); crates/game/src/escenario.rs:307 '
    '(recogibles)',
    prueba='tools/oraculo/tests/t5_m03.rs::health_pickup_init (23 llamadas comparadas) (recogible::salud_de_la_clase, '
    'la que usa el escenario al leer las clases de recogible; antes la prueba miraba la tabla por su cuenta). '
    'Cambiando el juego (el botiquín grande como el pequeño) fallan 11 (t5f/wt5_salud.log)',
    commit='de3c003, 75124a2, 1e297a6, 40de8c2',
)
DANO = ('crates/sim/src/enemigo.rs:2030 (danar); crates/sim/src/proyectil.rs:2423 (danar_enemigo); '
        'crates/sim/src/proyectil.rs:3074 (golpe_de_pieza); crates/sim/src/proyectil.rs:3094 (tras_golpe_de_pieza); '
        'crates/sim/src/enemigo.rs:2796 (dano_del_causante)')
BASE = ('. Desde 6810a03 la prueba arma el golpe con las funciones del juego en vez de copiarlas: el daño del causante '
        '(enemigo::dano_del_causante, Obj_DefaultOnDamage) y, en el golpe del jugador, proyectil::golpe_de_pieza y '
        'tras_golpe_de_pieza, las de Mundo::tocado_por_jugador. Cambiando el juego (worktree '
        'oraculo_moh/worktrees/t5_rehaz4, t5f/wt5.sh): ')
FIN = ('. El daño de una pieza que no golpea (IS_HIT_PART) no se distingue: en los vectores ninguna lleva daño')
NOTA_E = BASE + ('sin el daño del causante fallan 9, la primera 4_1 llamada 1 (paso 122); siempre por cuatro, 1; con la '
                 'pieza siguiente en las variables, 515; con el culatazo solo al perro, 3, la primera 4_3 llamada 114 '
                 '(t5f/wt5_*.log)') + FIN
NOTA_D = BASE + ('con la pieza siguiente en las variables fallan las 103; los demás cambios (el daño del causante, el '
                 'truco, el culatazo) no cambian ninguna de las 103 llamadas del perro, que lo comparan Enemy_OnDamage '
                 '(t5f/wt5_*.log)') + FIN
cambios['Enemy_OnDamage'] = dict(equivalente_port=DANO, prueba=('rep', NOTA_E),
    commit='16f3853, 1889a0f, 1c07b42, 24a472f, 741aadd, d84623b, e7ad0bd, 6810a03, 40de8c2')
cambios['Dog_OnDamage'] = dict(equivalente_port=DANO, prueba=('rep', NOTA_D),
    commit='16f3853, 1889a0f, 24a472f, 741aadd, d84623b, 6810a03, 40de8c2')
n = 0
for f in filas:
    if f['tanda'] != 'T5' or f['funcion'] not in cambios:
        continue
    for k, v in cambios[f['funcion']].items():
        if isinstance(v, tuple):
            p = f['prueba']
            p = p.replace('proyectil::tocado_con_pieza y herida_con_pieza',
                          'proyectil::golpe_de_pieza, herida_con_pieza y tras_golpe_de_pieza')
            p = p.replace('Enemigo::danar y proyectil::tocado_con_pieza',
                          'Enemigo::danar y proyectil::golpe_de_pieza y tras_golpe_de_pieza')
            assert 'tocado_con_pieza' not in p, p
            f['prueba'] = p + v[1]
        else:
            f[k] = v
    f['revisada_por'] = ''
    f['revision_excepcion'] = ''
    n += 1
assert n == len(cambios), n
out = io.StringIO(newline='')
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if crlf else '\n')
w.writeheader()
w.writerows(filas)
open(P, 'wb').write(out.getvalue().encode('utf-8'))
print('filas cambiadas:', n)
