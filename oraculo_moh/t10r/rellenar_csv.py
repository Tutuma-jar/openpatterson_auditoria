# T10R: rellena revision_excepcion de las excepciones de T10 (y deja revisada_por vacío: VEREDICTO SE REHACE).
import csv, re, sys, shutil
p = sys.argv[1]
shutil.copy(p, sys.argv[2])  # copia de antes
rows = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
campos = list(rows[0].keys())
G = {
 'sin equivalente en el port': 'el port no tiene esa función ni lógica propia que comparar (pantalla que falta, modelos y actores, '
   'memoria, SDK, OT o tarjeta); comprobado en muestra con el decomp y el port',
 'P: lo que dibuja': 'P sin comparador de la shell: lo que decide qué se elige o se lanza sí está en la traza; lo que se ve o suena no',
 'divergencia declarada': 'la divergencia está en docs/divergencias.md y las diferencias de shell_opciones, shell_guerra y '
   'shell_vuelta_guardar son solo de ella (cursor de m_option, m_load y m_save; niveles hasta continuar)',
 'solo cambia lo que se ve': 'solo oculta imágenes, escribe textos o mueve estrellas; sin comparador P de la shell; pendiente sin fallo',
 'inalcanzable': 'ningún elemento de Shell.rsc tiene ese estilo y la función no corre en las 15 corridas',
 'vídeo': 'el nativo no decodifica STR (tools/nativo/README.md); a qué pantalla se pasa tras cada vídeo sí se compara',
 'el nativo no decodifica': 'el nativo no decodifica STR (tools/nativo/README.md); a qué pantalla se pasa tras cada vídeo sí se compara',
 'sin prueba por llamada': 'lo que lee se compara por lo que se monta con ello (nombres, enlaces, opciones, banco de sonidos); pendiente sin fallo',
 'comparado en parte': 'lo que lee se compara por lo que se monta con ello (nombres, enlaces, opciones, banco de sonidos); pendiente sin fallo',
 'sus efectos son de después': 'sus efectos son de después de lanzar, fuera de lo que compara la shell; al volver se monta todo de nuevo',
}
ESP = {
 'FindOptionU': 'el port indexa las opciones (opciones.get); su efecto (qué imágenes de mission_menu se ven) es solo dibujo',
 'FindOption': 'el port indexa las opciones; cuál queda elegida entra en la traza (opcion=)',
 'FindItemById': 'el port indexa los elementos; cuál queda elegido entra en la traza (cursor=)',
 'Snd_SetCdVolume': 'sin equivalente y P (volumen del CD al iniciar el sonido, Snd_Init); la cita a «Opciones de sonido» '
   'no dice lo de la música (observación del informe)',
 'Sfx_AllocVoice': 'P sin comparador; el fallo del nativo que la dejaba en -1 (ee65cd5) es real (medido) pero ninguna prueba lo ve (B1)',
 'PlaySfx_AllocVoice': 'P sin comparador; el fallo del nativo que la dejaba en -1 (ee65cd5) es real (medido) pero ninguna prueba lo ve (B1)',
}
n = 0
for r in rows:
    if r['tanda'] != 'T10':
        continue
    r['revisada_por'] = ''
    if r['resultado'] == 'igual':
        r['revision_excepcion'] = ''
        continue
    e = re.sub(r'^sin ejecutar: [^;]*; ', '', r['excepcion'])
    g = next((v for k, v in G.items() if k in e[:80]), None)
    assert g, r['funcion']
    nc = 'no corre (comprobado en las 15 coberturas); ' if r['ejecucion'].startswith('ninguna') else ''
    r['revision_excepcion'] = 'aceptada (T10R 1.ª): ' + nc + ESP.get(r['funcion'], g)
    n += 1
w = csv.DictWriter(open(p, 'w', encoding='utf-8', newline=''), fieldnames=campos, lineterminator='\n')
w.writeheader(); w.writerows(rows)
print('rellenadas', n)
