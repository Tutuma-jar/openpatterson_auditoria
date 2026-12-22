# F10aR: revisión de la tanda F10a (el nivel a dos en una pantalla)

Commits revisados: `b1bc940..637f767` (e38e2cc, 1378cc6, a6f4be4, e0817e2, aa48304 y 637f767), con
`informes/F10a.md`. He trabajado en `worktrees\F10aR` con el target `target_revision_F10aR` (se borran al acabar). El
disco es `MOH\Medal of Honor (USA).cue`. No he tocado el checkout de `openpatterson_rust`.

## Errores (bloquean)

### E1. Los brazos y el arma del rival no siguen la mirada (`posar_tronco`, e0817e2)

`Player_PoseBody` (level2p/player.c:3310-3351) hace, sin granada:

1. `RenderObj_UnpackPose(mdl, 0x18, k, ctl->pose)` escribe en `ctl->pose` **las 22 articulaciones** de la animación 24.
2. `memcpy(ctl->pose, ctl->basePose, 9 * sizeof(Quat))` repone solo las 0 a 8 de la pose andando.
3. `Pose_Blend(&ctl->basePose[9], &r[9], &ctl->pose[9], 5)` mezcla las 9 a 13.

Las **14 a 21 (los brazos) se quedan con la pose de la animación 24**. Con granada las sustituye la 23.

El port (crates/app/src/cuerpos.rs:609, `posar_tronco`) mezcla las 9 a 13 y pone los brazos de la 23 con granada, pero
**sin granada deja las 14 a 21 con la animación de andar o de estar quieto**. El arma cuelga de la articulación 21, así
que también queda mal puesta y no sube ni baja con la mirada.

Medido con los dos modelos de 12_1 (la 24 tiene 21 fotogramas y 22 articulaciones), con la mirada al centro:

| Animación de base | Diferencia de las articulaciones 14 a 21 |
|---|---|
| quieto | 12° a 38° |
| agachado | 11° a 47° |
| andando adelante | 23° a 92° |

Con la mirada en los extremos llega a 137°. En la imagen (12_1 a dos, paso 60, el rival quieto y visto de cerca),
poner los brazos como en el C cambia 32 627 y 40 980 píxeles de 1920×1080 en dos vistas, todos en la zona de los
brazos y el pecho del rival.

Además:

- **Documento falso.** `docs/divergencias.md:687` dice «El tronco sigue la mirada como en `Player_PoseBody`» y no
  declara lo de los brazos. También falla la fila «Cuerpo visible del jugador (LEVEL2P)» de F10a.md, y el comentario de
  `posar_tronco` describe los brazos solo con granada.
- **Sin prueba.** Con la llamada a `posar_tronco` quitada, pasan todas las pruebas de `app`.

**Arreglo:** sin granada, copiar las 14 a 21 de `mirada`; con granada, dejarlas como están (la 23). Hace falta una
prueba con el disco que mire las tres zonas (0 a 8, 9 a 13 y 14 a 21), con y sin granada, y que falle sin el cambio.

## 1. `replay oraculo` (pedido 1): no es de F10a

| Commit | Sale con | Salida |
|---|---|---|
| c61255d | 0 | |
| a547842 | 0 | |
| f4ed9d4 | **1** | `nivel_4_2` y `nivel_5_1` cambian |
| b1bc940 | **1** | idéntica a la de f4ed9d4 |
| 637f767 | **1** | idéntica a la de f4ed9d4 (58 grabaciones, 20 iguales, 2 cambian) |

Confirmado: viene de f4ed9d4 y no cuenta contra F10a. Frente al nativo:

- **4_2 se aleja.** De 3 a 5 líneas distintas y de 74 a 393 pasos sumados. Aparece `g_LevelPropsBroken`, distinto desde
  el 1576: el port rompe un objeto que el nativo no rompe. Sonidos iguales, de 1528 a 1515; pedidos por el port, de 166
  a 175 (el nativo, 168).
- **5_1 es mixto**, en una corrida que ya iba desincronizada desde el paso 8. Mejoran algo los pasos sumados (de 37163 a
  36942) y los de los campos globales y del jugador (de 9097 a 8474). Pero `g_LevelPropsBroken` se separa en el 462 y no
  en el 1360 (de 440 a 1193 pasos; el nativo rompe 0 y el port 2). Las líneas distintas suben de 51 a 57 y los sonidos
  iguales bajan de 1458 a 1443.

En los dos niveles, lo que f4ed9d4 añade (objetos rotos) **el nativo no lo hace**. No conviene actualizar los `.estado`
sin mirar antes ese commit.

## 2. Las cuatro trazas de e38e2cc (pedido 2)

- Quitada la huella, las cuatro son idénticas a las de b1bc940. Líneas distintas: `combate_1_1`, 1 (paso 836);
  `combate_1_3`, 1 (paso 582); `combate_dos_jugadores_1_1`, 1672 (desde el 129); `piloto_dos_jugadores_1_1`, 3406
  (desde el 195).
- La causa es la que dice: con el trozo de `jugador.rs` de e38e2cc quitado y las trazas de b1bc940, `replay todas` da
  20 grabaciones y 0 distintas.
- Es fiel: `Player_Reset` e `inl_ResetPlayer` solo ponen a 0 `aimPitch`. `crossX/Y` y `ctlModePrev` solo se inician en
  `Player_Init`.

## 3. Red y un jugador (pedido 3)

