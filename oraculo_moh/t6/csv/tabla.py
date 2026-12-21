# La tabla por función del informe, de las filas T6 del CSV (prueba o motivo abreviado).
import csv, re
CSV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
rows = list(csv.DictReader(open(CSV, encoding='utf-8', newline='')))
out = ['| Función | Método | Resultado | Prueba o motivo | Commit |', '|---|---|---|---|---|']
def corto(r):
    p, e = r['prueba'], r['excepcion']
    if e:
        if e.startswith('sin ejecutar'): return 'sin ejecutar: ninguna llamada en las 28 corridas'
        m = e.split(':')[0]
        resto = e[len(m)+1:].strip()
        resto = resto.split('. ')[0]
        if len(resto) > 110: resto = resto[:107].rsplit(' ', 1)[0] + '…'
        return f'{m}: {resto}'
    t = []
    for m in re.finditer(r'(t6_m05|t6_carga)\.rs::(\w+) \((\d+) llamadas', p):
        t.append(('t6_carga.rs::' if m.group(1) == 't6_carga' else '') + f'{m.group(2)} ({m.group(3)} llamadas)')
    if 'guiones_eventos' in p:
        m = re.search(r'de sus (\d+) llamadas, (\d+) \(en (\d+) corridas\)', p)
        if m: t.append(f'guiones_eventos y guiones_estado ({m.group(2)} de {m.group(1)} llamadas, {m.group(3)} corridas)')
    m = re.search(r'replay oraculo \((\d+)', p)
    if m: t.append(f'replay oraculo ({m.group(1)} antes de diferir)')
    return '; '.join(t)
for r in rows:
    if r['tanda'] != 'T6': continue
    res = r['resultado'] or 'excepción'
    out.append(f"| `{r['funcion']}` | {r['metodo']} | {res} | {corto(r)} | {r['commit'] or '—'} |")
open(r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/csv/tabla.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 2)
