import csv, re
P='C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
out=['## Tabla por función','','La prueba, abreviada: el nombre es de `tools/oraculo/tests/t4_m04.rs`, y el texto entero está en la columna `prueba` o `excepcion` del CSV.','','| Función | Método | Resultado | Prueba o motivo | Commit |','|---|---|---|---|---|']
for r in csv.DictReader(open(P,encoding='utf-8')):
    if r['tanda']!='T4': continue
    p=r['prueba']; e=r['excepcion']
    if r['resultado']:
        tests=re.findall(r't4_m04\.rs::(\w+)',p)
        m=re.search(r'\((\d+) llamadas comparadas\)',p)
        txt=', '.join(dict.fromkeys(tests))
        if m: txt+=f' ({m.group(1)} llamadas)'
        m2=re.search(r'(\d+) llamadas del nativo antes de la primera diferencia',p)
        if m2: txt=(txt+'; ' if txt else '')+f'replay oraculo ({m2.group(1)} llamadas antes de diferir)'
        if r['funcion']=='AnimCmd_PlaySound': txt='replay oraculo, sonidos (145 llamadas antes de diferir)'
        res=r['resultado']
    else:
        res='excepción'
        if e.startswith('inalcanzable') or 'inalcanzable' in e: txt='inalcanzable (ordenes_sin_uso)'
        elif e.startswith('sin ejecutar') or 'sin ejecutar' in e[:60]: txt='sin ejecutar (0 llamadas)'
        elif e.startswith('solo corre'): txt='solo después de que el soldado difiera'
        elif 'Se dibuja el nivel entero' in e: txt='divergencia «Se dibuja el nivel entero»'
        elif 'vacía' in e: txt='vacía en el original'
        elif e.startswith('P:'): txt='P sin comparador (dibujo)'
        else: txt=e[:60]
    out.append(f"| `{r['funcion']}` | {r['metodo']} | {res} | {txt} | {r['commit']} |")
open('informe_tabla.md','w',encoding='utf-8').write('\n'.join(out)+'\n\n')
print(len(out)-6)
