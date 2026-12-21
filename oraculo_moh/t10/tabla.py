import csv
CSV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
def corto(r):
    e = r['excepcion']
    if r['resultado']:
        p = r['prueba']
        if p.startswith('tools/replay'):
            return 'igual', '`replay oraculo` (shell_*)'
        return 'igual', '`' + p.split(' (')[0] + '`'
    pre = 'no corre; ' if e.startswith('sin ejecutar') else ''
    if 'sin equivalente' in e: return 'excepción', pre + 'sin equivalente en el port'
    if 'inalcanzable' in e: return 'excepción', pre + 'inalcanzable: estilo sin elementos en el disco'
    if '«Partidas guardadas»' in e: return 'excepción', pre + 'declarada: sin tarjeta'
    if '«Pantallas de la shell que faltan»' in e: return 'excepción', pre + 'declarada: pantalla que falta'
    if '«La shell»' in e: return 'excepción', pre + 'declarada: sin modelos 3D ni actores'
    if 'vídeo' in e or 'STR' in e: return 'excepción', pre + 'vídeo: el nativo no decodifica'
    if e.startswith('P:') or 'P: lo que' in e: return 'excepción', pre + 'P sin comparador de la shell'
    if 'solo cambia lo que se ve' in e: return 'excepción', 'solo dibujo; pendiente sin fallo'
    if 'comparado en parte' in e: return 'excepción', 'comparado en parte; pendiente sin fallo'
    if 'sin prueba por llamada' in e: return 'excepción', 'sin prueba por llamada; pendiente sin fallo'
    if 'después de lanzar' in e: return 'excepción', 'efectos tras lanzar, fuera de la comparación'
    if 'sin datos' in e: return 'excepción', 'vídeo: el nativo no decodifica'
    return 'excepción', e[:60]
print('| función | módulo | método | resultado | prueba o motivo | commit |')
print('|---|---|---|---|---|---|')
for r in csv.DictReader(open(CSV, encoding='utf-8')):
    if r['tanda'] != 'T10': continue
    res, p = corto(r)
    print(f"| {r['funcion']} | {r['modulo']} | {r['metodo']} | {res} | {p} | {r['commit'] or '—'} |")
