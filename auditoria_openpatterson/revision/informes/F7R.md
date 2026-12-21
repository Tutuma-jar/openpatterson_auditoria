# F7R: revisión de la tanda F7 (mando configurable)

Commits revisados: `92c1ff9..29c6d6f` (base `c9ff18e`), con `informes/F7.md`. He trabajado en worktrees aparte
(`worktrees\F7R` en 29c6d6f y `worktrees\F7R_b` para las pruebas con el cambio quitado, ya borrados). Los targets
son `target_revision_F7R`, `target_revision_F7R_b` y `target_revision_F7R_nativo` (el nativo compilado desde el
worktree). El disco es `MOH\Medal of Honor (USA).cue`. No he tocado el checkout de `openpatterson_rust`.

## 1. Fiel al decomp

- **Esquemas** (`sim::mando::esquema` frente a `CtlLoadScheme`, control.c:351-513): he comparado una a una las 9
  acciones, los 4 sticks, los 4 controles digitales (botones de cada sentido, el botón que los habilita, si se
  mantiene, si van del revés), el modo de apuntar y `g_CtlAxesOn` de los esquemas 0, 1, 2, 3, 4 y 5. Todo coincide,
  también el `excl` R2 de agacharse en el 5. `efectivo` (del 1 al 4 el suyo, otro el 0, digital el 5) es lo de
  player.c:346-377. Los valores de serie (`OpcionesMando::default`: esquema 1, ayuda puesta, sin invertir, zoom ni mira
  rápida) son los de `Opts_SetDefaults` (shell_main.c:340-353).
- **Modo de apuntar** (player.c:2514-2547): el modo 1 centra el cabeceo con FREE_AIM mantenido y, si no, lo lee con
  `PlayerAxisWithFlag`. En el modo 2, el flanco de FREE_AIM alterna `PL_PITCH_LOCK`; suelto y apuntando, lee el
  cabeceo, y suelto sin apuntar, lo centra. El port (`jugador.rs:1063-1085`) hace esto mismo. `Player_Stand` y
  `Player_Crouch` quitan el bloqueo (player.c:51 y :100 → `levantarse`/`agacharse`). `aplicar_opciones` también lo
  quita, como `PlayerApplyOptions` (:370 y :376).
- **Zoom y mira rápida**: `rango_mira_con` es 0xD0/0x56 o 0x40/0x1E (player.c:330-338). En LEVEL2P es 0xD0/0x2B o
  0x40/0xF, como dice el informe.
- **Ayuda al apuntar**: `g_LevelParams.autoAim = p1AutoAim` (cd.c:740 y :783), que lleva a `RENDER_WIDE_PARTS` en
  soldados y perros (enemy.c:505, dog.c:123). El port (`Enemigo::ancho`) solo mira la del jugador 0. Correcto.
- **(Pedido 2) «El modo de apuntar 0 nadie lo usa»: cierto.** `CtlSetAimMode` solo se llama desde `CtlLoadScheme`:
  con 2 en el esquema 5 (control.c:375) y con 1 en los esquemas 0 a 4 (:400, :425, :450, :475, :500). No hay más
  llamadas en `src/` (ni en level2p ni en shell). La rama `case 0` de player.c:2515 es código muerto.
- **(Pedido 2) «La calibración no llega al nivel en el original»: cierto.** Fuera de la shell, `g_CtlAxisCalib`
  solo la escribe `CtlAxisDefaultCalibration` (control.c:307-316), y `PlayerApplyOptions` la llama siempre tras
  cargar el esquema (player.c:367 y :373). Ningún código de LEVEL ni de LEVEL2P lee la calibración de `GameOpts`.
- **(Pedido 1) d8e7f8c, la escalera de lado en LEVEL2P: sigue al C y no rompe LEVEL.** level2p/player.c:3122-3123
  suma 0x1000 a `vel.y` cuando el eje de lado (ya con el desplazamiento de `POWER_SLOW`) no es 0 y hay `ladderTop`.
  level/player.c:2388-2389 no lo hace. El port lo pone tras `partida.lento(...)`, con `escalera` (el tope a su
  alcance, el mismo que hace llamar a `trepar`) y solo con `mira_2p`. `mira_2p` solo lo pone `add_jugador` con más de
  un jugador (mundo.rs:257-263), así que LEVEL no cambia: las 20 trazas de `grabaciones/` no cambian en ese commit, y
  todas las pruebas de LEVEL pasan. Ver O1 para lo que pasa tras reaparecer.