- **Un jugador: igual.** Capturas de b1bc940 y 637f767 idénticas en 1_1, 1_2, 3_1, 9_4 y 12_1, en los pasos 8 y 300.
  La primera captura de 1_1 en el paso 8 salió distinta; repetida seis veces por commit, siempre da la misma imagen en
  los dos. HUD, sonido, pausa y mandos los he comprobado leyendo el código: con un solo local toma los caminos de antes.
- **Red: la simulación no cambia** (`lockstep`, 6 de 6), **pero lo que se ve en 12_n sí** (O1).

## 4. Contra el C de LEVEL2P (pedido 4)

Coincide, leído función a función:

- **Franjas y orden de dibujo** (`DrawFrame`, `DrawSplitLine`): mitades de 0x78, línea en 0x76-0x78 y 0-2, ausente en
  pausa; línea y radar por encima; sin cielo.
- **Radar** (centro 0x3C, 0x2C; radios 12 y 16), **mira** (0x47, sin subida) y máscara del francotirador de LEVEL2P.
- **Fundidos y destello** de cada vista. El de la pausa es global (`ScreenFade_Find`).
- **Pausa** (`Pause_Update`): con los dos START gana el jugador 1, la maneja quien la abre, START anula la
  desconexión, espera de 0xA, textos y paneles de cada mitad.
- **Marcador y resultados** (`Match_ShowResults`): al morir el otro, cada 256 pasos vivo y 32 muerto; SELECT solo
  vivo; en los resultados sale el SELECT de cualquiera.
- **Sonido** (`Sound_CalcVolume`): las 687 llamadas del nativo a dos coinciden (5691 en total).
- **Cuerpo**: elección de animación, velocidad y avance. La postura no: E1.

## 5. Las pruebas sin cada cambio (pedido 5)

He quitado 32 cambios, de uno en uno, y he corrido las pruebas del crate.

| Cambio quitado | Falla |
|---|---|
| la mira al reaparecer | `la_mira_de_dos_sigue_al_reaparecer` |
| campo de visión, viewport, borrado de la 2.ª vista, recorte y líneas del HUD (5) | `dos_vistas_en_sus_mitades`; las líneas, también `media_pantalla_en_su_mitad` |
| botones de cada mando; plazas fijas | `cada_mando_lleva_sus_botones`; `cada_mando_sigue_en_su_plaza` |
| volumen a la mitad; segundo oyente en la voz | `con_dos_cada_canal_es_de_un_jugador` |
| mira sin subida, radar encima, línea de separación, alto del panel (4) | `el_hud_de_cada_mitad` |
| orden de la pausa; pausa por desconexión | `quien_abre_la_de_dos`; `por_desconexion_start_ya_cierra` |
| un solo mando es del 2 | `con_uno_solo_es_del_segundo` |

**Lo que no cubre ninguna prueba** (15 cambios quitados y todo pasa):

- `lib.rs`: los dos oyentes que se pasan al sonido, el comando del jugador 2, que la pausa la maneje quien la abre, la
  pausa por desconexión en el visor, el SELECT de cada uno, la reescritura del marcador, la vibración de cada mando, el
  fundido de cada vista, el cielo a dos y dibujar los cuerpos.
- `hud.rs`: el alto del fundido y del destello, la máscara de la mira en media pantalla y los textos durante la pausa.
- `cuerpos.rs`: `posar_tronco`. **Aquí el hueco esconde E1.**

Los otros 14 los he leído contra el C y no he encontrado fallo detrás.

## 6. Verificación en 637f767

| Comprobación | Resultado |
|---|---|
| `cargo fmt --all --check` | 0 |
| clippy `--all-targets -D warnings`; clippy de wasm32 | 0 y 0 |
| `cargo test --workspace` con el disco | 0 (878 pasan, 1 ignorada) |
| `cargo test --release --workspace` con el disco | 0 (878 pasan, 1 ignorada) |
| `replay todas` | 0 (20 grabaciones, 0 distintas) |
| `replay oraculo` | 1, ya en la base (apartado 1) |
| los otros cinco commits por separado: fmt, clippy, `test --no-run` | 0 |

## Observaciones (no bloquean)

- **O1. «El camino de red no cambia» (F10a.md) es inexacto.** En 12_n en red cambian tres cosas visibles: los cuerpos de
  los demás, el marcador, que se reescribe mientras se ve, y SELECT, que ya no hace nada estando muerto. Las tres siguen al
  C y están en `divergencias.md`.
- **O2. Los 14 huecos de prueba** del apartado 5. Los que más convienen son el comando del jugador 2, los oyentes, quién
  maneja la pausa y el fundido de cada vista.
- **O3. `cargo test -p app --lib` se cuelga a veces, y ya pasaba antes.** En 100 repeticiones con tope de 15 s, b1bc940 no
  acaba 5 veces y 637f767, 4. En los registros, las que se quedan sin acabar son las de
  `Gpu::headless`. F10a no añade ninguna. Puede ser la misma familia que el `STATUS_HEAP_CORRUPTION` de T10R y F7,
  pero no lo he comprobado.
- **O4. Sin probar**: dos mandos físicos, el sonido de oído y el navegador, como ya dice F10a.md.

VEREDICTO: SE REHACE

- **E1.** `posar_tronco` (crates/app/src/cuerpos.rs:609): sin granada, las articulaciones 14 a 21 tienen que salir de la
  animación 24 (`Player_PoseBody`, level2p/player.c:3310-3351). Hoy se quedan con la de andar o estar quieto, y brazos y
  arma del rival salen mal puestos. Hay que corregir también `docs/divergencias.md:687`, el comentario de la función y
  F10a.md, y añadir una prueba que falle sin el cambio.
