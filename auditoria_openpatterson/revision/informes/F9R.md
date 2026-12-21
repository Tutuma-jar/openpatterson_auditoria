# F9R — Revisión de la tanda F9 (arreglos menores de pantallas)

Revisora F9R, de solo lectura. Worktree aparte `C:\Proyectos\Open Patterson\worktrees\F9R` en `c61255d` (detached),
`CARGO_TARGET_DIR=C:\Proyectos\Open Patterson\target_revision_F9R`, disco
`C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`. Rango revisado: `e822c31..c61255d` (un commit).

## 1. Fiel al decomp

### Punto 6, la cifra suelta de `m_pmeval` (el único cambio de código): correcto
- `PmEvalMenu_OnEnter` (pm_eval_menu.c:68-90) y las `PmEval_Show*` a las que llama solo tocan `hidden` en el arma
  favorita, el rótulo de la misión y sus propias imágenes. Ninguna oculta `m_pmeval_dummy_numbers`.
- `MenuItem_DrawStyle8` (menu_draw.c:148-166) dibuja la opción actual del elemento si es `menu->cur`.
  `PmEvalMenu_OnCommand` usa `menu->cur->link` y no mueve el cursor, así que el elegido es el primer elemento.
- El port quita la línea `cifras.oculto = true` en `pmeval_entrar` (flujo.rs:2263) y nada más. Es lo mismo que el C.
- Captura del nativo `oraculo_moh\f9\png\paso_30.png`: se ve el «0» naranja en el borde izquierdo, a la altura de
  (16, 99).
- `grabaciones/oraculo/shell_pmeval.ot` es exactamente lo que dan las líneas `@`/`ot` de `oraculo_moh\f9\pmeval.pres`
  (misma huella md5). `shell_pmeval.vuelta` es igual a `pmeval_1_1.vuelta`.

### Puntos 1–5, que F9 da por ya arreglados: confirmados contra el C
1. **Marco `mframe`.**
   - `MovieMenu_OnEnter` (movie_menu.c:122-155) pone el marco en las dos de medalla y en las de prefijo de 9 letras
     (`buf[9] = 0`, `m_movie_b`).
   - `Movie_DrawBorder` (movie_menu.c:318-334) copia cuatro trozos, cada uno de la VRAM en x ≥ 0x200 al mismo
     desplazamiento sobre el vídeo.
   - Port: `TROZOS_MARCO` (shell/mod.rs:201-206) con x relativa a 0x200, en el mismo sitio; `al_entrar`
     (flujo.rs:986-988). La app lo pone en cada fotograma (`lib.rs:1543`, `video.rs:178`).
2. **Fondo del título.**
   - `TitleMenu_Create` (title_menu.c:80-92): efecto 4 con `pitchScale` 0x8000, voz callada.
   - `TitleMenu_OnEnter` (:136-139): `sfxVolume * 21`.
   - Al acabar el fundido de salida (:216-222): callado.
   - Port: `ShellApp::crear_fondo` y `fondo` (app/shell.rs:87-105, volumen `volumen_efectos * 21 / 127`).
     `FondoTitulo(true)` en flujo.rs:1030 y `FondoTitulo(false)` en :1815.
3. **Guardado que falla.**
   - `Save_Step` (save_menu.c:378-394): solo con `CARD_OK` pone `g_UnsavedProgress = 0`, `g_SaveDone = 1` y
     `SFX_ACCEPT`. Si falla, `SFX_BACK`.
   - Port: `Shell::guardado` (flujo.rs:931-940), con el resultado real de `platform::almacen::guardar`
     (app/lib.rs:1589-1601).
4. **Condecoraciones.**
   - `Commend_ShowMedals` (commend_menu.c:89-116): medallas 0–5 con los bits 0–5 y 6–10 con los bits 7–11. Con
     `MEDAL_MOH` se ocultan la 8 y la 9; con `MEDAL_SILVER`, la 8.
   - `Commend_ShowPage` se llama al entrar y en `CMD_PREV`/`CMD_NEXT`.
   - Port: `commend_pagina` (flujo.rs:2378-2406), llamada en :1109, :1733 y :1737. Es igual.
5. **Rehacer las pantallas al volver.**
   - `Shell_Init` (shell_main.c:139-265) vuelve a llamar a las 28 `*_Create` y pone el mando a cero.
   - Creadoras con efecto fuera del menú:
     - `g_AudioDir0/1 = 1` (audio_menu.c:68-69);
     - `g_AllCodesArmed = 0` (enigma_menu.c:58);
     - `g_CreditsPage = 1` y `g_CreditsBonus = 0` (dwi_emp_menu.c:38-40);
     - `data->set = -1` (gallery_menu.c:40);
     - `g_SlideSet = 1` y `g_SlideIndex = 1` (slide_menu.c:37-39);
     - `g_SaveFromMission = 0` (post_mis_menu.c:40);
     - `menu->cur = first->next` (commend_menu.c:45).
   - Port: `Shell::volver` (flujo.rs:858-887) hace todo eso.

