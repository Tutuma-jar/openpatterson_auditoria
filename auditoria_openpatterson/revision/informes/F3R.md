# F3R — Revisión de la tanda F3 (sonido del nivel)

Revisados los commits `3dbf099..88ff8e6` (base `70f5126`) en un worktree aparte (`worktrees\F3R`, detached),
con `CARGO_TARGET_DIR=C:\Proyectos\Open Patterson\target_revision_F3R` y
`OPENPATTERSON_DISC=C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`. No he tocado el checkout del repo.
Leídos: `COMUN.md`, `COMUN_R.md`, `F3.md`, `informes/F3.md` y los tres commits.

## 1. Fiel al decomp

| cambio del port | C | veredicto |
|---|---|---|
| `fundir.push` antes de `sonido_sacar` (`crates/sim/src/mundo.rs`) | `Player_SelectWeapon`, `player.c:1859`: `Sound_FadeOutObj(obj, 0xA)` antes del `Sound_Play` de `drawSnd`; única llamada en `src/level` y `src/level2p` (`level2p/player.c:2590`) | igual: el sonido de sacar no se apaga, los anteriores del paso sí (índice `antes`) |
| `Mundo::fundir_voces`: `Oido::vida = min(vida, edad + 10)` | `Sound_Update` (`sound.c:122-138`): el fundido baja en el mismo fotograma; a 0, `Sound_KillVoice` pone `g_VoiceState[voice] = 0` (`sound.c:492`) y `QRY_HEARS` exige `g_VoiceState & 1` (`anim_cmd.c:1109`) | igual: se oye en F+1…F+9, no en F+10; en el port `edad < vida` da lo mismo |
| `apagar` (`crates/app/src/sonido.rs`) | `l -= l >> (fadeOut/7 + 3)`, mínimo 0, `--fadeOut == 0` mata | igual (prueba con los diez valores) |
| fundido antes de repetir los bucles | la repetición está en la rama `else` de `Sound_Update` (`sound.c:160-170`), tras `Obj_UpdateAll`, y `Sound_PlayOnVoice` pone `fadeOut = 0` (`sound.c:427`) | igual |
| `OpcionesSonido::de` | `Level_ReadOptions` (`cd.c:735`, `cd.c:739`): `sound = sfxVolume·0x2A`, `stereo = sfxStatus == 0` | igual; `sonido_mono` del progreso es `sfxStatus` (0/1/2, `flujo.rs:1922`) |
| `volumen_musica` | tabla de `Music_KeyOn` | igual |
| `volumen_distancia_con`, voz plana, mono | `sound.c:649`, `sound.c:330/391/437`, `sound.c:690-693` (media `(l+r)>>1` en los dos) | igual; estos son todos los usos de `g_LevelParams.sound`/`stereo` en `src/level` |
| `switch` de `AnimCmd_PlaySound` | `anim_cmd.c:192-206` (0, 1, 3) | igual; con múltiplos de 0x2A solo casa el 0, como dice el comentario |
| `Pausa::efecto`, `clic`, `sonada` | `Pause_Update` (`main_loop.c:772-830`): `SND0_PAUSE_MOVE` 0x10000/0x10000 al mover, `SND0_CLICK` 0x20000/0x8000 una vez por pulsación (`g_PauseKeySound`), también en la confirmación | igual; el volcado del nativo da los 6 sonidos y la prueba los compara llamada a llamada |
| `paso_pausa` | `MuteVoices` pone tono 0 (las voces se quedan quietas), `Sound_Update` sigue (`main_loop.c:185`): envejecen, corte a 351, el fundido acaba | igual dentro de lo que la divergencia «En la pausa» declara |

No he visto ramas ni constantes de lo pedido sin portar. `fadeN = 0` no se porta con razón: no hay ninguna llamada
con `fadeN` distinto de 0.

## 2. Las pruebas fallan sin el cambio (mutaciones en el worktree)

| mutación | resultado |
|---|---|
| M1: quitar `fundir.push` (`mundo.rs`) | `f3_sonido::fundido_al_sacar_el_arma` falla en `aire_12_5_2849` paso 1; `grabaciones_de_regresion` falla |
| M2: quitar el recorte de `Oido::vida` en `fundir_voces` | `grabaciones_de_regresion` falla (huella); `f3_sonido` pasa (no lo mide: esperado) |
| M3: `Pausa::efecto` siempre `None` | `igual_que_la_del_nativo` (línea 399), `la_x_actua_al_soltarla`, `cambiar_de_opcion_suena` fallan |
| M4: `apagar` sin bajar | `el_fundido_baja_y_mata_la_voz` falla |
| M5: `estereo` siempre `true` | `opciones_del_nivel` y `sin_estereo_la_media_en_los_dos_lados` fallan |

Con el código entregado, `f3_sonido` (con `ORACULO_VECTORES=oraculo_moh\vectores_t9`, release) da
«70766 pasos, 290 fundidos; 39 … acaban antes …, 7 sin traza ni acuerdo», como dice el informe.

