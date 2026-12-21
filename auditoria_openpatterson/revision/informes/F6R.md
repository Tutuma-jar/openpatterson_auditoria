# F6R: Revisión de la tanda F6 (nombre de la partida, m_pname)

Commits revisados: `44a8fe8` y `c9ff18e` (base `8c310e9`), con `informes/F6.md`. Revisión en worktrees aparte
(`worktrees\F6R` en `c9ff18e`, `worktrees\F6R_base` en `8c310e9` y luego en `44a8fe8`; ya quitados), con
`CARGO_TARGET_DIR` `target_revision_F6R` y `target_revision_F6R_base`, y `OPENPATTERSON_DISC` =
`C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`. El checkout del repo no se ha tocado.

## 1. Fiel al decomp

Leídos junto al port: `pname_menu.c` entero, `war_menu.c:120-137`, `post_mis_menu.c:225-245`,
`shell_main.c:205-230, 285-305, 326-380, 804-870` y `load_menu.c:374-380`.

- `PNameMenu_OnEnter` (:52-65) → `NombreJugador::entrar` (todo a cero, largo 0, sin salir) y la salida
  `Recursos(DATA\SCR2\MPNAME.RSC)`. `OnLeave` (:71-80, las casillas de `m_letters_dummy` sin textura) se aplica al
  entrar (`nombre_entrar`), y `volver` repone las pantallas desde `iniciales`: mismo efecto visible.
- `PName_PressKey` (:179-229): borrar (`len < 9 || text[len] == 0` → baja con suelo 0; `text[len] = 0`; casilla
  `len` vacía), aceptar (`text[0] != 0` → `g_PlayerNamed = 1`, `strcpy`, fundido) y letra (`text[len] = cur->w`
  siempre; imagen del fondo con `h == 0x309 && w == c` si la hay; `len++`, tope 9): iguales en
  `NombreJugador::{borrar, aceptar, letra}` y `flujo.rs::nombre_pulsar`. `strcpy` de un búfer de 11 con el último
  siempre 0 = `poner_nombre` (letras + 0, deja lo de detrás).
- `PNameMenu_OnCommand` (:98-175): triángulo → `dejando` + fundido; al acabar el fundido, con `dejando`, a
  `m_postmis` poniendo `g_SaveFromMission = 0` o a `m_war`; si no, `menu->cur->link`. Flechas: `mover_teclado`
  es el mismo código que el de Enigma (comparado línea a línea con :125-174, idéntico a enigma_menu.c:178-223).
- `PNameMenu_OnInput` (:237-275): solo `PadHit(BTN_CROSS)` (START no), sonidos 0x11/0x18/0xF por índice 0x12/0x1B,
  triángulo con `SFX_ACCEPT`, flechas con `SFX_MOVE`, en ese orden. Igual.
- `WarMenu_OnCommand` (war_menu.c:132, `id == 3 && g_PlayerNamed == 0`) y `PostMisMenu_OnCommand` (`CMD_LEAVE`:
  `g_SaveFromMission = 1` antes de mirar el nombre): iguales en `elegir_siguiente`.
- `g_PlayerNamed`: 0 en `Opts_SetDefaults` (arranque, `Shell::new`) y `Opts_NewGame` (war item 4 →
  `nueva_partida`; el `Opts_NewGame` del arranque, shell_main.c:299, no cambia nada tras `SetDefaults`); 1 en
  `Load_ApplyGame` (`cargado`) y al aceptar. `volver` no lo toca (es del SLUS). Correcto.
- `GameOpts.name`: `memset` + `sprintf("noname")` al arrancar (→ `Progreso::default`: ceros y «noname»);
  `Opts_NewGame` solo hace `sprintf` (→ `nueva_partida` conserva lo que sigue al 0). Correcto; la firma `magic` va
  en otro campo, no pisa el nombre.

No encuentro ramas, constantes ni casos sin portar de lo que pedía la tanda. Lo no portado (`Create`/`OnDestroy`,
`Menu_SetSoundFn`, `OnDraw`) está justificado en el informe.

## 2. Las pruebas fallan sin el cambio

- Port de `8c310e9` con las entradas nuevas (`oraculo shell`): `shell_nombre` 2309 de 3270 distintos desde el
  fotograma 634 y `shell_vuelta_nombre` 1590 de 1928 desde el 339, campo menu. Coincide exactamente con el informe.
- Mutaciones sobre `c9ff18e` (cada una sola, restaurada después):

| Mutación | Lo que falla |
|---|---|
| M1 `borrar` baja siempre | unitaria `borrar_con_diez_quita_solo_la_decima`, `disco::la_pantalla_del_nombre`, `f6_nombre` sala de guerra (fotograma 2044, campo `tecleado`) |
| M2 sin `c == 3 && !con_nombre` en la sala de guerra | `disco::la_pantalla_del_nombre`, `f6_nombre` (fotograma 634, menu) |
| M3 sin la rama de la versión 1 en `Progreso::leer` | unitaria `lee_la_version_1` |
| M4 el triángulo no pone `g_SaveFromMission = 0` | `f6_nombre` fin de misión (fotograma 1034, `desde_mision`) |
| M5 `nueva_partida` no conserva lo de detrás del 0 | `disco::la_pantalla_del_nombre` (:2703) |
| M6 `cargado` no pone `con_nombre` | `disco::la_pantalla_del_nombre` (:2705) |

