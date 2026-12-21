# razones.py (t9g): razones.txt («id<TAB>por qué vive») para tabla.py. De t9r6/agente2/informe.md (el conteo de la
# condición en todo LEVEL2P, hecho por la revisión; las ventanas de t9g son pasos de corridas que ya contó) y, encima,
# las propias de t9g (PROPIAS), que mandan.
import re
PROPIAS = {
 'aku5': 'corre (98 pasos con el zum de la mira) sin nada que marcar: el otro está a 3471 unidades en la línea de la '
         'mira y el nativo no lo marca en el paso anterior, que sí busca (PL_ON_ENEMY a 0); con la mutación el port '
         'vuelve a buscar en los 98 y da lo mismo (t9g/aku5.py)',
 'akt2': 'sin dato del nativo: el nativo no escribe numFaces de las hojas; la mata crates/assets/tests/disco.rs, sin '
         'el nativo',
 'ajk4': 'la mata solo sim (objetos::tests::un_jugador_muerto_no_aparta), sin datos del nativo: el chequeo solo cuenta '
         'cuando resuelve el jugador 1 con el 2 muerto, y en las 56 llamadas así (toque_12_2_4657) están a 307 o más '
         'por inl_ApproxLen2, con el umbral en 300; en los 536 pasos de los 52 jugadores.txt con el 2 muerto, ninguna '
         'llamada más cerca (t9g/ajk4.py, ajk4_tr.py)',
 'pwr': 'no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, '
        't9g/pwr.py), y con dos el orden de quitarlos da lo mismo',
 'pwk': 'no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, '
        't9g/pwr.py)',
 'akk1': 'no corre: ninguna baja cae en la espera; en las 94 trazas LEVEL2P la espera empieza 32 veces y '
         'killsBlockUntil nunca vuelve a bajar sin llegar a 0, que es lo que escribe una baja en la espera '
         '(t9g/akk1_tr.py); en los vectores, de las 15 bajas positivas sobre 0, las 3 que no cuentan son con la '
         'partida acabada (killsBlockUntil 0, t9g/akk1.py)',
 'akk4': 'no corre: sin límite de bajas en ningún dato; Match_ReadLimits deja g_MatchKillLimit en −1 en las 71 '
         'llamadas de oraculo_moh (mem «10 -> -1»), y 173 vectores lo leen −1',
 'bgr7': 'no corre: ningún potenciador se da con los dos vivos (lo suelta el que muere y se coge antes de que vuelva); '
         'los 15 tiempos que escriben los Powerup_Grant de oraculo_moh son negativos, y en las 94 trazas LEVEL2P '
         'ningún powerups[i].time pasa a 600, 1200 o 1800 en positivo salvo por la cuenta atrás o al quitar la pausa '
         '(t9g/bgr7.py)',
 'bus4': 'no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, '
         't9g/pwr.py), y con dos, correr la lista y llevar el último al hueco dan lo mismo',
 'r6xo': 'no corre: los dos nunca tienen el empujón a la vez (0 líneas de 7206 con alguien con él en las 94 trazas '
         'LEVEL2P, t9g/r6xo.py); el único Powerup_Expire del empujón (mata2_12_2 paso 2913) lo apaga, 4 -> 0',
 'bgr5': 'no corre: nunca hay tres potenciadores a la vez (numPowerups como mucho 2 en las 94 trazas LEVEL2P, '
         't9g/pwr.py), así que ninguno de clase nueva llega con dos ocupadas',
 'ajm5': 'no corre: 0 de las 15 granadas con alguien entre el punto de atrás y la mano (pos ≠ punto de atrás en las '
         '15, player_throw_grenade_colocar)',
}
raz = {}
for l in open('../t9r6/agente2/informe.md', encoding='utf-8'):
    c = [x.strip() for x in l.split('|')]
    if len(c) >= 7 and re.fullmatch(r'[a-z0-9]+', c[1] or '-') and c[1] not in ('id',):
        pre = 'corre, pero da lo mismo con los datos' if 'corre, equivalente' in c[5] else 'no corre en ningún dato LEVEL2P'
        if 'universal' in c[5] or 'equivalente con cualquier dato' in c[4] or 'da lo mismo con cualquier dato' in c[4]:
            pre = 'equivalente con cualquier dato'
        raz[c[1]] = f'{pre}: {c[3]}: {c[4]} (t9r6/agente2, «{c[5]}»)'
raz.update(PROPIAS)
with open('razones.txt', 'w', encoding='utf-8') as o:
    for k, v in raz.items():
        o.write(f'{k}\t{v}\n')
print(len(raz))
