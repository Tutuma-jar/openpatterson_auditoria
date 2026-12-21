# act.py (t9c): pone al día las filas de T9 de funciones.csv tras el segundo REHAZ (resultado, prueba, commit,
# excepcion, ejecucion). No toca revisada_por ni revision_excepcion.
import csv, io
RV = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
raw = open(RV, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
filas = list(csv.DictReader(io.StringIO(raw))); campos = csv.DictReader(io.StringIO(raw)).fieldnames
S, O, N = '9c27c6b', '9eb9117', 'bfa5f3c'
P, L2, J = 'tools/oraculo/tests/t9_partida.rs::', 'tools/oraculo/tests/t9_level2p.rs::', 'tools/oraculo/tests/t9_jugador.rs::'
CUERPO = ('al morir, el cuerpo sale con la guiñada de la vista y no con la del cuerpo, que el port no tiene (divergencia '
          'declarada «Los demás muertos se ven tumbados» y «El cuerpo del jugador no gira hacia la mira»); la prueba le '
          'pone la del nativo (rot.y al empezar, ctl.yaw al moverse) y el empujón pendiente')
def mas(x, campo, t, sep='; '):
    x[campo] = (x[campo] + sep + t) if x[campo] else t
cambios = {
 'Player_UpdateDead': dict(resultado='arreglado', prueba=P + 'player_update_dead (las 14 vueltas del nativo en el mismo '
   'paso, también las de vuelta_12_5a/b/c: con L2 y R2 vuelve antes y con L3 no, la máscara 0xF0FF; la espera de 300 '
   'desde Player_StartDeath)', commit='6f070db; ' + S, excepcion=CUERPO),
 'PlayerBody_UpdateDead': dict(resultado='arreglado', prueba=P + 'player_update_dead (paso a paso la animación, el fin, '
   'el sonido de la caída, también MUERE_1 en muere1_12_2, y la posición a menos de una unidad con la raíz de cada '
   'fotograma: 882 llamadas, 14 vueltas, 0 distintas)', commit='6f070db; ' + S, excepcion=CUERPO),
}
anadir = {
 'Player_StartDeath': (None, S),
 'PlayerBody_StartDeath': (' (y el borde out.vy > 0, player.c:558, en cada golpe fuerte de verdad subido a 1 y a 0)', S),
 'Player_OnDamage': ('; ' + P + 'player_on_damage_herida (hurtAccum, PL_HURT_HARD y hitFrom en cada golpe, y la mitad '
   'entre dos llamadas: 1985 llamadas, 118 golpes, 53 fuertes, 111 mitades)', S),
 'Player_Control': ('; ' + L2 + 'spin_y_por_modo (spin.y distinto de 0 solo en los modos 0, 1, 7 y 8 de '
   'sim::jugador::gira_con_la_mira, y en cada uno alguna vez)', S),
 'PlayerAxis': ('; ' + L2 + 'partida_dos_jugadores (centro_12_2: L3 y la cruceta en los modos 0 y 1, y luego la cruceta '
   'sola); player_axis para también en la primera muerte del nativo que el port no tiene', S),
 'SpawnEntityPickup': ('; ' + L2 + 'recogibles_de_la_escena (los 415 recogibles del paso 0 como los crea '
   'game::partida::crear, con su posición y sus tres ángulos)', S),
 'Pickup_CreateForEntity': ('; ' + L2 + 'recogibles_de_la_escena (los 415 recogibles del paso 0 como los crea '
   'game::partida::crear, con su posición y sus tres ángulos)', S),
}
toques = {
 'Powerup_OnTouchDrop': ('suelta_12_2', 1660, 'la munición de las cuatro armas del DropCtl a los dos jugadores', O + '; ' + N),
 'Powerup_OnTouchSwapAmmo': ('cambio_12_2', 1608, 'el cargador y la munición que pasan de uno a otro; la rama de enfundar (ammo == -1) no sale', O),
 'Powerup_OnTouchFreeze': ('parado_12_2', 1659, 'el potenciador al rival del dueño, en pausa porque está muerto', O),
 'Powerup_OnTouchSlow': ('lento_12_2', 1673, 'el potenciador al rival del dueño, en pausa porque está muerto', O),
 'Powerup_OnTouchRicochet': ('rebote_12_2', 1661, 'el potenciador al dueño', O),
}
hechas = set()
for x in filas:
    if x['tanda'] != 'T9':
        continue
    f = x['funcion']
    if f in cambios:
        x.update(cambios[f]); hechas.add(f)
    elif f in anadir:
        t, c = anadir[f]
        if t:
            x['prueba'] += t
        mas(x, 'commit', c); hechas.add(f)
    elif f in toques:
        g, paso, que, c = toques[f]
        x['resultado'] = 'igual'
        x['prueba'] = (x['prueba'] + f' (cogido por el vivo en {g}, paso {paso}: {que}; además, en todos los OnTouch, la '
                       'munición, el cargador, la ranura y el enfundado de los dos jugadores y a quién se anuncia)')
        mas(x, 'commit', c)
        mas(x, 'ejecucion', f'una aceptada (vuelve=1) en {g}, paso {paso}')
        hechas.add(f)
    elif f == 'Obj_ClearPartsTouched':
        x['excepcion'] = x['excepcion'].replace('«El talón de Aquiles no tiene talón»',
                                                '«Las balas dan en las piezas del arma» y «El talón de Aquiles no tiene talón»')
        hechas.add(f)
print(sorted(hechas), len(hechas))
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator=nl)
w.writeheader(); w.writerows(filas)
open(RV, 'w', encoding='utf-8', newline='').write(out.getvalue())