## 3. Trazas

Ninguna `.traza` de `grabaciones/` cambia (los commits no tocan ninguna). Lo nuevo del oráculo son
`shell_nombre.*` y `shell_vuelta_nombre.*` (entrada, nativo, estado, vuelta), explicados en el commit y en
`grabaciones/oraculo/README.md`. El cambio de `vuelta()` (`con_nombre` ahora se aplica) no altera los escenarios
viejos: todas las `.vuelta` previas traen `con_nombre 1` salvo `shell_vuelta_galeria`, que no guarda; y las
pruebas del oráculo siguen en verde.

## 4. Red

`crates/net/tests/lockstep.rs` en verde (debug y release). La pantalla del nombre es de la shell: no toca la
simulación, `Arranque` ni `OpcionesPartida`; no hace falta subir la versión de la grabación.

## 5. Documentos

- `docs/divergencias.md`: quitada «nombre del jugador» de las pantallas que faltan y la frase de «noname»; en
  «Partidas guardadas», el nombre va en la partida sin dar nombre ni título al archivo (`Save_MakeTitle`) y la v1
  se lee con «noname». Verdadero.
- README: el flujo de guardar con la pantalla del nombre y sus controles. Verdadero (comprobado contra el código).
- El informe `F6.md`: sus cifras (2309/634, 1590/339, 169 igualados) las he reproducido.

## 6. Verificación completa

Sobre el árbol de `c9ff18e`: `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`,
`cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings`, `cargo test --workspace` y
`cargo test --release --workspace` con el disco: todo 0 (104 bloques «test result: ok», ninguno saltado por falta
del disco; `la_pantalla_del_nombre`, `la_pantalla_del_nombre_carga_sus_texturas`, `f6_nombre` y `lockstep`
corren y pasan). `44a8fe8` solo: fmt y clippy limpios y `cargo test --release -p game --lib` en verde (compila
solo). No he vuelto a correr `tools/nativo --test programas` (fuera del workspace; el informe da 5 de 5).

## Lo que pedía mirar la orquestadora

1. **El cursor de `m_save` igualado en `f6_nombre`.** El igualado está acotado: solo en fotogramas en que el nativo
   está en `m_save` con cursor `m_save_null`, exige que el port esté en `m_save_i_chkbox1` y solo cambia el campo
   cursor. No toca ningún fotograma de `m_pname` ni los campos nuevos. Los `.estado` (sin igualar) dan la primera
   diferencia en el fotograma 2838 y 1521, ya pasado todo lo de F6, en campo cursor. La divergencia está declarada
   («Partidas guardadas»: guardar sin la lista de bloques de la tarjeta; y `grabaciones/oraculo/README.md`, «el
   cursor de guardar y cargar (sin tarjeta)»), y es de T10, anterior a F6. No esconde nada.
2. **El escenario de vuelta no pulsa X en guardar.** Es para evitar la divergencia ya conocida del progreso que el
   port apunta al guardar sin tarjeta (`shell_vuelta_guardar`, anterior). El guardado con nombre lo cubren:
   `shell_nombre`, que sí pulsa X en `m_save` (desde la sala de guerra) frente al nativo con nombre y
   `con_nombre` comparados; y `disco::la_pantalla_del_nombre`, que tras aceptar «PATTERSON» pulsa X en guardar,
   recibe `Salida::Guardar` y lee de lo guardado el nombre. Desde el fin de misión, `m_save` es la misma pantalla
   y el mismo código; el nativo verifica el camino hasta ella y la vuelta (`desde_mision` 1 → 0). Queda como
   observación (O1), no como hueco con fallo.
3. **Partida guardada v2 y lectura de la v1.** `[u8; 11]` en postcard es una tupla fija (11 bytes sin largo); la
   v1 se convierte tomando el `String` de cabeza y sustituyéndolo por sus 11 bytes, con el resto igual: correcto.
   `lee_la_version_1` usa bytes escritos por el port de `8c310e9`, compara todos los campos, guarda otra vez en v2
   y la lee, y prueba el corte de un texto de 12 letras; la v3 no se lee. M3 confirma que la prueba depende de la
   rama v1.

## Observaciones (no bloquean)

- O1: el guardado con X desde el fin de misión tras poner nombre no se compara con el nativo (por la divergencia
  previa del progreso sin tarjeta); lo que F6 añade a ese camino sí está comparado.
- O2: `Progreso::leer` de la v1 falla con un nombre que no sea UTF-8; el port de la v1 solo escribía «noname», así
  que no hay partidas así.
- O3: `nombre_texto` convierte cada byte con `char::from` (Latin-1); el teclado solo da mayúsculas ASCII.

VEREDICTO: OK

Sin errores bloqueantes.
