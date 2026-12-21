# csv_t9r8_ok.py (T9R 8.ª, con el criterio de bloqueantes): revisada_por = T9R en las 223 filas T9; tandas.csv: T9 = OK.
import csv, io
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
p = R + r'\funciones.csv'
txt = open(p, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
n = 0
for f in filas:
    if f['tanda'] == 'T9':
        f['revisada_por'] = 'T9R'; n += 1
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=list(filas[0].keys()), lineterminator='\r\n' if '\r\n' in txt else '\n')
w.writeheader(); w.writerows(filas)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
t = R + r'\tandas.csv'
s = open(t, encoding='utf-8', newline='').read()
s2 = s.replace('T9,M08 M09,T9.md,T9R.md,SE REHACE,', 'T9,M08 M09,T9.md,T9R.md,OK,', 1)
assert s2 != s
open(t, 'w', encoding='utf-8', newline='').write(s2)
print('revisada_por = T9R en', n)
