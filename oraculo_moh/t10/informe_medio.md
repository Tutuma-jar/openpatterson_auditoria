
## Arreglos

Ninguno en el port. Los dos fallos encontrados eran del nativo:

### Nativo: el cuerpo de los VAB no llegaba a la RAM de sonido (`ee65cd5`)

- **Qué hacía mal**: `SsVabTransBody` (`tools/nativo/src/shell_sdk.rs`) acababa al momento sin copiar nada y
  `SsUtGetVBaddrInSB` daba una dirección fija (`0x1010 + vab*0x8000`). Las voces tocaban una RAM de sonido vacía,
  sin la marca de fin de onda, así que no acababan nunca: `SpuGetAllKeysStatus` las daba siempre por sonando.
- **Qué dice el decomp**: `src/shell/sound.c:189-194` (`Vab_Load`) sube el cuerpo con `SsVabTransBody` y guarda
  `SsUtGetVBaddrInSB`; `src/shell/sound.c:207-210` (`Sfx_AllocVoice`) busca una voz libre con
  `SpuGetAllKeysStatus`; `src/shell/title_menu.c:318` guarda en `g_TitleVoiceChan` la voz de la opción 3 y
  `src/shell/title_menu.c:204` espera a que `g_VoiceStatus[g_TitleVoiceChan]` deje de ser 1 (o 0x29 fotogramas).
  Con las voces sin acabar, a la duodécima `Sfx_AllocVoice` da -1 y el título lee `g_VoiceStatus[-1]`.
- **Arreglo**: `SsVabOpenHead` calcula dónde va cada cuerpo (tras el último VAB abierto, desde 0x1010, alineado a
  16) y su tamaño (la suma de la tabla de ondas del VAB); `SsVabTransBody` lo copia (`spu::escribe_cuerpo`) y
  `SsUtGetVBaddrInSB` devuelve esa dirección.
- **Prueba que fallaba antes**: la corrida de `shell_titulo` (la opción 3 del título): el port salía del informe de
  la misión 41 fotogramas antes que el nativo (el comparador suponía la voz callada y el nativo leía basura). Con el
  arreglo y el campo `voz` en el volcado, `shell_titulo` da 0 diferencias.

### Nativo: vectores sin `ObjDef` ni `RenderObj` (`c76b137`)

- **Qué hacía mal**: `tools/nativo/src/llamadas.rs` buscaba los tipos `ObjDef` y `RenderObj` en el catálogo de tipos
  con `tipo()`, que revienta si no están; la shell no los tiene, así que `nativo_shell --vectores` no funcionaba.
- **Arreglo**: `Catalogo::tipo_si` (`tablas.rs`) y los dos se buscan con él.
- **Prueba que fallaba antes**: `nativo_shell --vectores …` acababa con pánico; ahora saca los vectores de
  `vectores_t10`.

### Oráculo: desfase de un fotograma en la shell (`2fa3ea6`)

- El comparador suponía que la línea `n` del volcado se escribe antes del `Menu_RunFrame` del fotograma `n`; se
  escribe en el primer VSync tras contar `g_ShellFrame`, de ordinario el de `Gfx_EndFrame`, ya hecho
  `Menu_RunFrame` (`tools/nativo/src/sistema.rs`, `tick`). `shell_1_1.estado` pasaba de «5 distintos, primera en el
  fotograma 4 campo cursor» a 0 distintos. `FORMATO.md` decía lo mismo que el comparador; corregido.

## Excepciones con motivo

Cada fila tiene su motivo entero en `funciones.csv`; por grupos:

- **Sin equivalente en el port (241)**: `equivalente_port = ninguno` con su nota (actores y modelos 3D, pantallas que
  faltan, tarjeta, decodificación de vídeo, gestión de memoria y del SDK, depuración). 108 no corren en ninguna de
  las 15 corridas.
- **P sin comparador de la shell (57)**: lo que dibuja o suena no se compara (el oráculo de la shell compara el
  estado, no la imagen ni los sonidos). 1 no corre (`Menu_DrawOverlay`, ninguna pantalla recorrida tiene primer
  plano).
- **Solo dibujo (15)**: `Brief_SetImages`, `Commend_ShowPage`, `Commend_ShowMedals`, `Eval_ShowGunEval`,
  `Eval_ShowFavWeapon`, `Eval_FormatStats`, `PmEval_ShowResult`, `PmEval_ShowComplete`, `PmEval_ShowGunEval`,
  `PmEval_ShowMission`, `PmEval_ShowFavWeapon`, `PmEval_FormatStats`, `War_ShowPrompt`, `Mission_HideAll`,
  `Mission_LevelStars`: solo ocultan imágenes, escriben textos o mueven estrellas; pendiente sin fallo.
- **Divergencias declaradas (31)** (`docs/divergencias.md`): «Pantallas de la shell que faltan» (los `*_Create` de
  calibrado, esquema y opciones de mando, desarrollo, créditos de DreamWorks, contraseñas y galería;
  `Title_EnableItems`; `OptionMenu_OnEnter/OnCommand/OnInput` por el cursor de `m_option`; los estilos 11 y 15),
  «Partidas guardadas» (los 12 de `LoadMenu_*`, `Load_*`, `SaveMenu_*`, `Save_*`) y «La shell» (`MenuActor_New`,
  `MenuModel_New`, `Model_Create`, `Model_Load`, `ModelAnim_AddFrame`, `Model_AddAnim`).
- **Inalcanzables (5)**: `MenuItem_DrawStyle1/2/3/9/10`, ningún elemento de `Shell.rsc` tiene esos estilos.
- **Vídeo (11)**: el nativo no decodifica STR (ver arriba): `Movie_StartStream`, `Movie_NextFrame`,
  `Movie_DecodeFrame`, `Movie_OnDecoded`, `Movie_DrawBorder`, `Movie_PollSkip`, `MovieMenu_OnLeave`, `MenuMovie_New`
  (a qué pantalla se pasa sí se compara) y las P `Movie_PlayFile`, `Movie_Play`, `Movie_Init`.
- **Comparado en parte o sin prueba por llamada (7)**: `MenuImage_New`, `Menu_Parse`, `Menu_ParseRsc`, `File_Load`, `File_Read`, `Rsc_Load`, `Rsc_Find` (ver arriba); pendiente sin fallo.
- **Efectos tras lanzar (2)**: `Menu_FreeAll`, `Shell_Exit`: el oráculo compara hasta que la shell lanza la partida.

## Lista para que el usuario pruebe jugando

Ningún cambio del port, así que nada nuevo que ver. Lo que conviene mirar en la shell, porque la traza no lo cubre:

1. **Título, opción 3 (la película de la misión)**: el informe debe esperar a que acabe la voz del oficial antes de
   seguir (o unos 0,7 s si no hay voz). Es lo que ahora sí compara la traza con el nativo arreglado.
2. **Al volver de un nivel ganado, guardar sin poder escribir** (sin espacio o con el archivo de guardado de solo
   lectura): debe sonar atrás y quedar en `m_save`; al continuar, el progreso está apuntado (el siguiente nivel
   abierto), como en el original.
3. **Las pantallas de evaluación** (tras un nivel y tras una misión): las cifras, la medalla y el arma favorita.
   Su lógica se compara; lo que se ve, no.
