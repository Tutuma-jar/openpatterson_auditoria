# La tabla por función del informe T7, desde las filas de T7 de funciones.csv.
import csv
F = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
T = 'tools/oraculo/tests/t7_m06.rs::'
def corta(x, n=110):
    x = x.replace(T, '').replace('|', '\\|')
    return x if len(x) <= n else x[:n].rstrip() + '…'
out = ['| función | método | resultado | prueba | commit |', '| --- | --- | --- | --- | --- |']
for r in csv.DictReader(open(F, encoding='utf-8')):
    if r['tanda'] != 'T7':
        continue
    if r['resultado']:
        res, pr = r['resultado'], corta(r['prueba'])
    else:
        res, pr = 'excepción', '— (' + corta(r['excepcion'], 100) + ')'
    out.append('| `%s` (%s) | %s | %s | %s | %s |' % (r['funcion'], r['archivo_decomp'].split('/')[-1], r['metodo'], res, pr, r['commit']))
open('tabla.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 2)
