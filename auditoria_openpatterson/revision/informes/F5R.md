# F5R: revisión de la tanda F5 (galería y diapositivas)

Revisados `e04d879` y `8c310e9` (base `9993b3f`) en worktrees aparte (`worktrees\F5R`, `worktrees\F5R_m`, ya
quitados), con `CARGO_TARGET_DIR` `target_revision_F5R` y `target_revision_F5R_b`, y el disco
`MOH\Medal of Honor (USA).cue`. El checkout del repo no se ha tocado.

## 1. Fiel al decomp

Leído junto a `src/shell/gallery_menu.c` (334 líneas) y `src/shell/slide_menu.c` (146 líneas):

- `Gallery_IsSetLocked` (:49-66) → `galeria::cerrada`: el mismo orden de ramas (9 con DWI, 8 con MOH, 6 con
  `mis[g_Missions[7].slot].lv[2].open` o `mis[6].done`, y si no `mis[g_Missions[set].slot].done`). Con la 6 sin
  `seis()` cae en `MISIONES[6].slot` (registro 7), como el C. Bien.
- `Gallery_IsOpen` (:127-144) → `galeria::abierta`: igual.
- `GalleryMenu_OnEnter` (:73-104) → `galeria_entrar` + `galeria::primera`: recursos `data\scr1\mgal.rsc`,
  `exitPending = 0`, cursor en `m_gallery_i_mission`; DWI, luego MOH, luego de 7 a 0 (gana la última
  asignación). No toca `g_SlideSet`, como el C. Bien.
- `GalleryMenu_OnCommand` (:154-255) → `galeria_orden` / `galeria_siguiente`: CMD_EXIT, BACK/ENTER por nombre,
  TOGGLE (`id == 1` → Next, si no Prev), CMD_LEAVE solo con `id != 0`, SFX_DENIED 0x17 con `id == 2` y
  `(u32)(set-7) < 3`, si no 0x1A y fundido; CMD_PREV/NEXT; NEXT/PREV_SET con diez intentos y
  `g_SlideSet = set+1`, `g_SlideIndex = 1` en cada uno. Tras el fundido: título; `id == 1` → `m_movie_g{set+1}`
  o la medalla con `g_MovieReturn` 1/2 y `g_MovieFromGallery`; si no, el enlace. Constantes `GALLERY_*` 5, 6, 8,
  9, 10 (shell.h:1669-1673) y CMD_* 2, 3, 4, 7 comprobadas. Bien.
- `GalleryMenu_OnInput` (:287-334) → `galeria_leer`: el orden de comprobaciones y de consumo de botones es el
  del C (aceptar se evalúa antes que `set != -1`, como `Any(...)` antes del `if`). Sonidos iguales. Bien.
- `GalleryMenu_OnDraw` (:260-284) → `galeria_dibujar`: imágenes 3-12 solo la `set+3`; 13 y 14 con periodo 10 o
  -1. Bien.
- `SlideMenu_OnEnter/OnCommand/OnInput` (:57-145): rutas l/r/s en las opciones 0, 2 y 1; `leaving = 0`;
  aceptar `g_SlideIndex++`, triángulo `leaving`; tras el fundido, `>= 0xB` o saliendo → `m_gallery` con
  `g_SlideIndex = 1`; si no, el enlace. Bien.
- `Title_EnableItems` (title_menu.c:160-168): la entrada 5 ya no se deshabilita a mano; la 4 sigue fuera.
- Creadoras: `Galeria::default` (`set = -1`, `g_SlideSet = g_SlideIndex = 1`) en `Shell::new` y en `volver`.

Afirmaciones sobre el original comprobadas:

- **M8 = M7**: exporté `DATA\SCR3\MSLIDE` a la carpeta temporal de la sesión (borrada después): los diez `.rsc`
  de `M8` tienen el mismo MD5 que los de `M7` (1 a 10), los de M1-M7 son distintos entre sí y `M8\1.RSC` nombra
  `mslide\m7\1\…`. Cierto. La prueba de la aplicación (`la_galeria_y_las_diapositivas_cargan_sus_texturas`)
  corre de verdad con GPU sin ventana (no se salta) y lo comprueba en las 80.