- **Shell** (`ctrl_menu.c`, `config_menu.c`, `calib_menu.c`): he mirado contra el C los cinco límites de
  `en_su_sitio` (calib_menu.c:185-246), el marcador en coma flotante (`Calib_PlaceMarker`, :289), `OptionMenu_OnEnter`
  (option_menu.c:49-58: solo oculta y deshabilita el vídeo) y `Opts_NewGame` (shell_main.c:804-871, que no toca
  el mando). Lo demás lo cubren las comparaciones fotograma a fotograma con el nativo (más abajo).
- **Vibración**: `PadRead` (pad.c:185-215) deja `g_PadVibOn` según `p1Vibration`/`p2Vibration`. La aplicación
  vibra solo con la opción del jugador 1. Correcto para un solo mando local.

## 2. Las pruebas fallan sin el cambio

En `worktrees\F7R_b`, con el código del port vuelto atrás y las pruebas de 29c6d6f:

| Cambio quitado | Prueba | Resultado |
|---|---|---|
| las 3 líneas de d8e7f8c (`jugador.rs`) | `t9_level2p::escalera_de_lado_level2p` | **falla** en el paso 627, como dice el informe; con el cambio, pasa |
| la fila 2 de `m_option` deshabilitada otra vez (el código de antes de 41dd473) | `f7_mando` (las dos) | **fallan**: `shell_mando2` con 2118 de 2696 fotogramas distintos desde el 579 (cursor), las mismas cifras que el informe |
| opciones del mando de serie (`mandos.clear()`) | `f7_mando_nivel`, las cinco | `mando_2`, `_3`, `_4` y `level2p_12_1` difieren en `crossRange`, `crossX/Y`, `pitch`, `yaw` y `zoom`. **`mando_0_1_1` no difiere en nada del jugador** (ver O2) |

**(Pedido 3) ¿Las grabaciones `mando_*` comparan de verdad?** Sí, pero en dos partes:

- He compilado mi propio nativo desde el worktree (`tools/nativo`: build y clippy 0) y he regenerado con
  `oraculo nativo` + `oraculo filtrar` las cinco trazas. Las cinco salen **idénticas** a las `.nativo` del repo,
  salvo los fines de línea. Las entradas también salen idénticas a las de `oraculo_moh\f7\nivel`. El nativo recibe
  las opciones (cabecera `mando1=2,0,1,1,1` y demás).
- **La comparación pilla una tabla de esquema mal portada, pero solo al regenerar.** He cambiado a propósito el
  esquema 2 del port (DISPARAR↔APUNTAR) y regenerado `mando_2_1_1`. La entrada cambia y el nativo se separa del port
  en la munición, el cargador, la mira, `pitch`, `yaw`, `zoom` y el salto. Pero la prueba guardada no se rehace en
  cada corrida: con la `.nativo` congelada, `cargo test` solo vuelve a comprobar lo que el esquema cambia en la
  simulación (modo de apuntar, `ejes_con`, zoom, mira rápida, ayuda). La tabla la cubren en cada corrida las
  unitarias de `sim/tests/mando.rs`, con los valores de control.c. El informe y la cabecera de `f7_mando_nivel.rs`
  lo explican así («lo que se prueba es la tabla»), y es cierto para cuando se generaron: no es una afirmación falsa.

## 3. Trazas

Las 20 `grabaciones/*.traza` cambian solo en 92c1ff9. Quitando la columna de la huella (`^ *N HUELLA |`), las 20
son idénticas a las de c9ff18e. Los commits 2 a 5 no tocan ninguna. Encaja con «`Enemigo::ancho` entra en el estado».

## 4. Red

`crates/net/tests/lockstep.rs`: 6 de 6 en verde (dentro de `cargo test --release`). Lo nuevo que cambia la
simulación va en `OpcionesPartida::mandos` (`Vec<OpcionesMando>`, serde). La grabación sube a la versión 8 y sigue
leyendo la 7 (y la 5 y la 6) con `mandos` vacío, es decir, de serie. En red el cliente usa el arranque del servidor
(`ponerse_al_dia(g)`), y la aplicación traduce el mando con el esquema del jugador de la simulación (`j.mando.config()`,
lib.rs:960). Así todos los clientes usan las mismas opciones y no hay desincronía (ver O4).

## 5. Documentos

- `docs/divergencias.md`: se quitan «La ayuda al apuntar va siempre puesta» y el «mando» de «Pantallas de la shell
  que faltan». Se añade «El mando en la shell». Cambian el control, «Ejes analógicos lineales» (la calibración no llega
  al nivel: comprobado, cierto), las partidas guardadas y «Los mandos cambiados salen del comando». Esta última
  declara que los botones que habilitan cada control son los del esquema 1. Lo he contrastado con el C:
  `CtlLoadSchemeAltered` (control.c:514-695) solo cambia `neg/pos/invert` con `CtlDigitalSetButtons` y deja el botón
  del esquema cargado. Es una divergencia real y está bien declarada (O3).
