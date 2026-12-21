import csv, io
P = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
r = list(csv.DictReader(open(P, encoding='utf-8', newline='')))
campos = list(r[0].keys())
RECH = {
 'Sparks_Update': 'rechazada (T7R, E4): «solo imagen» no es motivo: es lógica que decide qué se dibuja (vida, mitad de color bajo 3, borrado), comparable con los vectores del nativo como Burst_Update; el port la lleva en Efectos::paso',
 'Sparks_Create': 'rechazada (T7R, E4): la divergencia declarada solo aparta el generador (efectos con generador aparte); con la semilla del nativo, como en burst_create, se comparan las 8 chispas (from ±8, s = (rand & 0x4B) + 0x10, RotMatrix, ApplyMatrixSV, gpf12, vida 4, color); el port las hace en f32 con la normal × 0.75 (efectos.rs:253-275)',
 'Sparks_Spawn': 'rechazada (T7R, E4): VectorNormalSS de la normal y gpf12 por la escala (particles.c:955-961) se comparan con los vectores como burst_spawn; el port usa normalize_or_zero() × 0.75 en f32',
 'ScreenFade_Update': 'rechazada (T7R, E4): «el oráculo no corre la app» no es motivo (las pruebas ya llaman a la app); el color y la vida de cada fundido (16 pasos el de InitNewLife; 98-180 llamadas con los de la muerte) deciden lo que se ve y el port los lleva en contadores (NEGRO_VIDA, jugador.fundido, fundidos_reaparicion) que se pueden comparar con los vectores',
 'ScreenFade_Create': 'rechazada (T7R, E4): los argumentos de cada creación (45 en 22 niveles: InitNewLife y muerte) frente a los contadores del port (NEGRO_VIDA y el fundido de la muerte, que en LEVEL no se ve); el motivo «el oráculo no corre la app» no vale',
}
n = 0
for x in r:
    if x['tanda'] != 'T7' or not x['excepcion']:
        continue
    f = x['funcion']
    if f in RECH:
        x['revision_excepcion'] = RECH[f]
    else:
        e = x['excepcion']
        if e.startswith('sin ejecutar'):
            m = 'aceptada (T7R): 0 llamadas en las 30 corridas (recuento.json)'
            if f == 'inl_AboveSq':
                m += '; inalcanzable: SMOKE_DRAG (level.h:1975) no lo pide ningún Smoke_Init (projectile.c:1273 da 2, debris.c:522 da 0x42)'
        elif e.startswith('P: dibujo') or e.startswith('P: SPU') or e.startswith('P: fundido') is False and e.startswith('P: SPU y CD'):
            m = 'aceptada (T7R): límite conocido del comparador P (informes/N3.md): el port no tiene OT ni SPU; lo que tiene estado lo comparan las pruebas que nombra'
        else:
            m = 'aceptada (T7R): el motivo se sostiene en el decomp'
        x['revision_excepcion'] = m
    n += 1
buf = io.StringIO()
w = csv.DictWriter(buf, fieldnames=campos, lineterminator='\n')
w.writeheader(); w.writerows(r)
open(P, 'w', encoding='utf-8', newline='').write(buf.getvalue())
print(n)
