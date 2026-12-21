# clasificar.py: rellena las filas T10 de funciones.csv (ejecucion, resultado, prueba, commit, excepcion).
import csv, io, sys
CSV = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/funciones.csv'
T10 = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t10/'
CORRIDAS = [('s11b','shell_1_1'),('t1','shell_opciones'),('t2','shell_guerra'),('t3','shell_titulo'),
  ('v1','shell_vuelta_continuar'),('v2','shell_vuelta_repetir'),('v3','shell_vuelta_pregunta'),('v4','shell_vuelta_incompleto'),
  ('v5','shell_vuelta_abandono'),('v6','shell_vuelta_1_3'),('v7','shell_vuelta_8_2'),('v8','shell_vuelta_medalla'),
  ('v9','shell_vuelta_campana'),('v10','shell_vuelta_registro'),('v11','shell_vuelta_guardar')]
cov = {}
for d, n in CORRIDAS:
    for l in open(T10 + d + '/cobertura.txt', encoding='utf-8'):
        if l.startswith('#'): continue
        f, k, p, _ = l.rstrip('\n').split('\t')
        if int(k) > 0:
            cov.setdefault(f, []).append((n, int(k), int(p)))
def ejec(f):
    c = cov.get(f)
    if not c:
        return 'ninguna llamada en las 15 corridas de nativo_shell'
    c = sorted(c, key=lambda x: -x[1])
    tot = sum(x[1] for x in c)
    ll = lambda k: f'{k} llamada' + ('' if k == 1 else 's')
    s = f'{c[0][0]}: {ll(c[0][1])}, primera en el paso {c[0][2]} ({ll(tot)} en {len(c)} corrida' + ('' if len(c) == 1 else 's') + ')'
    for n, k, _ in c[1:9]:
        s += f'; {n}: {k}'
    return s
NOCORRE = 'sin ejecutar: ninguna llamada en las 15 corridas de nativo_shell'
REPLAY = 'tools/replay oraculo::grabaciones/oraculo/shell_*.estado'
QUE = ('pantalla, elemento, opción, lanzado, progreso y opciones por fotograma iguales al nativo en las corridas en que '
       'corre (las de shell_opciones, shell_guerra y shell_vuelta_guardar, salvo el cursor de las opciones, de cargar y '
       'de guardar, divergencias declaradas)')
P = ('P: lo que dibuja o suena no se compara: el oráculo de la shell compara el estado de los menús, el progreso y '
     'las opciones por fotograma, no la imagen ni los sonidos (no hay comparador P de la shell)')
DIBUJO = ('solo cambia lo que se ve (imágenes ocultas, textos o posiciones), que el oráculo de la shell no compara '
          '(no hay comparador P de la shell); pendiente sin fallo')
VIDEO = ('vídeo: el nativo no decodifica STR y cada vídeo acaba en su primer fotograma (tools/nativo/README.md); el '
         'oráculo contesta igual al port, así que la lectura y la imagen del vídeo no se comparan')
FALTA = ('divergencia declarada «Pantallas de la shell que faltan» (docs/divergencias.md): el port monta los datos de '
         'la pantalla pero no la tiene')
TARJETA = ('divergencia declarada «Partidas guardadas» (docs/divergencias.md): sin tarjeta ni su lista de bloques; en '
           'shell_guerra y shell_vuelta_guardar el nativo deja el cursor en el aviso de que no hay tarjeta (m_load_null, '
           'm_save_null) y el port en la primera casilla, y el port apunta el progreso al pedir guardar (como el '
           'original al escribir, STEP_TRANSFER), el nativo no; al continuar quedan iguales')
