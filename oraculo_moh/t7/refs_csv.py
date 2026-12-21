# Rellena equivalente_port (y las notas que ya no valían) de las filas T7 con el código de HEAD: las líneas de cada
# «ruta:línea (nombre)» pasan a la definición de `nombre`, y las filas arregladas en la segunda vuelta señalan su código.
import csv, io, os, re
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
F = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
A, S, G, J, L, E, H = ('crates/app/src/chispas.rs', 'crates/app/src/fundido.rs', 'crates/app/src/efectos.rs',
                       'crates/sim/src/jugador.rs', 'crates/app/src/lib.rs', 'crates/app/src/estallidos.rs',
                       'crates/app/src/hud.rs')
P, SO, GU = 'crates/sim/src/proyectil.rs', 'crates/app/src/sonido.rs', 'crates/sim/src/guion.rs'
def r(ruta, nombre): return '%s:0 (%s)' % (ruta, nombre)
def refs(*x): return '; '.join(r(a, b) for a, b in x)
EQ = {
 'ScreenFade_Update': (refs((S, 'FundidoVida::paso'), (S, 'FundidoVida::color'), (J, 'avanzar_fundido_muerte'), (J, 'color_fundido_muerte'), (J, 'fin_fundido_muerte'), (J, 'negro_de_la_muerte'), (L, 'avanzar'), (H, 'fundidos_reaparicion')),
   'El port lleva el fundido de InitNewLife en FundidoVida (fundido.rs) y el de la muerte en el contador Jugador::fundido, en vez del objeto; los de la reaparición de LEVEL2P, en hud::fundidos_reaparicion'),
 'ScreenFade_Create': (refs((S, 'FundidoVida::al_empezar'), (S, 'FundidoVida::nuevo'), (L, 'cargar'), (L, 'vida_nueva_si_muerto'), (J, 'avanzar_fundido_muerte'), (H, 'restar')),
   'El port crea FundidoVida (al_empezar al cargar el nivel, nuevo en la vida nueva) y pone en marcha Jugador::fundido en vez del objeto; con dos jugadores no hay fundido al empezar, como en el InitNewLife de LEVEL2P'),
 'Sparks_Update': (refs((A, 'avanzar_chispas'), (G, 'paso')), 'Efectos::paso avanza los grupos con avanzar_chispas antes de crear los nuevos'),
 'Sparks_Create': (refs((A, 'crear_chispas'), (G, 'paso')), 'Divergencia declarada: el azar de las chispas va con un generador aparte (docs/divergencias.md, Dos generadores aleatorios); en entero como el original desde 1fe7fe2'),
 'Sparks_Spawn': (refs((A, 'crear_chispas'), (E, 'direccion_rafaga'), (E, 'gpf12'), (G, 'paso')), 'Las constantes de Projectile_Sparks y Sparks_Spawn están en chispas.rs (CHISPAS, VIDA_CHISPA, ESCALA_CHISPAS, COLOR_CHISPA)'),
 'HitIndicator_Show': (refs((P, 'flecha_golpe'), (P, 'danar_jugador')), 'danar_jugador llama a flecha_golpe'),
 'Text_Update': (refs((GU, 'descontar_textos'), (GU, 'paso_guiones'), (J, 'descontar_avisos')), None),
 'Smoke_SetPos': (refs((P, 'paso_proyectiles'), (P, 'paso')), 'El port pasa la posición del cohete como argumento de Humo::paso, desde paso_proyectiles'),
 'Sound_ToListener': (refs((SO, 'al_oyente'), (SO, 'matriz_oyente'), (SO, 'volumen_3d')), 'al_oyente en entero con la matriz de matriz_oyente, que sale de la cámara del port con la derecha y la vertical unitarias (divergencia declarada del oyente)'),
 'Sound_CalcVolume': (refs((SO, 'volumen_voz'), (SO, 'volumen_3d')), 'Divergencia declarada: el port recorta a 0x3FFF'),
 'Burst_Create': (None, 'En entero como el original desde c0c863f; solo pasa a f32 para dibujar'),
 'Burst_Spawn': (None, 'En entero como el original desde c0c863f; solo pasa a f32 para dibujar'),
 'Debris_Create': (None, 'Los argumentos del original se agrupan en sim::proyectil::Restos; el límite de 5 de LEVEL2P es RESTOS_2P'),
}
def defs(ruta, nombre, n=0):
    T = open(os.path.join(REPO, ruta), encoding='utf-8').read().split('\n')
    corto = nombre.split('::')[-1]
    d = re.compile(r'\b(fn|const fn|const|struct|enum|static|type|mod)\s+' + re.escape(corto) + r'\b')
    v = [i + 1 for i, l in enumerate(T) if d.search(l)]
    if ruta.endswith('sonido.rs') and corto == 'volumen_voz':
        v = [i for i in v if T[i - 1].startswith('pub fn')]
    if n in v:
        return n
    if len(v) > 1 and (ruta, corto) in UNA:
        return UNA[(ruta, corto)]
    assert len(v) == 1, (ruta, nombre, v)
    return v[0]
# Nombres con varias definiciones en el archivo: la que es.
UNA = {(P, 'paso'): 321}
def arreglar(eq):
    return re.sub(r'([\w/.-]+\.rs):(\d+) \(([\w:]+)\)', lambda m: '%s:%d (%s)' % (m.group(1), defs(m.group(1), m.group(3), int(m.group(2))), m.group(3)), eq)
txt = open(F, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
campos = list(filas[0].keys())
for f in filas:
    if f['tanda'] != 'T7':
        continue
    eq, nota = EQ.get(f['funcion'], (None, None))
    if eq is not None:
        f['equivalente_port'] = eq
    if nota is not None:
        f['notas'] = nota
    f['equivalente_port'] = arreglar(f['equivalente_port'])
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in txt else '\n')
w.writeheader(); w.writerows(filas)
open(F, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('hecho')
