# T5, 5.ª vuelta: pone al día los números de línea de equivalente_port en las filas de T5. Para cada «ruta:N (nombre)»
# busca las definiciones de `nombre` (fn, struct, enum, const, static, mod) en la ruta y toma la más cercana a N.
import csv, io, re, sys
R = 'C:/Proyectos/OpenPatterson/openpatterson_rust/'
P = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
escribir = len(sys.argv) > 1 and sys.argv[1] == 'escribir'
raw = open(P, 'rb').read()
crlf = b'\r\n' in raw
filas = list(csv.DictReader(io.StringIO(raw.decode('utf-8'), newline='')))
campos = list(filas[0].keys())
cache = {}
def defs(ruta, nombre):
    if ruta not in cache:
        cache[ruta] = open(R + ruta, encoding='utf-8').read().split('\n')
    pat = re.compile(r'^\s*(pub(\([^)]*\))?\s+)?(const\s+)?(unsafe\s+)?(fn|struct|enum|const|static|mod|trait|type)\s+' + re.escape(nombre) + r'\b')
    return [i + 1 for i, l in enumerate(cache[ruta]) if pat.match(l)]
cambiadas = []
for f in filas:
    if f['tanda'] != 'T5':
        continue
    def rep(m):
        ruta, n, nombre = m.group(1), int(m.group(2)), m.group(3)
        d = defs(ruta, nombre)
        if not d:
            print('SIN DEFINICIÓN', f['funcion'], ruta, n, nombre)
            return m.group(0)
        k = min(d, key=lambda x: abs(x - n))
        if (ruta, nombre) == ('crates/sim/src/enemigo.rs', 'new'):
            # `Enemigo::new` (Enemy_Create, Dog_Create), no el `new` de EntornoDelPersonaje.
            k = [x for x in d if 'def: u16' in cache[ruta][x - 1]][0]
        return f'{ruta}:{k} ({nombre})'
    nuevo = re.sub(r'([\w/.]+\.rs):(\d+) \((\w+)\)', rep, f['equivalente_port'])
    if nuevo != f['equivalente_port']:
        print(f['funcion'], '|', f['equivalente_port'], '->', nuevo)
        cambiadas.append(f['funcion'])
        f['equivalente_port'] = nuevo
        f['revisada_por'] = ''
        f['revision_excepcion'] = ''
print('filas con líneas movidas:', len(cambiadas))
if escribir:
    out = io.StringIO(newline='')
    w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if crlf else '\n')
    w.writeheader(); w.writerows(filas)
    open(P, 'wb').write(out.getvalue().encode('utf-8'))
    open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5g/lineas_cambiadas.txt', 'w', encoding='utf-8').write('\n'.join(cambiadas))