**Las 7 grabaciones que salta la prueba**, medidas aparte (prueba temporal en el worktree, ya borrada), sin cortar:

| grabación | fundidos del nativo | del port | primera diferencia |
|---|---|---|---|
| `caida_12_2_1418` | 1, 1429 | 1 | 1429 |
| `caida_12_2_1647` | 1, 1683 | 1, 1651 | 1651 |
| `caida_12_2_1684` | 1, 1714, 4714 | 1, 1746 | 1714 |
| `caida_12_5_1607` | 1, 1619, 2917, 4617 | 1, 1469 | 1469 |
| `empujon_12_2_553` | 1, 1714, 4714 | 1, 1746 | 1714 |
| `toque_12_4_6665` | 27 | 28 | 804 (nativo 808); 26 en el mismo paso |
| `azar_12_6` (traza vacía) | 1 | 1 | ninguna (76 pasos) |

Son las entradas de `recoger_12_2`, `muere1_12_2`, `mata2_12_2`, `mata2_12_5` y `pot_12_4`, que la prueba ya mira con
su traza y su acuerdo. Las diferencias llegan todas después de que la partida ya es otra: `mata2_12_2` tiene el
acuerdo en 121 y `mata2_12_5` en 584; `pot_12_4` se corta por ranura o salud en el paso 791 (lo he medido), antes
del 804 de `toque_12_4_6665`. En esas 7 no se esconde ningún fallo del fundido.

## 3. Trazas

Medido sobre las 10 `.traza` cambiadas (sin la columna de la huella, `diff` vacío en las 10): solo cambia la huella,
en 60, 160, 128, 60, 20, 60, 100, 120, 320 y 80 líneas, como dice el informe. Se explica por el recorte de los
`Oido` (M2 lo confirma). `pausa_salir_1_1.pausa`: las 472 líneas, sin la cuarta parte, son idénticas a las de antes.

## 4. Red

`lockstep` en verde (en el árbol final y en `6604a53`). `Mundo::fundidos` va con `#[serde(skip)]` y se vacía en
cada paso, sin pasar por la huella. Las opciones de sonido son de la aplicación, no de la simulación: no hace falta
llevarlas en `Arranque`/`OpcionesPartida`.

## 5. Documentos

`docs/divergencias.md` y el README dicen la verdad: quitada la entrada del fundido, y la de la pausa, la del
volumen y las opciones de sonido corregidas. No queda ninguna frase vieja («volúmenes por defecto», «sin los
sonidos»).

## 6. Verificación

En el worktree, en `88ff8e6`, con el disco: `cargo fmt --all --check` 0, `cargo clippy --workspace --all-targets
-- -D warnings` 0, `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` 0, `cargo test
--workspace` 0, `cargo test --release` 0. Cada commit por separado: `3dbf099` y `6604a53`, clippy 0; `3dbf099` con
las pruebas de la pausa, `6604a53` con `grabaciones_de_regresion` y `lockstep` en verde.

## Observaciones (no bloquean)

- O1. **El silencio de «sin efectos» en el nivel.** La divergencia dice que, si el `SsSetMute(1)` de la shell sigue
  tras `SpuInitHot`, «depende de libsnd y libspu». Pero el decomp contesta casi del todo: al arrancar el nivel,
  `Level_InitSystems` (`main_loop.c:59`) llama a `Sound_Init`, y esta a `SsInit()` y a
  `SpuSetCommonMasterVolume(0x3FFF, 0x3FFF)` (`sound.c:33-34`). Lo más
  probable es que en el original el nivel suene en mono con `sfxStatus` 2, que es lo que hace el port. Convendría
  citarlo en la divergencia, en vez de dejarlo como pregunta abierta. No hay nada falso: lo de dentro de `SsInit`
  sigue sin decompilar.
- O2. **El recorte de lo que oyen los soldados no tiene dato del nativo.** Leído contra el C, es correcto
  (`Sound_KillVoice` borra `g_VoiceState` en el acto, `sound.c:492`). Solo lo defienden las trazas (M2). En ninguna
  grabación un soldado actúa distinto: las columnas de las trazas no cambian y, según el informe, los `.estado` de
  `replay oraculo` tampoco (esto último no lo he repetido).
- O3. **El cableado de la aplicación no tiene prueba.** Ninguna prueba falla si se quita la llamada a
  `self.sonidos.opciones(...)` (`lib.rs:1526`), el reparto de `mundo.fundidos` en `Sonidos::paso` o el corte
  `i < f.antes`. Lo he leído y está bien. El nativo no vuelca la mezcla, así que no hay más dato.
- O4. En `efecto_pausa` el oyente es la posición del jugador; el original usa `g_pCameraObj` en
  `Sound_CalcVolume`. Como la voz sale del jugador, la diferencia es la altura de los ojos: cosmética.

VEREDICTO: OK

Errores: ninguno.
