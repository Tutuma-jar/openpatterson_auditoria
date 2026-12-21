# Rellena revision_excepcion de las filas T9 de funciones.csv (T9R). revisada_por queda vacía: SE REHACE.
import csv, shutil, os
F = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
COPIA = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9r\funciones_antes_t9r.csv'
if not os.path.exists(COPIA):
    shutil.copyfile(F, COPIA)
raw = open(F, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rd = csv.DictReader(open(F, encoding='utf-8', newline=''))
cols = rd.fieldnames
filas = list(rd)

GCC = {'CtlDigitalSetButtons', 'CtlAxisSetStick', 'CtlLoadSchemeAltered', 'PlayerPitchCenter', 'NearestPlayer',
       'Powerup_Grant', 'Powerup_Expire'}
POT = {'Powerup_Grant', 'Powerup_Expire', 'Powerups_ShowList', 'CtlLoadSchemeAltered', 'CtlAxisSetStick',
       'CtlDigitalSetButtons'}
n = {}
for x in filas:
    if x['tanda'] != 'T9' or not x['excepcion']:
        continue
    e, f = x['excepcion'], x['funcion']
    if e.startswith('sin ejecutar'):
        if f in POT:
            v = ('rechazada (T9R, E4/E5): es cierto que no hay llamadas en las 34 corridas, pero no corre porque '
                 'ningún jugador vivo coge un potenciador en ninguna corrida (todas las OnTouch de potenciador '
                 'devuelven 0: las toca el muerto al soltarlas); hacen falta corridas que cojan cada potenciador')
            if f in GCC:
                v += ('; además el motivo «gcc -O2 la puede poner en línea» es falso: el nativo se compila con clang '
                      'y -fno-inline (tools/nativo/build/main.rs:213-214)')
        elif f in GCC:
            v = ('rechazada (T9R, E5): 0 llamadas comprobadas, pero el motivo «gcc -O2 la puede poner en línea» es '
                 'falso: el nativo se compila con clang y -fno-inline (tools/nativo/build/main.rs:213-214); hay que '
                 'cambiar el motivo por la causa real')
            if f == 'NearestPlayer':
                v += ' (NearestPlayer no tiene llamadores en src/level2p)'
            if f == 'PlayerPitchCenter':
                v += (' (PlayerPitchCenter, player.c:3266 y :3283, corre con CTL_FREE_AIM pulsado en el modo de '
                      'precisión o en el modo 2 sin apuntar: falta una corrida que lo haga o decir por qué no se puede)')
        else:
            v = ('aceptada (T9R): 0 llamadas, también como asm_, en los 53 .llamadas.txt de las 34 corridas '
                 '(t9r\\sin_ejecutar.py)')
            if f == 'Compartment_CullTree':
                v += '; LEVEL2P usa Compartment_CullTreeAsm (g_TspCullAsm, 2,27 M llamadas)'
    elif e.startswith('sin equivalente'):
        v = 'aceptada (T9R): leído el decomp, no tiene contrapartida en el port (o es divergencia declarada)'
    elif e.startswith('P'):
        v = 'aceptada (T9R): P, sin comparador de dibujo ni de sonidos de LEVEL2P'
        if f == 'Radar_Draw':
            v += ('; ojo: A1 cambia el aro del radar (vida_max 32) sin ninguna prueba con datos del nativo (E2)')
    elif e.startswith('solo en vac'):
        v = 'aceptada (T9R): función vacía (powerup.c:530); la prueba mira que no escribe nada en sus 7 llamadas'
    elif e.startswith('sin prueba con datos'):
        v = ('rechazada (T9R, E4): los datos están: OnTouchHealth tiene 2357 llamadas con `other` tipado (2 cogen '
             'salud, p. ej. pot_12_5_305 llamada 138: 1743259 → 2005403; 2355 la rechazan) y las demás OnTouch '
             'tienen el camino del rechazo; hacen falta pruebas por llamada, y corridas en que se coja cada '
             'potenciador')
    elif e.startswith('sin prueba en T9') or e.startswith('los golpes'):
        v = ('rechazada (T9R, E3): «sin prueba en T9» no es motivo válido en bloque; la función corre en el nativo '
             '(t9r\\sinprueba.txt) y hacen falta vectores por llamada con el estado de antes y de después (como en '
             'T5-T8), o un motivo propio leyendo el decomp')
    else:
        v = 'rechazada (T9R): excepción sin categoría conocida'
    x['revision_excepcion'] = v
    k = v.split(':')[0]
    n[k] = n.get(k, 0) + 1
w = csv.DictWriter(open(F, 'w', encoding='utf-8', newline=''), fieldnames=cols, lineterminator=nl)
w.writeheader()
w.writerows(filas)
for k, c in sorted(n.items()):
    print(c, k)
