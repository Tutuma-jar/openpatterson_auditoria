# F4R: revisión de la tanda F4 (contraseñas y créditos de DreamWorks)

Revisado: `39fa401`, `ed238aa`, `937dcbf` (base `88ff8e6`), informe `informes/F4.md`. Trabajo hecho en dos worktrees
aparte (`worktrees/F4R` en `937dcbf`, `worktrees/F4R_base` en la base y en los commits intermedios), con
`CARGO_TARGET_DIR` propios (`target_revision_F4R`, `target_revision_F4R_base`) y el disco
`MOH\Medal of Honor (USA).cue`. No he tocado el checkout del repo.

## 1. Fiel al decomp

Leído junto al C:

- `enigma_menu.c` entero. `Enigma_FindCode` :305-340 → `Contrasenas::buscar`: el strcmp, la 0x3C que devuelve −1
  en cuanto hay una nota ≥ 0 en los 4 niveles de los 8 `g_Missions` (sin seguir buscando), y la 0x3B sin armar que
  sigue buscando. Coinciden. Los `Code_*` :343-425 → `Contrasenas::ejecutar`: bonus 16→1, 17→2, 19→3, el resto →0;
  truco `1 << k`; misión `g_Missions[k-8].slot`; abrir `lv[0]` salvo i == 6; los bits de `unlocked` (k−0x1C) y de
  `mpStages` (k−0x33); `Code_All`, con su recursión `0..0x3A`. Coinciden.
- `EnigmaMenu_OnCommand` :120-224 → `flujo.rs::enigma_orden`: el acierto devuelve el control y el error no (sigue
  atendiendo la orden, :152-167), los parpadeos cada 6 fotogramas (`espera` a 5), abajo y arriba con las ramas
  `next == NULL` e `index < 9`. Coinciden. `Enigma_PressKey` :227-294 (borrar con el caso de las diez letras,
  enviar con 0x10/0x16 y el desarme, la letra con `v->w` y la imagen `h == 0x309`) y `EnigmaMenu_OnInput` :433
  (orden de los botones, sonidos 0x11/0xF y nada al enviar) también coinciden.
- `dwi_emp_menu.c` entero: `Create` (página 1, sin variante), `OnEnter` (grupos de diez, `b == 0 → 10`, variantes
  1 y 2 fijas en el grupo 0xF), `OnCommand` (las condiciones para volver al título) y `OnInput`. He mirado en el
  disco las cadenas `s_DwiEmpEnter_Fmt1..6` (SHELL.BIN): «mdwiemp», «mdwiteam», `data\scr3\%s\%d\%d.rsc` y
  `l`/`r`/`s.tim`, que van a las opciones 0, 2 y 1 del fondo, como pone el port.
- `OptionMenu_OnEnter` (option_menu.c:49) solo oculta el vídeo: ahora el port solo deshabilita, además, el mando
  (divergencia declarada).
- `Player_NewLife` (main_loop.c:312-318) → `Jugador::reaparecer` y `partida::crear_seguido`, con
  `mis[mission].lv[level].health`, donde `mission` es el `slot` (shell.h:1458, `Game_SetLaunch`), como
  `Progreso::salud_vida` (`misiones[l.tabla().slot]`). En la partida a dos no se aplica. Coincide.

**Lo que preguntó la orquestadora sobre la salud 0** (informe F4, «Lo que no se ha hecho»: «La salud 0 de un nivel
nunca jugado con el código de medalla mata al jugador al empezar, como en el original»):

- En el C, la salud solo se mira al restar daño: `Obj_DefaultOnDamage` (obj_collide.c:184-185: `health -= dmg;
  if (health <= 0)` → muerte). No hay ninguna comprobación por fotograma de `health <= 0` en el jugador (`grep` de
  `health` en `src/level`: player.c, main_loop.c, pickup.c, obj_collide.c, anim_cmd.c y hit_indicator.c). Un
  jugador que empieza con salud 0 **no muere al entrar**: muere al primer daño (o se cura si coge un botiquín,
  pickup.c:34-48).
- En el port pasa lo mismo, como debe: `Jugador::herir` → `objetos::herir` es el único sitio que pone `muerte`.
  Lo he medido con una prueba temporal en mi worktree (`salud_vida = Some(0)`, `vida = 0`, 300 pasos sin
  comandos): `muerte = 0`, `vida = 0`.