- README: el parámetro `mando`, los controles de la shell (tabulador = SELECT, `m_ctrl`, `m_config`, `m_calib`), el
  esquema de la partida con el mando y la vibración con su opción. Lo he cotejado con el código y es cierto.
- `progreso.rs` v3: lee la 1 y la 2 con las opciones de serie (pruebas `lee_la_version_1`/`_2`).

## 6. Verificación completa (README §10) en el worktree, en 29c6d6f

| Comprobación | Resultado |
|---|---|
| `cargo fmt --all --check` | 0 |
| `cargo clippy --workspace --all-targets -- -D warnings` | 0 |
| `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` | 0 |
| `cargo test --workspace` (con `OPENPATTERSON_DISC`) | 0 |
| `OPENPATTERSON_DISC=… cargo test --release` | 0 (54 binarios; entre las dos, 1668 pasan y 0 fallan) |
| `tools/nativo` `cargo build --release` y `cargo clippy --release -- -D warnings` | 0 y 0 |
| cada commit por separado (92c1ff9, d8e7f8c, 022e86b, 41dd473): `fmt --check`, `clippy --all-targets -D warnings`, `test --workspace --no-run` | 0 en los cuatro (29c6d6f, la tabla de arriba) |

**(Pedido 4) La corrupción de memoria.** He corrido `cargo test -p app --lib` **8 veces seguidas**, a la vez que el
`cargo test --release` completo del otro worktree (con carga): las 8 dan 45 de 45, sin `STATUS_HEAP_CORRUPTION`. No
la he podido reproducir. **No viene de F7**, por tres razones:

- el mismo fallo intermitente de `app --lib` ya sale en T9.md:677, T9R_2.md:373 y :467 y T10R.md:121 y :149, antes
  de F7;
- F7 no añade ningún `unsafe` (lo he buscado en `git diff c9ff18e 29c6d6f`);
- la única prueba nueva con GPU (`las_pantallas_del_mando_cargan_sus_texturas`) usa el mismo `Gpu::headless` que ya
  usaban `efectos.rs`, `lib.rs` y `shell.rs`.

Lo más probable es el controlador o wgpu sin ventana bajo carga, como apuntaron T9R_2 y T10R.

## Observaciones (no bloquean)

- **O1. Tras reaparecer en LEVEL2P se pierde `mira_2p`, no solo `rango_mira`.** `Jugador::reaparecer` rehace el
  jugador con `..Self::new(...)`, y nada vuelve a poner `mira_2p` (solo `add_jugador`). Tras la primera muerte en
  LEVEL2P, la mira vuelve a la de LEVEL (`SUBIDA_MIRA_2P`, `rango_mira`) y la regla nueva de d8e7f8c deja de
  aplicarse. En el original, `Player_Reset` conserva `PL_ZOOM_AIM`/`PL_SLOW_AIM` y no toca `crossRange`
  (player.c:1105-1140). El fallo es anterior a F7 y F7 lo apunta en parte («Para seguir»), pero habría que ampliarlo
  a `mira_2p`. En LEVEL (un jugador) no pasa: la vida nueva crea el mundo y vuelve a aplicar las opciones
  (`partida.rs:75`).
- **O2. `mando_0_1_1` no añade nada a la prueba de regresión.** Con las opciones de serie no difiere en nada del
  jugador: el esquema 0, invertir y quitar la ayuda solo se notan al regenerar el nativo. El informe ya dice que solo
  difieren las cuatro con zoom o mira rápida, y la tabla del 0 la cubren las unitarias. Si se quiere que guarde algo
  de la simulación, habría que hacer que la grabación use el stick de andar sin cabeceo (`ejes_con` falso en el 0) o
  que compare las piezas de los enemigos (`ayuda`).
- **O3. Los mandos cambiados de LEVEL2P con un esquema que no es el 1**: el botón que habilita cada control queda en
  el triángulo en vez del botón del esquema del jugador (control.c:514-695). Está declarado en divergencias.md.
- **O4. En red, `mando=digital` no entra en la simulación**: el arranque lo pone el servidor, sin opciones del
  mando, así que el cliente digital juega con el esquema 1 traducido. No hay desincronía, pero divergencias.md
  («la aplicación manda… el 5 con `mando=digital`») no aclara que en red no es así.
- **O5.** Ni `shell_mando` ni `shell_mando2` pasan por la fila de la vibración: con el arnés no hay DualShock
  (declarado). Solo la cubren las pruebas del port.

VEREDICTO: OK

Errores bloqueantes: ninguno.
