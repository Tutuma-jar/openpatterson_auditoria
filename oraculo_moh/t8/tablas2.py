# De las filas T8 de funciones.csv: t8/excepciones2.md (las excepciones) y t8/tabla_funciones2.md (la tabla por función).
import csv, os, re
B = os.path.dirname(os.path.abspath(__file__))
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
filas = [f for f in csv.DictReader(open(R, encoding='utf-8')) if f['tanda'] == 'T8']
corto = lambda p: '; '.join(re.findall(r'(?:tools/oraculo/tests/|crates/game/tests/)(\w+)\.rs::(\w+)', p) and
                            ['%s::%s' % x for x in re.findall(r'(?:tools/oraculo/tests/|crates/game/tests/)(\w+)\.rs::(\w+)', p)])
exc, tab = [], ['| función | método | resultado | prueba | commit |', '| --- | --- | --- | --- | --- |']
for f in filas:
    res = f['resultado'] or ('excepción (sin ejecutar)' if f['excepcion'].startswith('sin ejecutar') else 'excepción')
    tab.append('| %s | %s | %s | %s | %s |' % (f['funcion'], f['metodo'], res, corto(f['prueba']), f['commit']))
    if f['excepcion']:
        exc.append('- **%s** (%s%s): %s' % (f['funcion'], f['metodo'], ', ' + f['resultado'] if f['resultado'] else '', f['excepcion']))
open(os.path.join(B, 'excepciones2.md'), 'w', encoding='utf-8').write('\n'.join(exc) + '\n')
open(os.path.join(B, 'tabla_funciones2.md'), 'w', encoding='utf-8').write('\n'.join(tab) + '\n')
print(len(exc), 'excepciones,', len(tab) - 2, 'filas')