TEST = {
 'StrCmpNoCase': ('str_cmp_no_case', '60000 llamadas: iguales sin distinguir mayúsculas, y la comparación del port en cada llamadora (eq_ignore_ascii_case en Rsc::find, == en Menus::buscar, enlazar y elemento) decide lo mismo'),
 'FindMenuByName': ('find_menu_by_name', '454 llamadas: la pantalla que devuelve, por su nombre'),
 'FindItemByName': ('find_item_by_name', '680 llamadas: el elemento que devuelve, por su nombre'),
 'Eval_FormatNumber': ('format_number', 'el texto que escribe'),
 'PmEval_FormatNumber': ('format_number', 'el texto que escribe'),
 'Vab_TonePitch': ('vab_tone_pitch', '3840 llamadas: el tono de cada onda de Shell.VAB'),
 'ColorPulse_Step': ('color_pulse_step', '976 llamadas: color, valores, pasos, posición y sentido tras el paso'),
 'ColorPulse_Setup': ('color_pulse_step', 'sus valores y pasos, en las llamadas de ColorPulse_Step con pos 0 (la llama ella)'),
 'File_MakePath': ('file_make_path', '103 llamadas: la ruta lleva al mismo archivo del disco que el nombre en el port'),
}
IGUAL_T = {
 'AudioMenu_Create','AudioMenu_OnEnter','AudioMenu_OnCommand','AudioMenu_OnInput','BriefMenu_Create','BriefMenu_OnEnter',
 'BriefMenu_OnCommand','BriefMenu_OnInput','CommendMenu_Create','CommendMenu_OnEnter','CommendMenu_OnCommand',
 'CommendMenu_OnInput','EvalMenu_Create','EvalMenu_OnEnter','EvalMenu_OnCommand','EvalMenu_OnInput','Any','Any4',
 'SetCurMenu','Next','Prev','Left','Right','MedalsMenu_Create','MedalsMenu_OnEnter','MedalsMenu_OnCommand',
 'MedalsMenu_OnInput','Menu_New','MenuItem_New','Menu_SyncSelection','Menu_RunFrame','MissionMenu_Create',
 'MissionMenu_OnEnter','MissionMenu_OnCommand','MissionMenu_OnInput','Mission_ShowLevels','Mission_ShowMissions',
 'Mission_Refresh','MovieMenu_Create','MovieMenu_OnEnter','MovieMenu_OnCommand','Movie_HasBriefItem',
 'Movie_HasGalleryItem','Pad_Update','Pad_Pressed','PmEvalMenu_Create','PmEvalMenu_OnEnter','PmEval_PickMedal',
 'PmEvalMenu_OnCommand','PmEvalMenu_OnInput','PostMisMenu_Create','PostMisMenu_OnEnter','PostMis_EnableItem',
 'PostMis_Setup','PostMisMenu_OnCommand','PostMisMenu_OnInput','Fade_StartIn','Fade_StartOut','Screen_Enter',
 'shell_entry','Shell_Init','TitleMenu_OnEnter','TitleMenu_OnCommand','TitleMenu_OnInput','WarMenu_Create',
 'WarMenu_OnEnter','WarMenu_OnCommand','WarMenu_OnInput','OptionMenu_Create',
 # V que compara la traza de la shell (campos del progreso).
 'Menu_ResolveLinks','Mission_LevelState','PmEval_ShowOverall','Progress_Update','Progress_NextLevel',
 'Progress_SaveWeapons','Progress_AddStats','Progress_AwardMedals','Progress_CompleteMission','GameOpts_HasCheat',
 'Progress_MissionCheatEarned','Progress_MedalMask','Opts_SetDefaults','MisTbl_Init','Opts_NewGame','Game_SetLaunch',
}
NOTA_T = {
 'TitleMenu_OnCommand': 'las opciones 4 y 5 (dos jugadores, galería), deshabilitadas en el port (divergencia declarada), no se recorren',
 'TitleMenu_OnInput': 'las opciones 4 y 5 (dos jugadores, galería), deshabilitadas en el port (divergencia declarada), no se recorren',
 'Mission_ShowLevels': 'se comparan los niveles que se pueden elegir (la fila y sus opciones, shell_vuelta_registro); las imágenes y estrellas, no (dibujo)',
 'Mission_ShowMissions': 'se comparan las misiones que se pueden elegir (shell_vuelta_registro); las imágenes, no (dibujo)',
 'Mission_Refresh': 'se compara lo que se puede elegir; las imágenes, no (dibujo)',
 'Menu_ResolveLinks': 'los enlaces, por las pantallas a las que lleva cada elemento al aceptar o volver',
 'Mission_LevelState': 'los niveles abiertos: los que se pueden elegir en el registro (shell_vuelta_registro) y el progreso (misiones)',
 'PmEval_ShowOverall': 'la nota (nota=, g_OverallRating) en las 11 corridas de vuelta',
 'Progress_Update': 'misiones, totales, niveles, medallas, trucos, abiertos y razon',
 'Progress_NextLevel': 'niveles (g_Missions[].level), en_curso y misiones (abiertos)',
 'Progress_SaveWeapons': 'misiones (la munición y la salud del nivel siguiente)',
 'Progress_AddStats': 'totales y misiones (la nota)',
 'Progress_AwardMedals': 'medallas, trucos y abiertos (shell_vuelta_medalla, shell_vuelta_campana)',
 'Progress_CompleteMission': 'misiones (done) y trucos',
 'GameOpts_HasCheat': 'trucos (la llama Progress_MissionCheatEarned)',
 'Progress_MissionCheatEarned': 'trucos y los vídeos que elige la evaluación',
 'Progress_MedalMask': 'medallas y los vídeos de medalla (shell_vuelta_campana)',
 'Opts_SetDefaults': 'musica, efectos, estereo, fondo, abiertos, escenarios, totales y misiones desde el primer fotograma',
 'Opts_NewGame': 'misiones, totales, en_curso y niveles de la partida nueva',
 'MisTbl_Init': 'los niveles por misión y sus ranuras, por niveles, misiones y lo lanzado',
 'Game_SetLaunch': 'lanzar, mision y nivel',
}
INAL = 'inalcanzable: ningún elemento de las pantallas del disco tiene el estilo {} (los de Shell.rsc: 0, 4, 5, 6, 8, 11, 12, 13, 14 y 15); ' + P
EXC = {
 'MenuItem_DrawStyle1': INAL.format(1), 'MenuItem_DrawStyle2': INAL.format(2), 'MenuItem_DrawStyle3': INAL.format(3),
 'MenuItem_DrawStyle9': INAL.format(9), 'MenuItem_DrawStyle10': INAL.format(10),
 'MenuItem_DrawStyle11': NOCORRE + ': el estilo 11 solo está en m_ctrl (opciones de mando), ' + FALTA.split(':')[0] + ' (su entrada de m_option está deshabilitada en el port y el nativo no llega sin pasar por contraseñas); ' + P,
 'MenuItem_DrawStyle15': NOCORRE + ': el estilo 15 solo está en m_secret (trucos), ' + FALTA.split(':')[0] + '; ' + P,
 'Menu_DrawOverlay': NOCORRE + ': solo dibuja el primer plano (REC_OVERLAY) de una pantalla, y ninguna de las recorridas en las 15 corridas lo tiene; no se ha buscado cuál lo tiene; ' + P + '; pendiente sin fallo',
 'Movie_OnDecoded': NOCORRE + ': ' + VIDEO,
 'Movie_DrawBorder': NOCORRE + ': el marco se dibuja en cada cuadro decodificado del vídeo; ' + VIDEO,
 'Brief_SetImages': DIBUJO, 'Commend_ShowPage': DIBUJO, 'Commend_ShowMedals': DIBUJO, 'Eval_ShowGunEval': DIBUJO,
 'Eval_ShowFavWeapon': DIBUJO, 'Eval_FormatStats': DIBUJO, 'PmEval_ShowResult': DIBUJO, 'PmEval_ShowComplete': DIBUJO,
 'PmEval_ShowGunEval': DIBUJO, 'PmEval_ShowMission': DIBUJO, 'PmEval_ShowFavWeapon': DIBUJO,
 'PmEval_FormatStats': DIBUJO, 'War_ShowPrompt': DIBUJO, 'Mission_HideAll': DIBUJO, 'Mission_LevelStars': DIBUJO,
 'CalibMenu_Create': FALTA, 'ConfigMenu_Create': FALTA, 'CtrlMenu_Create': FALTA, 'DevMenu_Create': FALTA + ' (el menú de desarrollo)',
 'DwiEmpMenu_Create': FALTA, 'EnigmaMenu_Create': FALTA, 'GalleryMenu_Create': FALTA,
 'Title_EnableItems': 'divergencia declarada «Pantallas de la shell que faltan»: el port deshabilita las opciones 4 y 5 del título (dos jugadores, galería), que el original habilita; las demás se comparan (shell_opciones, shell_titulo)',
 'OptionMenu_OnEnter': 'divergencia declarada «Pantallas de la shell que faltan»: el nativo entra con el cursor en contraseñas y el port en sonido, porque deshabilita contraseñas, trucos y mando (shell_opciones); a dónde lleva cada opción que tiene el port es igual',
 'OptionMenu_OnCommand': 'divergencia declarada «Pantallas de la shell que faltan»: con contraseñas, trucos y mando deshabilitados en el port, el cursor de m_option no coincide (shell_opciones); salir a sonido, créditos y título es igual',
 'OptionMenu_OnInput': 'divergencia declarada «Pantallas de la shell que faltan»: con contraseñas, trucos y mando deshabilitados en el port, el cursor de m_option no coincide (shell_opciones); salir a sonido, créditos y título es igual',
 'LoadMenu_Create': TARJETA, 'LoadMenu_OnEnter': TARJETA, 'LoadMenu_OnCommand': TARJETA, 'Load_Step': TARJETA,
 'LoadMenu_OnInput': TARJETA, 'SaveMenu_Create': TARJETA, 'SaveMenu_OnEnter': TARJETA, 'SaveMenu_OnCommand': TARJETA,
 'Save_Step': TARJETA, 'SaveMenu_OnInput': TARJETA,
 'Load_ApplyGame': NOCORRE + ': sin tarjeta de memoria en el modelo del nativo no se carga ninguna partida; ' + TARJETA.split(':')[0],
 'Save_MakeTitle': NOCORRE + ': sin tarjeta de memoria en el modelo del nativo no se llega a guardar; ' + TARJETA.split(':')[0],
 'Movie_StartStream': VIDEO, 'Movie_NextFrame': VIDEO,
 'MovieMenu_OnLeave': 'solo para la lectura del vídeo, que no se compara (' + VIDEO + ')',
 'Movie_PollSkip': NOCORRE + ': el vídeo del nativo acaba en su primer fotograma, antes de mirar el mando (tools/nativo/README.md)',
 'Movie_DecodeFrame': 'sin datos: el nativo no decodifica STR (DecDCTvlc no hace nada, tools/nativo/README.md); sus llamadas no traen fotogramas que comparar',
 'Menu_FreeAll': 'sus efectos son de después de lanzar (Shell_Exit): el oráculo compara hasta que la shell lanza; al volver, el port vuelve a montar las pantallas (Shell::volver), como empiezan las corridas shell_vuelta_*',
 'Shell_Exit': 'sus efectos son de después de lanzar: el oráculo compara hasta que la shell lanza la partida',
 'MenuActor_New': 'divergencia declarada «La shell» (docs/divergencias.md): el port no monta los actores ni los modelos 3D de la shell',
 'MenuModel_New': 'divergencia declarada «La shell» (docs/divergencias.md): el port no monta los actores ni los modelos 3D de la shell',
 'Model_Create': 'divergencia declarada «La shell» (docs/divergencias.md): la shell del port no carga ni dibuja sus modelos 3D; sin prueba por llamada',
 'Model_Load': 'divergencia declarada «La shell» (docs/divergencias.md): la shell del port no carga ni dibuja sus modelos 3D; sin prueba por llamada',
 'ModelAnim_AddFrame': 'divergencia declarada «La shell» (docs/divergencias.md): la shell del port no carga ni dibuja sus modelos 3D; sin prueba por llamada',
 'Model_AddAnim': 'divergencia declarada «La shell» (docs/divergencias.md): la shell del port no carga ni dibuja sus modelos 3D; sin prueba por llamada',
 'MenuImage_New': 'comparado en parte: las opciones de cada elemento se recorren en las 15 corridas (opcion=); la imagen, su posición y su aspecto no se comparan (dibujo); pendiente sin fallo',
 'MenuMovie_New': 'comparado en parte: a qué pantalla se pasa tras cada vídeo se compara; qué archivo se reproduce no (vídeo, ' + VIDEO.split(':',1)[0] + '); pendiente sin fallo',
 'Menu_Parse': 'comparado en parte: los nombres de pantallas y elementos (find_menu_by_name, find_item_by_name), los enlaces y las opciones al recorrerlas (replay oraculo); posiciones, imágenes y estilos no (dibujo); sin prueba por llamada (el guion entero no cabe en el vector); pendiente sin fallo',
 'Menu_ParseRsc': 'comparado en parte, como Menu_Parse (lo llama tras leer el guion del .rsc): nombres, enlaces y opciones; posiciones, imágenes y estilos no; pendiente sin fallo',
 'File_Load': 'sin prueba por llamada: el vector trae 32 bytes de lo leído; el port lee el disco con su lector ISO 9660 (crate disc) y llega a los mismos archivos (file_make_path); pendiente sin fallo',
 'File_Read': 'sin prueba por llamada: el vector trae 32 bytes de lo leído; el port lee el disco con su lector ISO 9660 (crate disc) y llega a los mismos archivos (file_make_path); pendiente sin fallo',
 'Rsc_Load': 'sin prueba por llamada: el índice del .rsc no cabe en el vector; lo que se monta con él (pantallas, imágenes, el banco de efectos) sí: find_menu_by_name, vab_tone_pitch; pendiente sin fallo',
 'Rsc_Find': 'sin prueba por llamada: la entrada que devuelve no se compara; sus comparaciones de nombres (StrCmpNoCase desde Rsc_Find) sí, en str_cmp_no_case, y deciden como Rsc::find (sin distinguir mayúsculas, la primera); pendiente sin fallo',
}
f = open(CSV, encoding='utf-8', newline='')
texto = f.read(); f.close()
rows = list(csv.DictReader(io.StringIO(texto)))
campos = list(rows[0].keys())
cuenta = {}
for r in rows:
    if r['tanda'] != 'T10':
        continue
    fn = r['funcion']
    r['ejecucion'] = ejec(fn)
    r['commit'] = ''
    corre = fn in cov
    nin = r['equivalente_port'].strip() == 'ninguno'
    res, pr, ex = '', '', ''
    if nin:
        ex = 'sin equivalente en el port: ' + r['notas'].strip()
        if not corre:
            ex = NOCORRE + '; ' + ex
    elif fn in TEST:
        t, q = TEST[fn]
        res, pr = 'igual', f'tools/oraculo/tests/t10_shell.rs::{t} ({q})'
    elif fn in EXC:
        ex = EXC[fn]
        if not corre and not ex.startswith('sin ejecutar'):
            ex = NOCORRE + '; ' + ex
    elif fn in IGUAL_T:
        assert corre, fn
        res = 'igual'
        pr = f'{REPLAY} ({NOTA_T[fn]})' if fn in NOTA_T else f'{REPLAY} ({QUE})'
    elif r['metodo'] == 'P':
        ex = P if corre else NOCORRE + '; ' + P
        if fn.startswith('Movie_'):
            ex = ex + '; ' + VIDEO
    else:
        print('SIN DECIDIR', fn, r['metodo'], corre); continue
    r['resultado'], r['prueba'], r['excepcion'] = res, pr, ex
    cuenta[res or 'excepcion'] = cuenta.get(res or 'excepcion', 0) + 1
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in texto[:5000] else '\n')
w.writeheader(); w.writerows(rows)
open(CSV, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(cuenta)