Nada sin portar de lo que pedía la tanda. No rompe nada (ver §4 y §6).

## 2. Las pruebas fallan sin el cambio (mutaciones en el worktree, restauradas después)

| Punto | Mutación | Prueba | Resultado |
|---|---|---|---|
| 1 | sin `starts_with("m_movie_b")` | `arreglos_de_la_shell_m12` | falla (`m_movie_b1`: Some(false) ≠ Some(true)) |
| 2 | sin `FondoTitulo(true)` | `arreglos_de_la_shell_m12` | falla (:2163) |
| 2 | sin `FondoTitulo(false)` | `arreglos_de_la_shell_m12` | falla (`callado`, :2171) |
| 3 | `guardado(false)` lo da por bueno | `arreglos_de_la_shell_m12` | falla (`s.sin_guardar`, :2230) |
| 4 | las 11 medallas siempre a la vista | `condecoraciones_estadisticas_y_sonido` | falla (:1042) |
| 5 | `volver` sin `menus = iniciales.clone()` | `condecoraciones_estadisticas_y_sonido` | falla (cursor 0 ≠ 1, :1061) |
| 6 | vuelve `cifras.oculto = true` | `flujo_de_la_shell` | falla (`!e.oculto`, :972) |
| 6 | ídem | `f9_pantallas::la_cifra_suelta_de_m_pmeval_igual_que_el_nativo` | falla (paso 9: 32 ≠ 33), como dice el informe |

Sin mutar, las dos pruebas nuevas pasan.

## 3. Trazas
Ninguna `.traza` cambia. `replay todas` da «20 grabaciones, 0 distintas». El escenario nuevo `shell_pmeval` del
oráculo es coherente con los datos del nativo (§1).

## 4. Red
`crates/net/tests/lockstep.rs` en verde (dentro de `cargo test --release --workspace`). El cambio es solo de dibujo
de la shell: nada nuevo de la simulación que deba ir en `Arranque` u `OpcionesPartida`.

## 5. Documentos
- `docs/divergencias.md`: está bien quitada «La cifra suelta de las estadísticas». La frase nueva sobre
  `lightBlend` es cierta: en `src/` solo aparece dentro de `Model_StepLightBlend` (model.c:526-561), que sale con -8
  porque nadie prepara `steps`.
- Las divergencias de «Partidas guardadas» y «Las imágenes a pantalla completa» (marco) siguen siendo ciertas.
- README: correcto que no cambie. `grabaciones/oraculo/README.md` documenta `.ot` y `shell_pmeval`.

## 6. Verificación completa (worktree en c61255d)
Todo da 0:
- `cargo fmt --all --check`;
- `cargo clippy --workspace --all-targets -- -D warnings`;
- `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings`;
- `cargo test --workspace`, sin disco;
- `cargo test --release --workspace`, con disco: todos los `test result: ok`, ningún fallo;
- `replay todas`: 0 distintas;
- `replay oraculo`: 58 grabaciones, 0 cambian respecto a su `.estado`.

El rango es un solo commit sobre `e822c31`, así que compila solo.

## Observaciones (no bloquean)

**O1.** En el punto 5, el informe cita como pruebas «los escenarios `shell_vuelta_*` del oráculo», pero estos no
detectan que falte rehacer las pantallas. Con `volver` sin `menus = iniciales.clone()`, `replay oraculo` sigue en
«0 cambian», porque el oráculo arranca de una shell nueva. La única prueba que lo detecta es
`condecoraciones_estadisticas_y_sonido`.

Además, quitando a la vez cinco puestas a cero de `volver`, ninguna prueba de `game`, `oraculo` ni `app` falla, y
`replay oraculo` tampoco cambia:
- `audio_sube`;
- `creditos`;
- `galeria`;
- `mando`;
- `guardar_desde_mision`.

Sí falla quitar `enigma.armada = false` (`la_pantalla_de_contrasenas`). El código coincide con el C, así que no hay
fallo detrás, solo un hueco de pruebas que viene de tandas anteriores.

**O2.** El tono 0x8000 y el volumen `sfxVolume * 21` del fondo del título están en `app` y ninguna prueba los cubre:
las de `game` solo miran la `Salida`. Los he revisado a mano y coinciden.

**O3.** Algunas referencias de línea de los comentarios de `volver` se han movido una línea: `enigma_menu.c:57`
→ :58 y `slide_menu.c:36-38` → :37-39. Vienen de antes de F9.

VEREDICTO: OK

Errores bloqueantes: ninguno.
