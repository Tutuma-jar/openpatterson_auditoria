import csv, io, sys
P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
raw = open(P, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(raw)))
campos = list(filas[0].keys())
REV = {
 'PendingEntity_Set': 'aceptada: 0 llamadas en las 27 grabaciones; 2_3 entra en la escalera en el paso 1354 y no sale de su volumen (Entity_OnLeave) antes del final',
 'CtlAxisSetup': 'aceptada: calibración y curva, divergencia «Ejes analógicos lineales»; en las grabaciones los sticks están a 0x80 salvo andar con triángulo',
 'CtlAxisSetScale': 'aceptada: escala del eje analógico, divergencia «Ejes analógicos lineales»',
 'CtlAxisRead': 'aceptada: curva g_CtlStickCurve y zona muerta (de 0x41 a 0xA5 con la calibración de serie), divergencia «Ejes analógicos lineales»',
 'CtlAxisValueWith': 'rechazada: el motivo (curva y calibración) no cubre lo que el port hace distinto: con el esquema 1 la configuración del cabeceo no lleva botón (CtlAxisSetup(pad, AXIS_PITCH, 1, 0, …), control.c:415, y así en los seis esquemas; CtlAxisRead solo mira el botón si cfg->button != 0, :249), así que el stick de andar mueve la mira apuntando sin triángulo; el port lo exige (jugador.rs:835). Comprobado con el nativo (T3R.md, E5)',
 'CtlAxisDefaultCalibration': 'aceptada: calibración, divergencia «Ejes analógicos lineales»',
 'CtlAxisDefaultCalibrationAll': 'aceptada: calibración, divergencia «Ejes analógicos lineales»',
 'CtlAxisApplyCalibration': 'aceptada: calibración, divergencia «Ejes analógicos lineales»',
 'Player_UpdateMounted': 'aceptada: solo corre en arma_fija_9_4 desde el paso 241, con la salud del jugador ya distinta desde el 216 (golpe de un soldado distinto desde el 91). Nota: player_on_damage no compara montar (llama a toca_arma_fija directamente); el toque lo compara la traza de arma_fija_9_4 (lastHitBy desde el 172)',
 'Player_CountHit': 'aceptada: 0 llamadas (ahora 27 grabaciones, no 23); solo la llama Obj_Hurt en obj_collide.c:148-151 y :208-212',
 'Weapon_GetBarrelPoints': 'aceptada: las 1076 de Player_UpdateAim por la divergencia «El cuerpo del jugador no gira hacia la mira»; las 59 de Projectile_Aim (soldados) pasan de forma expresa a T5, con sus vectores',
}
n = 0
for f in filas:
    if f['tanda'] != 'T3':
        continue
    f['revisada_por'] = 'T3R'
    if f['funcion'] in REV:
        assert f['excepcion'], f['funcion']
        f['revision_excepcion'] = REV[f['funcion']]
    n += 1
salida = io.StringIO()
w = csv.DictWriter(salida, fieldnames=campos, lineterminator='\r\n' if '\r\n' in raw else '\n')
w.writeheader(); w.writerows(filas)
open(P, 'w', encoding='utf-8', newline='').write(salida.getvalue())
print(n, 'filas T3')
