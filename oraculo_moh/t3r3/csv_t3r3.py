import csv, sys
p = sys.argv[1]
f = open(p, encoding='utf-8', newline='')
r = list(csv.DictReader(f)); campos = r[0].keys(); f.close()
EXC = {
 'CtlAxisRead': 'aceptada: curva y calibración, divergencia «Ejes analógicos lineales»; al tope el port da 255/256 de la escala como el C con la calibración de serie (control.c:257-264: índice 127, curva 255), comprobado con apuntar_stick_1_1 y lanzar_stick_1_1 (T3R3)',
 'CtlAxisValueWith': 'aceptada: la curva y la calibración son la divergencia «Ejes analógicos lineales»; el respaldo sin botón de PlayerAxisWith/PlayerAxisWithFlag se compara en mira_stick (falla sin e840c64, repetido por T3R3). Ojo T6: FixedGun_Update (prop.c:327-333, useButton 0) también lo usa y arma_fija.rs no (ni el stick de andar ni la cruceta sin triángulo cabecean el arma fija): es de FixedGun_Update',
 'Player_UpdateMounted': 'aceptada: solo corre en arma_fija_9_4 desde el paso 241, tras la primera diferencia del jugador (216); el toque lo compara la traza (lastHitBy desde el 172) (T3R3)',
 'Player_ThrowGrenade': 'aceptada: con released 0 y throwTimer 0 la función no hace nada (player.c:1511-1513); el lanzamiento no lo hace ninguna grabación (T3R3)',
 'Player_CountHit': 'aceptada: solo la llama Obj_Hurt en casos que ninguna de las 28 grabaciones da; g_LevelHits se compara por traza (T3R3)',
}
n = 0
for x in r:
    if x['tanda'] != 'T3': continue
    if not x['revisada_por']:
        x['revisada_por'] = 'T3R'; n += 1
        if x['funcion'] in EXC: x['revision_excepcion'] = EXC[x['funcion']]
with open(p, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(campos)); w.writeheader(); w.writerows(r)
print(n, 'filas')
