# Para Sound_Play: las llamadas del nativo (vectores_t7/<g>/Sound_Play.txt) en los pasos anteriores a la primera
# diferencia de sonidos del comparador P de cada grabación (grabaciones/oraculo/<g>.estado). Los sonidos de la carga
# (paso 0 de los vectores) salen en el paso 1 de la presentación. PlaySfx0 no pasa por Sound_Play y la presentación del
# nativo no lo trae: el comparador P no lo ve (se prueba con t7_m06::play_sfx0).
import os, re, glob
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7'
filas = []
for d in sorted(glob.glob(V + '/*')):
    g = os.path.basename(d)
    p = os.path.join(d, 'Sound_Play.txt')
    e = os.path.join(REPO, 'grabaciones', 'oraculo', g + '.estado')
    if not os.path.exists(p) or not os.path.exists(e):
        continue
    m = re.search(r'primera diferencia de sonidos: (paso (\d+)|ninguna)', open(e, encoding='utf-8').read())
    if not m:
        continue
    lim = int(m.group(2)) if m.group(2) else 10**9
    pasos = [int(x) for x in re.findall(r'^llamada \d+ paso=(\d+)', open(p, encoding='utf-8').read(), re.M)]
    filas.append((g, sum(1 for x in pasos if max(x, 1) < lim), len(pasos), m.group(1)))
print('Sound_Play', sum(x[1] for x in filas), 'de', sum(x[2] for x in filas), 'en', len(filas), 'grabaciones con P')
for x in sorted(filas, key=lambda x: -x[1]):
    if x[1]:
        print('  ', x)