- **Divergencia nueva** (serie de medalla perdida): `g_Missions` = 0x80038D90, size 0x60 (8 × `MisEntry` de 0xC),
  y `g_PadBufs` = 0x80038DF0 justo detrás (`config/symbols.txt:514, 676`); `slot` es la primera palabra de
  `MisEntry` (shell.h:1542-1546), así que `g_Missions[8].slot` lee el principio del búfer del mando. La
  afirmación de la divergencia es cierta y está marcada como no comparada con el nativo. Que el port la dé por
  cerrada es razonable (el original lee memoria fuera de `g_GameOpts`).

## 2. Las pruebas fallan sin el cambio

`f5_galeria` pasa en `8c310e9`. Mutaciones del port (una a una, con la prueba igual), todas la hacen fallar:

| Mutación | Primera diferencia |
|---|---|
| M1 la entrada 5 del título otra vez deshabilitada | falla (no llega a la galería) |
| M2 al entrar no se elige la primera abierta | falla |
| M3 la vuelta tras la 10.ª con `>=` en vez de `>` | fotograma 1555, menu |
| M4 cambiar de serie sin `g_SlideSet = set+1` | fotograma 760, diapositivas |
| M5 sin denegar las diapositivas de 7-9 | fotograma 1813, menu |
| M6 sin `g_SlideIndex = 1` al volver a la galería | fotograma 704, diapositiva |
| M7 elegir la primera aunque la serie esté abierta | fotograma 857, galeria |

El escenario cubre de verdad la galería, no solo la vuelta (lo miré en el `.nativo`): series 2, 4, 6, 8 y 9;
diapositivas de M1 (sin cambiar de serie, la 2 elegida) 1→3 y fuera con triángulo; vídeo `m_movie_g5`; las diez
de la serie 6 (M7) hasta `g_SlideIndex = 0xB` y la vuelta con 1; diapositivas denegadas en la 8 (la pantalla no
cambia); los vídeos de las dos medallas con vuelta a la galería; vueltas 9→2 y 2→9; dentro y fuera; título y
vuelta a la galería conservando la 9.

## 3. Trazas

Ninguna `.traza` cambia. `replay oraculo` en `8c310e9`: «46 grabaciones frente al nativo: 15 iguales, 0 cambian
respecto a su .estado», código 0.

## 4. Red

La galería es solo de la shell: no toca la simulación ni `Arranque`/`OpcionesPartida`. `lockstep` en verde dentro
de `cargo test`.

## 5. Documentos

`docs/divergencias.md`: quitada «galería» de las pantallas que faltan; la nueva divergencia es cierta. README:
los controles y las reglas de apertura (la séptima serie con la sexta misión hecha o el tercer nivel de la octava
abierto; sin diapositivas en la última misión ni en las medallas; entrar no cambia la serie de las diapositivas)
coinciden con el C. `FORMATO.md` y `grabaciones/oraculo/README.md` describen los campos nuevos. Nada del disco
en el repo: los archivos nuevos son texto (`.entrada` 1,2 KB, `.nativo` 53 KB de hashes y números, `.estado`,
`.vuelta`); el generador y el nativo compilado están en `oraculo_moh\f5`.

## 6. Verificación completa

En el worktree de `8c310e9`: `cargo fmt --all --check` ok; `cargo clippy --workspace --all-targets -- -D warnings`
ok; `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` ok; `cargo test --workspace` (sin
disco) código 0; `OPENPATTERSON_DISC=<disco> cargo test --release` código 0 (800 pasadas, ninguna falla).
`e04d879` solo: fmt y clippy `--all-targets` ok, `cargo test --release -p game -p app` con el disco ok.

## Observaciones (no bloquean)

- O1. Los sonidos (0x17 frente a 0x1A, 0x19 del título) no los compara el oráculo de la shell; comprobados solo
  leyendo el código.
- O2. El escenario no pasa por la serie 7 (registro 8 hecho) ni deniega en la 9; es la misma rama que la 8, que sí
  se prueba.
- O3. `galeria_dibujar` indexa `fondo.opciones` por posición, como hacen otras pantallas del port; el oráculo no
  compara el dibujo. La prueba de la aplicación encuentra las 21 texturas de la galería.
- O4. Numeración mezclada en los textos: «las diez de la 7» (`grabaciones/oraculo/README.md`, `f5_galeria.rs`)
  es `g_SlideSet` 7 = la serie 6 de la galería, que el informe llama «las diez de la 6». Cosmético.
- O5. No he vuelto a correr las pruebas de `tools/nativo` (fuera del workspace); el volcado nuevo de `arranque.c`
  es coherente con el `.nativo` versionado.

VEREDICTO: OK

Errores: ninguno.
