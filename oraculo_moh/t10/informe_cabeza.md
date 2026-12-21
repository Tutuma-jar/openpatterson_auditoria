# T10 — Comparación y arreglos: la shell (M10, M11, M12)

Tanda T10 de la Fase T: 463 funciones de la shell (base, recursos, progreso, vídeo, menús y pantallas), programa
`nativo_shell`; métodos según el CSV: T 304, P 122, V 37. Commit base: `7322275` (HEAD de `main` al empezar).

## Resumen

- **No ha salido ningún fallo del port** en lo comparado: ninguna fila `arreglado`. **94 funciones `igual`**: 85 por
  la traza de la shell (`replay oraculo`, 15 grabaciones `shell_*` que comparan estado de menús, progreso y opciones
  fotograma a fotograma) y 9 por vectores (`tools/oraculo/tests/t10_shell.rs`, 7 pruebas). **369 excepciones** con
  motivo (detalle abajo); 241 de ellas son funciones sin equivalente en el port (`equivalente_port = ninguno`).
- **Dos fallos del nativo, arreglados** (no del port):
  1. el modelo de libsnd no copiaba el cuerpo de los VAB a la RAM de sonido, así que **ninguna voz acababa nunca**:
     tras 12 sonidos no quedaba voz libre, `Sfx_AllocVoice` daba -1 y el título leía `g_VoiceStatus[-1]` (fuera del
     array) al esperar la voz de la opción 3; con eso la espera del título duraba lo que dijera esa basura;
  2. los vectores (`--vectores`) de `nativo_shell` reventaban porque la shell no tiene los tipos `ObjDef` ni
     `RenderObj`, que se buscaban sin condición.
- **Herramientas nuevas**: `nativo_shell --vuelta` (la shell arranca como al volver de un nivel, con su resultado y el
  progreso de antes), el volcado de la shell trae el progreso y las opciones campo a campo y si suena la voz del
  título, y el oráculo compara todo eso (`oraculo shell … [vuelta]`, `replay oraculo` con `shell_X.vuelta`). Se
  arregló además un desfase de un fotograma del comparador de la shell (la línea `n` del volcado se escribe tras el
  `Menu_RunFrame` del fotograma `n`, no antes): `shell_1_1` pasa de 5 fotogramas distintos a 0.

## Qué se hizo

1. **Cobertura**: 15 corridas de `nativo_shell` (las 15 grabaciones `shell_*`), con `--cobertura` y `--vectores`.
   De las 463 funciones, 342 corren en alguna; de las 222 con equivalente en el port, 209 corren. Las 13 que no
   corren tienen motivo (abajo).
2. **T (traza)**: `replay oraculo` compara, por fotograma de la shell, la pantalla, el elemento elegido y su opción,
   lo que se lanza, `g_ShellDone` y ahora el progreso y las opciones (`musica`, `efectos`, `estereo`, `fondo`,
   `en_curso`, `niveles`, `medallas`, `trucos`, `activos`, `abiertos`, `escenarios`, `totales`, `misiones`,
   `sin_guardar`, `razon`, `nota`) — `tools/nativo/FORMATO.md`, «Volcado». Grabaciones nuevas: `shell_opciones`,
   `shell_guerra`, `shell_titulo` y 11 `shell_vuelta_*` (continuar, repetir, la pregunta de salir, incompleto,
   abandono, 1_3, 8_2, medalla, campaña, registro de misiones, guardar). 12 de las 15 dan 0 diferencias; las 3 que
   no, por divergencias declaradas:
   - `shell_opciones`: el cursor de `m_option` (el nativo entra en contraseñas, el port en sonido, porque deshabilita
     contraseñas, trucos y mando: «Pantallas de la shell que faltan»), 135 fotogramas;
   - `shell_guerra`: el cursor de cargar (`m_load_null` del nativo sin tarjeta frente a la primera casilla del port:
     «Partidas guardadas»);
   - `shell_vuelta_guardar`: el cursor de `m_save` y `niveles` durante 287 fotogramas, porque el port apunta el
     progreso al pedir guardar (como el original en `STEP_TRANSFER`, `src/shell/save_menu.c:369-371`, que llama a
     `Progress_Update(1)` antes de `Card_SaveFile`) y el nativo sin tarjeta nunca llega a `STEP_TRANSFER`; tras
     continuar quedan iguales. Consecuencia de «Partidas guardadas» (una ranura, sin tarjeta), no un fallo.
3. **V (vectores)**: `tools/oraculo/tests/t10_shell.rs`, 7 pruebas con datos del nativo (`vectores_t10`):
   `str_cmp_no_case` (60000 llamadas), `find_menu_by_name` (454), `find_item_by_name` (680), `format_number` (189,
   `Eval_FormatNumber` y `PmEval_FormatNumber`), `vab_tone_pitch` (3840), `color_pulse_step` (976, también
   `ColorPulse_Setup`), `file_make_path` (103). Las funciones V de progreso, opciones y lanzamiento
   (`Progress_*`, `Opts_*`, `MisTbl_Init`, `Game_SetLaunch`, `Mission_LevelState`, `PmEval_ShowOverall`,
   `Menu_ResolveLinks`, `GameOpts_HasCheat`) se comparan por la traza con los campos de progreso, que son sus
   efectos enteros.
4. **P**: no hay comparador P de la shell (el port no tiene OT ni SPU; el oráculo compara el estado de los menús, no
   la imagen ni los sonidos). Lo que dibuja o suena va como excepción con ese motivo; lo que decide qué se puede
   elegir sí entra en la traza.

## Qué no se hizo (con motivo)

- **Comparar lo que se dibuja** (P y las funciones `*_Show*` que solo ocultan imágenes o escriben textos): sin
  comparador P de la shell. Pendiente sin fallo, anotado en cada fila.
- **Vídeos**: el nativo no decodifica STR (`tools/nativo/README.md`): cada vídeo acaba en su primer fotograma y el
  oráculo contesta igual al port. `Movie_StartStream`, `Movie_NextFrame`, `Movie_DecodeFrame`, `Movie_OnDecoded`,
  `Movie_DrawBorder`, `Movie_PollSkip` y `MovieMenu_OnLeave` quedan como excepción; a qué pantalla se pasa tras
  cada vídeo sí se compara.
- **Tarjeta de memoria**: el modelo del nativo no tiene tarjeta; `Load_ApplyGame` y `Save_MakeTitle` no corren, y
  cargar y guardar quedan como divergencia declarada.
- **Pruebas por llamada de `File_Load`, `File_Read`, `Rsc_Load`, `Rsc_Find`, `Menu_Parse`, `Menu_ParseRsc`**: lo que
  leen no cabe en el vector; se compara lo que se monta con ello (nombres, enlaces, opciones, el banco de sonidos).
  Pendiente sin fallo.
- **Estilos de elemento 1, 2, 3, 9 y 10**: inalcanzables, ningún elemento de `Shell.rsc` los usa (los estilos del
  disco son 0, 4, 5, 6, 8, 11, 12, 13, 14 y 15). El 11 solo está en `m_ctrl` y el 15 en `m_secret` (pantallas que
  faltan). `Menu_DrawOverlay`: ninguna pantalla recorrida tiene primer plano; no se buscó cuál lo tiene.