- Ni `Progress_*` ni el lanzamiento lo evitan; pero es raro que se dé: el código solo vale sin ninguna nota
  (partida nueva), `Opts_NewGame` pone 0x800000 en el `lv[0]` de cada misión (shell_main.c:849-851) y
  `Progress_Update` llama a `Progress_SaveWeapons` (que copia `g_LevelResult.health` a `lv[n+1]`, progress.c:92-103)
  antes de abrir el nivel siguiente (:29 y :53). Un nivel abierto con salud 0 solo sale si se abre por otro camino
  (p. ej., `Progress_NextLevel` abre el siguiente de la misión de la campaña, no el de la misión lanzada). El port
  lo hace igual (`Progreso::apuntar`).

Conclusión: el código hace lo que el C; **la afirmación del informe es falsa** (E1).

## 2. Las pruebas fallan sin el cambio

- `shell_opciones` y `shell_enigma` con `oraculo shell` compilado de `88ff8e6` (con los `.nativo` de `937dcbf`):
  `shell_opciones` 135 de 2300 distintos y `shell_enigma` 11 081 de 11 500, los dos desde el fotograma 420, campo
  cursor (nativo #E77C7868, port #1CCA6017). En `937dcbf`, 0 y 0. Coincide con el informe.
- Como el fallo de la base salta solo por la entrada deshabilitada, he mutado la lógica nueva en `937dcbf` y he
  vuelto a pasar `shell_enigma`. Todas las mutaciones fallan:
  | Mutación | Distintos | Primera |
  |---|---|---|
  | `Code_SetCheat` sin efecto | 7321 | 4180, trucos |
  | abajo sin la rama `next == NULL` | 10 851 | 650, opción |
  | `Code_All` hasta 0x39 | 601 | 10 900, escenarios |
  | borrar no retrocede | 8405 | 3096, totales |
  | el parpadeo cada 5 fotogramas en vez de 6 | 60 | 3092, totales |
- Las unitarias de la salud: sin el cambio de `reaparecer` o de `crear_seguido`, la vida sería `vida_max`/0x800000
  y no la dada, así que `reaparece_con_la_salud_del_codigo_de_medalla` y `la_salud_del_codigo_de_medalla_en_el_nivel`
  fallarían (por lectura).

## 3. Trazas

Las 20 `.traza` cambian en `39fa401`. Quitando la columna de la huella, las 20 son idénticas byte a byte en `88ff8e6`
y en `39fa401` (comparado con md5). El motivo (un campo más en `Jugador`, que entra en `Mundo::huella`) lo explica
el commit. `ed238aa` y `937dcbf` no tocan ninguna traza.

## 4. Red

`OpcionesPartida::salud` va en `Arranque` (versión 7 de la grabación, la 6 se lee con `GrabacionV6`, prueba
`lee_la_version_6`). `lockstep.rs` en verde en debug y en release.

## 5. Documentos y disco

- `docs/divergencias.md` y README: dicen la verdad (contraseñas y créditos quitados de «pantallas que faltan», las de
  la partida a dos solo en el progreso, la salud con el código de medalla).
- Textos del disco: he sacado de la imagen los 61 textos de `g_Codes` (en el scratchpad, fuera del repo) y he hecho
  `git grep -i` de cada uno de 5 letras o más en `937dcbf`: **0 coincidencias**. Las pruebas usan textos
  inventados («C05»…) o los leen del disco.

## 6. Verificación completa

En `937dcbf` (worktree): `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`,
`cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings`, `cargo test --workspace` (sin la variable
del disco) y `cargo test --release --workspace` con el disco: todo 0 (791 pruebas, 0 fallos; corren
`la_pantalla_de_contrasenas`, `la_salud_del_codigo_de_medalla_en_el_nivel`, `la_shell_lleva_las_contrasenas`).
`replay oraculo`: 0, sin cambios respecto a los `.estado`. `39fa401` y `ed238aa` solos: clippy (todos los targets) y
`cargo test --workspace`, los dos 0.

## Observaciones (no bloquean)

- O1. El informe dice que la 0x3B ejecuta «las 0x3A primeras, incluida la 0x3A». El C (`i < 0x3A`) y el port
  (`0..0x3A`) no ejecutan la 0x3A (las dos van bien; solo está mal la frase).
- O2. Si la aplicación no puede leer `g_Codes`, solo avisa en el log y ninguna contraseña vale. Es razonable, pero
  no se dice en ningún sitio.

## Errores

- **E1 (bloqueante: afirmación falsa del informe).** `informes/F4.md`, «Lo que no se ha hecho»: «La salud 0 … mata
  al jugador al empezar, como en el original». En el original (obj_collide.c:184-185) y en el port
  (`objetos::herir`), el jugador con salud 0 empieza vivo y muere al primer daño (medido en el port: 300 pasos,
  `muerte = 0`). Hay que corregirlo en `F4_1.md` (y, si se quiere, fijarlo con una prueba). El código no
  necesita cambios.

VEREDICTO: SE REHACE
