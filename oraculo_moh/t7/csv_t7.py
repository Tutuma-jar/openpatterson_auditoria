# Rellena las filas T7 de funciones.csv: ejecucion, resultado, prueba, commit, excepcion. No toca nada más.
import csv, json, os, io
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\funciones.csv'
B = os.path.dirname(os.path.abspath(__file__))
ej = json.load(open(os.path.join(B, 'ejecucion.json'), encoding='utf-8'))
T = 'tools/oraculo/tests/t7_m06.rs::'
def t(*n): return '; '.join(T + x for x in n)
CERO = 'sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohete_7_1)'
IMG = 'P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos pedidos (informes/N3.md); no pide sonidos'
SPU = 'P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pedidos (informes/N3.md)'
CD = 'P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs) y el comparador P solo compara los sonidos pedidos'
D = {
 # restos
 'Debris_Draw': ('', '', '', IMG + '; lo que dibuja (los trozos y su humo) lo comparan ' + t('debris_actualizar', 'debris_crear')),
 'Debris_UpdateParts': ('igual', t('debris_actualizar') + ' (21487 llamadas, todas las de las grabaciones)', '', ''),
 'Debris_Update': ('arreglado', t('debris_empiezan_el_paso_siguiente', 'debris_se_borran', 'debris_actualizar'), 'c8476ff', ''),
 'Debris_Create': ('arreglado', t('debris_crear') + ' (418 llamadas, 34 rechazadas en LEVEL2P)', 'c8476ff', ''),
 'SmokeObj_DrawPuffs': ('', '', '', CERO + '; solo la usa SmokeObj_Draw; P: dibujo'),
 'SmokeObj_Draw': ('', '', '', CERO + '; P: dibujo del humo de SmokeSource; divergencia declarada «Las explosiones de los guiones»: las fuentes de humo (efecto 2) no se crean'),
 'SmokeObj_Update': ('', '', '', CERO + '; solo la crea SmokeSource_Create (efecto 2 de Entity_SpawnEffect); divergencia declarada «Las explosiones de los guiones»: las fuentes de humo (efecto 2) no se crean'),
 'SmokeObj_Create': ('', '', '', CERO + '; solo la llama SmokeSource_Create (debris.c:538); divergencia declarada «Las explosiones de los guiones»: las fuentes de humo (efecto 2) no se crean'),
 'SmokeSource_Update': ('', '', '', CERO + '; solo la crea el efecto 2 de Entity_SpawnEffect (event.c:148); divergencia declarada «Las explosiones de los guiones»: las fuentes de humo (efecto 2) no se crean'),
 'SmokeSource_Create': ('', '', '', CERO + '; solo la llama el efecto 2 de Entity_SpawnEffect (event.c:148); divergencia declarada «Las explosiones de los guiones»: las fuentes de humo (efecto 2) no se crean'),
 # casquillos
 'DelayedSound_Update': ('igual', t('delayed_sound_update') + ' (2956 que descuentan y 204 que suenan, con el Sound_Play del nativo; el tono, del DelayedSound_Create del nativo)', '', ''),
 'DelayedSound_Create': ('igual', t('delayed_sound_create') + ' (205 llamadas; ninguna con 5 a la vez)', '', ''),
 # explosión
 'inl_DistAbs': ('igual', t('inl_dist_abs'), '', ''),
 'inl_SetupSprite': ('', '', '', IMG + '; las imágenes que coloca las comparan ' + t('explosion_crear', 'explosion_actualizar_imagenes')),
 'Explosion_Draw': ('', '', '', IMG + '; las imágenes que dibuja las comparan ' + t('explosion_crear', 'explosion_actualizar_imagenes')),
 'Explosion_UpdateParts': ('igual', t('explosion_actualizar_imagenes') + ' (1479 llamadas, todas las de las grabaciones)', '', ''),
 'Explosion_Update': ('arreglado', t('explosion_dano_y_temblor', 'explosion_luz_y_estelas'), '2167477; 28689db', ''),
 'Explosion_OnDelete': ('', '', '', 'solo libera la memoria del modelo (FreeRenderObject, free) y borra el objeto (SimpleObjectDeleteHandler): el port no reserva memoria; cuándo se acaba la explosión (el grupo deja de estar en state 1) lo compara ' + t('explosion_actualizar_imagenes')),
 'inl_SetHitNormal': ('igual', t('inl_set_hit_normal'), '', ''),
 'Explosion_Create': ('arreglado', t('explosion_crear') + ' (también el largo de las estelas, var0)', '28689db', ''),
 # fundidos
 'ScreenFade_Update': ('igual', t('fundidos_de_pantalla') + ' (38 de InitNewLife, con FundidoVida, y 11 de la muerte, con el contador del juego, avanzar_fundido_muerte y color_fundido_muerte: los pasos que duran y el color con que se dibujan, de la traza del nativo; 1265 pasos)', '', ''),
 'ScreenFade_Draw': ('', '', '', IMG + '; el fundido lo lleva la app (crates/app/src/hud.rs)'),
 'ScreenFade_Find': ('', '', '', 'su único efecto es impedir la pausa mientras hay un fundido (main_loop.c:729, Pause_Update); el port lo decide en la app (App::fundiendo) y el oráculo no corre la app ni pausa'),
 'ScreenFade_Create': ('arreglado', t('fundidos_de_pantalla') + ' (los 49 que crea el nativo y ninguno en las 2 grabaciones LEVEL2P, cuyo InitNewLife no lo crea)', 'f422602', ''),
 'ScreenFlash_Update': ('', '', '', CERO + '; solo la crea el efecto 4 de Entity_SpawnEffect (event.c:162); P: presentación (destello)'),
 'ScreenFlash_Draw': ('', '', '', CERO + '; P: dibujo del destello del efecto 4 de Entity_SpawnEffect'),
 'ScreenFlash_Create': ('', '', '', CERO + '; solo la llama el efecto 4 de Entity_SpawnEffect (event.c:162); P: presentación (destello)'),
 # indicador de golpes
 'HitIndicator_InitQuad': ('', '', '', IMG + '; arma las primitivas del HUD al cargar el nivel'),
 'HitIndicator_InitArrows': ('', '', '', IMG + '; arma las primitivas de las flechas al cargar el nivel'),
 'HealthRing_Init': ('', '', '', IMG + '; arma el anillo de salud al cargar el nivel'),
 'HitIndicator_SetQuad': ('', '', '', IMG + '; coloca la aguja del indicador cada fotograma'),
 'HitIndicator_Draw': ('', '', '', IMG + '; además descuenta las flechas (g_HitBlink*) en g_FrameSteps + 1 por fotograma, el port en 1 por paso (Jugador::descontar_avisos): valen lo mismo cuando se dibujan, pero la traza por paso no lo compara'),
 'HitIndicator_Show': ('arreglado', t('hit_indicator_show') + ' (224 llamadas con la flecha que enciende el nativo; la resta en 16.16 de hit_indicator.c:242-244, que estos datos no distinguen)', '3ad29e3', ''),
 # música
 'Music_AllocSpu': ('', '', '', CD),
 'Music_OnTransfer': ('', '', '', CD),
 'Music_OnIrq': ('', '', '', CD),
 'Music_Start': ('', '', '', CD),
 'Music_Rewind': ('', '', '', CERO + '; ' + CD),
 'Music_KeyOn': ('', '', '', CD),
 'Music_Stop': ('', '', '', CD),
 # panel
 'Panel_Create': ('', '', '', CERO + '; solo lo crea el menú de pausa (las grabaciones no pausan); P: dibujo'),
 'Panel_DrawAll': ('', '', '', IMG + '; sin paneles en las grabaciones (solo el de la pausa)'),
 'Panel_Free': ('', '', '', CERO + '; solo al cerrar la pausa; P: dibujo'),
 'Panel_SetPos': ('', '', '', CERO + '; solo el menú de pausa; P: dibujo'),
 'Panel_SetSize': ('', '', '', CERO + '; solo el menú de pausa; P: dibujo'),
 'Panel_SetColor': ('', '', '', CERO + '; solo el menú de pausa; P: dibujo'),
 # partículas
 'SpriteDesc_Init': ('', '', '', IMG + '; prepara la descripción de las imágenes (texturas y CLUT)'),
 'inl_ScaleRow': ('', '', '', IMG + '; escala la matriz de dibujo de una imagen'),
 'Sprite_Draw': ('', '', '', IMG),
 'Smoke_Init': ('igual', t('smoke_init') + ' (los 2 cohetes de cohete_7_1)', '', ''),
 'inl_AboveSq': ('', '', '', CERO + '; inalcanzable: solo la usa Smoke_Update con SMOKE_DRAG (0x8) y ningún emisor la pide (Rocket_Create da 2 y SmokeObj_Create 0x42)'),
 'Smoke_Update': ('arreglado', t('smoke_update') + ' (45 llamadas de cohete_7_1)', 'a11d508', ''),
 'Smoke_SetPos': ('igual', t('smoke_set_pos') + ' (el cohete lo mueve el juego, paso_proyectiles, y suelta el humo desde la posición del Smoke_SetPos del nativo; 45 pasos)', '', ''),
 'Sparks_Draw': ('', '', '', IMG + '; las chispas de los impactos solo se ven'),
 'Burst_Draw': ('', '', '', IMG + '; las estelas que dibuja las comparan ' + t('burst_create', 'explosion_luz_y_estelas')),
 'Sparks_Update': ('igual', t('chispas_de_los_impactos') + ' (808 grupos, 4033 pasos: vida y color de cada chispa)', '', ''),
 'Burst_Update': ('igual', t('explosion_luz_y_estelas') + ' (las estelas se ven mientras el nativo tiene vivo su Burst)', '', ''),
 'Sparks_Create': ('arreglado', t('chispas_de_los_impactos') + ' (808 grupos: base, punta y color de las 8 chispas, en 16.16)', '1fe7fe2', ''),
 'Sparks_Spawn': ('arreglado', t('chispas_de_los_impactos') + ' (808 grupos, con la dirección VectorNormalSS y la escala 0xC00)', '1fe7fe2', ''),
 'Smoke_SetTexture': ('', '', '', IMG + '; la textura del humo del cohete'),
 'Burst_Create': ('arreglado', t('burst_create') + ' (14 llamadas, 980 palabras)', 'c0c863f', ''),
 'Burst_Spawn': ('arreglado', t('burst_spawn', 'explosion_luz_y_estelas', 'explosion_crear'), '28689db; c0c863f', ''),
 # pantalla
 'Screen_ShowImage': ('', '', '', CERO + '; P: pantalla de imagen fija al acabar (presentación de la app)'),
 'Screen_FadeOut': ('', '', '', CERO + '; P: fundido a negro (presentación de la app)'),
 'LevelExit3_Stub': ('', '', '', CERO + '; vacía: nada que comparar'),
 'LevelExit4_Stub': ('', '', '', CERO + '; vacía: nada que comparar'),
 'LevelRun_Check': ('', '', '', 'devuelve siempre 1 (screen.c:183) y Level_Run corre el nivel; el port no tiene la llamada y siempre corre el nivel: nada que comparar'),
 'LevelNoRun_Stub': ('', '', '', CERO + '; vacía e inalcanzable: solo si LevelRun_Check da 0, y siempre da 1'),
 # sonido
 'Sound_Init': ('', '', '', SPU + '; prepara las voces al cargar'),
 'Sound_StopAll': ('', '', '', SPU),
 'Sound_FreeBanks': ('', '', '', CERO + '; ' + SPU),
 'inl_ObjOfPtr': ('', '', '', SPU + '; el objeto de una voz para seguirlo en Sound_Update'),
 'Sound_Update': ('', '', '', SPU + '; el volumen de cada voz sale de Sound_ToListener y Sound_CalcVolume, comparadas en ' + t('sound_to_listener', 'sound_calc_volume')),
 'Sound_FreeBank': ('', '', '', CERO + '; ' + SPU),
 'Sound_LoadBank': ('', '', '', SPU + '; lo que carga lo usa SoundBank_TonePitch, comparada en ' + t('sound_bank_tone_pitch')),
 'Sound_FindFreeVoice': ('', '', '', SPU + '; reparto de las 24 voces'),
 'Sound_StartVoice': ('', '', '', SPU),
 'Sound_Play': ('igual', 'replay oraculo (grabaciones/oraculo), comparador P (los sonidos pedidos por paso): 202 llamadas del nativo (de 4496 en las 23 grabaciones con P) antes de la primera diferencia de sonidos de su grabación (nivel_3_4 65, nivel_9_4 54, nivel_1_2 19, nivel_1_1 12, nivel_4_1 7, nivel_5_1 7, nivel_7_1 7 y otras 31 en 14 niveles), con los mismos sonidos pedidos; ' + t('delayed_sound_update', 'recarga_del_principio'), '', ''),
 'PlaySfx0': ('igual', t('play_sfx0') + ' (su única llamada, la entrada de nivel_9_4 en InitNewLife, paso 0: los argumentos del nativo frente al sonido que pide el mundo recién hecho; el comparador P no la ve, porque no pasa por Sound_Play)', '', ''),
 'Sound_PlayOnVoice': ('', '', '', CERO + '; ' + SPU),
 'Sound_FadeOutObj': ('', '', '', SPU + '; el apagado de las voces de un objeto'),
 'Sound_DetachObj': ('', '', '', SPU + '; suelta las voces de un objeto que se borra'),
 'Sound_StopVoice': ('', '', '', SPU),
 'Sound_KillVoice': ('', '', '', SPU),
 'SoundBank_TonePitch': ('igual', t('sound_bank_tone_pitch'), '', ''),
 'Sound_ResetBanks': ('', '', '', SPU),
 'Sound_Free': ('', '', '', CERO + '; ' + SPU),
 'Sound_ToListener': ('arreglado', t('sound_to_listener') + ' (23186 llamadas); ' + t('matriz_de_la_vista') + ' (la matriz de la vista: 1801 distintas)', '044ba6c', ''),
 'Sound_DistVolume': ('igual', t('sound_dist_volume') + ' (11560 llamadas)', '', ''),
 'Sound_CalcVolume': ('arreglado', t('sound_calc_volume') + ' (5004 llamadas)', '044ba6c', ''),
 # textos
 'Text_Clear': ('', '', '', 'solo al cargar el nivel (una vez por corrida, paso 1): vacía la lista de textos; el port crea los textos vacíos con el mundo (Guiones::new, Jugador::new): nada que comparar'),
 'Text_AddFading': ('igual', t('aviso_de_lo_cogido') + ' (18 avisos de lo cogido, creados por recogible::coger, hasta que se quitan)', '', ''),
 'Text_RemoveAt': ('igual', t('text_update_textos_de_guion', 'aviso_de_lo_cogido'), '', ''),
 'Text_RemoveById': ('', '', '', 'solo en vacío: quita el aviso anterior al coger otra cosa (el port lo sustituye, Aviso en coger); en las grabaciones solo pasa con dos recogidas en el mismo paso, donde quitarlo o dejarlo da el mismo aviso visible, y ninguna prueba lo distingue (' + t('aviso_de_lo_cogido') + ' no mira qué texto es)'),
 'Text_Update': ('arreglado', t('text_update_textos_de_guion', 'aviso_de_lo_cogido'), '5e77dfb', ''),
 'Text_Draw': ('', '', '', IMG + '; los textos que dibuja los comparan ' + t('text_update_textos_de_guion', 'aviso_de_lo_cogido')),
}
txt = open(R, encoding='utf-8', newline='').read()
filas = list(csv.DictReader(io.StringIO(txt)))
campos = list(filas[0].keys())
n = 0
for f in filas:
    if f['tanda'] != 'T7':
        continue
    res, pr, com, exc = D[f['funcion']]
    f['ejecucion'] = ej[f['funcion']]
    f['resultado'] = res
    f['prueba'] = pr
    f['commit'] = com
    f['excepcion'] = exc
    n += 1
assert n == 96, n
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=campos, lineterminator='\r\n' if '\r\n' in txt else '\n')
w.writeheader()
w.writerows(filas)
open(R, 'w', encoding='utf-8', newline='').write(out.getvalue())
print('filas', n)
