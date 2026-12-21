# F2R — Revisión de la tanda F2 (efectos de guion y V2)

Revisado: `a06b865..bcd3635` sobre `e63ea46`, en un worktree aparte (`worktrees\F2R`, `--detach`), sin tocar el
checkout. Disco: `C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`. Nativo:
`oraculo_moh\target\i686-pc-windows-msvc\release\nativo_level.exe`.

## 1. Fiel al decomp

### Explosiones de guion (`a06b865`)
- `SpawnEffect` (`event.c:122-173`): los parámetros de `Explosion_Create` por clase coinciden con el port
  (`guion.rs:1084-1086`): 0/5 → (0x3C, 0x40000, ×7), 4 → (0x320, 0x140000, ×3), 7/8 → (0xF, 0x20000, ×5).
- `Explosion_Create` (`explosion.c:481-495`): `boundRadius = spread·5`, `parts->radius = spread·radiusMul`, daño
  0x640000 en LEVEL2P → `crear_explosion` (`proyectil.rs`) usa `DANO_EXPLOSION_2P` con partida activa. Bien.
- Máscara de la 4 (`event.c:159`, sin `OBJ_PLAYER`): comprobé que, aunque el jugador lleva `OBJ_EXPLOSION` en su
  máscara (`player.c:1161`), la explosión entra con `ObjList_InsertAfterCamera` (`explosion.c:508`) y la cámara es
  la cabeza de la lista (`load_scene.c:431-444`), así que siempre va **antes** que el jugador y manda su máscara
  (`objects.c:1139`): la 4 nunca daña al jugador. El port (`a_jugadores`) es fiel.
- `Obj_BoundsTouch` antes de `Obj_PartsTouch` (`objects.c:1142`, `:1151`; `obj_collide.c:963-975`): portado para
  jugadores y soldados (`Objetivo::limites`). **Falta para las granadas** (E1, abajo).

### V2 (`f6f2e0d`)
- `V2_Update` en vuelo (`v2.c:353-370`) = `v2::vuelo`: fase `<< 8`, vuelta a 0 en 0x1000, `rot.x/z` de partida +
  `rcos/rsin << 10`, `rot.y += 0xC80000`, `vel.y = -0x12C0000`. Bien, y en el mismo orden (tras
  `Obj_CheckAnimTriggers`/`Obj_UpdateAnim`, que puede llamar a `V2_StartDive`).
- `V2_StartDive` (`v2.c:647-665`): `vel = 0`, variables 2/6/7/8 y petición 1. Bien.
- El V2 no lleva `OBJ_FROZEN` (`v2.c:568-569`: `OBJ_COLLIDES | OBJ_PROP`) ni `OBJ_GRAVITY`: `Obj_Move`
  (`objects.c:1595-1622`) gira la velocidad con su matriz → `mover_objeto` con `TYPE_V2` en `mueve`. Bien; la falta de
  choques está documentada.

### Fuentes de humo (`8a90739`)
- `SmokeSource_Create`/`SmokeObj_Create(0xF)`/`Smoke_Init(0x42, 0x7FFF, 0, 0, 1, 0, −0x32, −0x64, −0x32, 0x64,
  0x14, 0x64, 0xF, 0, 0xF, 0, 0x70000, 0x14, 0, 0, −0x800, 0, 0x18000, 0xF0000, 0, 0, 4, 5, …)` (`debris.c:515-546`)
  contra `HUMO_FUENTE`: flags 0x42 = `SMOKE_CENTERED | SMOKE_PER_PUFF` (`level.h:1972-1978`), sin `SMOKE_ACCEL` ni
  `SMOKE_DRAG`; dispersión (0xF, 0, 0xF) centrada; `speedRand >> 16` = 7; vida 0x14; espera 0. Todo coincide.
- `Smoke_Update` (`particles.c:323-571`): `RAND` solo con rango ≠ 0 (también la dispersión centrada con rango 0, que
  no gasta número), orden de números x, y, z, vel x/y/z, rapidez, vida. `paso_con` lo sigue.
- No se actualiza en el paso en que nace (va delante de quien llama, tras la cámara). Bien.
- Dibujo: U = `(0x360 & 0x3F)·4 + imagen·0x20` = 0x80…, V = 0xC0, página (0x340, 0x100), CLUT (0x370, 0x1FD), gris
  `vida << 4` en un byte. Coincide con `SmokeObj_DrawPuffs` (`debris.c:404-460`). El cambio de imagen por pasos de
  vida está documentado.

### Ametralladora fija (`bcd3635`)
- La búsqueda de los soldados (`2e00ff08 0 1772`: sub 0xFF) es `Obj_FindNearestOfType` (`ai_sight.c:387-416`); el
  arma entra en la vista con `vivo = !muerto` (el original salta `OBJ_DEAD`). Bien.
- `AnimCmd_RequestTo`/`StateTo` llegan a su `anim` (`Mundo::aplicar`). Bien.
- La `instancia` es el índice entre las armas que existen, no el contador `g_FixedGunInstances` (`prop.c:456-463`),
  que no se reutiliza al borrar. Ninguna consulta del disco la usa (la búsqueda es por cercanía): observación O3.

## 2. Las pruebas fallan sin el cambio (mutaciones en el worktree, con las pruebas sin tocar)

| mutación | resultado |
|---|---|
| M1: daño 0 y ×5 en las clases (como antes) | `las_explosiones_de_guion_danan_salvo_la_grande_al_jugador` FALLA |
| M2: sin filtrar `a_jugadores` | la misma FALLA (la 4 mata al jugador) |
| M3: sin la esfera de límites de los objetivos | **150 ok**: nada lo detecta (O1) |
| M4: sin `vel.y` del V2 en vuelo | `game::disco::guiones_de_la_campana` FALLA («sin ganar: 9_4») |
| M5: sin el paso de las fuentes de humo | `el_efecto_2_crea_una_fuente_de_humo` FALLA |
| M6: armas fuera de la vista | `los_soldados_piden_a_la_ametralladora_fija` FALLA |
| M7: sin entregar las peticiones al arma | la misma FALLA |

El giro y el bamboleo del V2 dentro del mundo (la llamada a `v2::vuelo` en `paso_v2`) solo los prueba la unitaria
de `vuelo` y una espiral que rehace el movimiento en la propia prueba (O2).

## 3. Trazas
Los motivos de cada commit se sostienen (huella por campos serializados nuevos o quitados). Con un `replay`
compilado desde el worktree: `replay todas` → **20 grabaciones, 0 distintas**; `replay oraculo` → 44, **0 cambian**
respecto a su `.estado`.

Aviso para la orquestadora: el primer `replay todas` me dio «20 distintas desde el paso 0» porque
`target_revision\release\replay.exe` lo había dejado otra revisora (F1R/F3R comparten `target_revision` a la vez).
Los ejecutables de arriba del directorio de compilación se pisan entre worktrees; repetí con un directorio propio
(`target_revision_f2r`, ya borrado). Las pruebas de `deps\` no se ven afectadas (llevan el hash de la ruta).

## 4. Red
`crates/net/tests/lockstep.rs` en verde (dentro de `cargo test --workspace --release`). F2 no añade opciones de
partida: lo nuevo es estado del `Mundo` (`fuentes_humo` con `serde(default)`, campos de `Explosion`).

## 5. Documentos
`docs/divergencias.md` y el README reflejan bien los cambios, salvo que la entrada de las explosiones de guion
nombra como excepción solo a los blancos sin esfera de límites y no a las granadas (E1).

## 6. Verificación completa
En el worktree, `CARGO_TARGET_DIR=target_revision`, disco pasado a mano: `cargo fmt --all --check` 0;
`cargo clippy --workspace --all-targets -- -D warnings` 0; `cargo clippy --workspace --target
wasm32-unknown-unknown -- -D warnings` 0; `cargo test --workspace --release` con `OPENPATTERSON_DISC`: todo ok.
`a06b865`, `f6f2e0d` y `8a90739` pasan solos `cargo clippy --workspace --all-targets -- -D warnings`.

## 7. Pruebas con el nativo: ¿se sostiene que no las haya?
Corrí `oraculo nativo` con los escenarios que ya existen en los niveles de F2 (`nivel_2_2`, `2_3`, `2_4`, `3_2`,
`5_3`, `5_4`, `9_4`, `arma_fija_9_4`, y `nivel_1_1`), y miré la cobertura:

| escenario | SpawnEffect | SmokeSource_Create | V2_StartDive | Obj_FindNearestOfType | AnimCmd_RequestTo | FixedGun_Update |
|---|---|---|---|---|---|---|
| 2_2, 2_4, 3_2, 5_4, 1_1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2_3 | 0 | 0 | 0 | 0 | 0 | 1779 |
| 5_3 | 0 | 0 | 0 | 0 | 0 | 0 (1 `Explosion_Create`, no de guion) |
| 9_4 | 0 | 0 | 0 (`V2_Update` 1800) | 0 | 0 | 1793 |
| arma_fija_9_4 | 0 | 0 | 0 | 0 | 0 | 269 |

La conclusión de F2 se sostiene: **ningún escenario actual** llega a un efecto de guion, al picado del V2 ni a que
un soldado busque o pida al arma (en 2_3 y 9_4 hay arma y soldados, pero ninguno la busca). Cubrirlo exigiría una
entrada nueva planeada con el nativo en el bucle (como `arma_fija_9_4`, `oraculo_moh\t3\fija\iterar.py`) hasta el
guion que lanza el efecto; es posible, pero no lo pide la tanda. Sí es falsa la **razón** que da el informe (E2).

## Errores

- **E1 (bloqueante) — Las granadas no miran la esfera de límites ante las explosiones de guion 0 y 5.** En el original
  la explosión (antes en la lista) prueba `Obj_BoundsTouch` con la granada (`objects.c:1142`) antes que las piezas;
  la granada lleva `boundRadius = 0x4C` (`projectile.c:1211`, `Grenade_Create`). Con la clase 0/5 los límites
  (0x3C·5 + 0x4C = 376) son menores que las piezas (0x3C·7 + 50 = 470): una granada del jugador a 376–470 de una
  explosión de guion 0/5 estalla en el port (`proyectil.rs:2551`, solo `radio_pieza`) y no en el original. Es justo el
  radio que pedía la tanda, el mensaje de `a06b865` dice que los límites «con radiusMul 7 limitan» y
  `divergencias.md` solo exceptúa a los blancos. Corregir: mirar también los límites (`ex.radio` + 0x4C) en el
  bucle de las granadas (o documentarlo), con una prueba que falle sin ello.
- **E2 (bloqueante, del informe) — Afirmación falsa sobre el oráculo.** `informes/F2.md`, «Pruebas»: «el humo y la
  clase 4 son de niveles que no tiene ningún escenario del oráculo». Hay escenarios de todos ellos
  (`grabaciones/oraculo/nivel_2_2`, `2_3`, `2_4`, `3_2`, `5_3`, `5_4`, `9_4`); lo cierto es que en sus 1800 pasos no
  llegan a `SpawnEffect` (tabla del §7). Corregir la frase con lo medido.

## Observaciones (no bloquean)
- **O1**: ninguna prueba detecta quitar la esfera de límites de jugadores y soldados (M3). Con radiusMul 7 puede
  limitar (límites 300 + `boundRadius` del jugador, 200 en `player.c:1134`, frente a 420 + el radio de su pieza):
  convendría una prueba con un jugador en esa franja de una clase 0.
- **O2**: la integración de `v2::vuelo` en `paso_v2` (que el V2 del mundo gire y se bambolee) no la prueba nada que
  pase por `Mundo::paso`; `guiones_de_la_campana` solo exige que caiga.
- **O3**: `Otro::instancia` del arma es su índice entre las que existen, no `g_FixedGunInstances`; difiere si se
  borra una. Ningún programa del disco busca el arma por instancia.

VEREDICTO: SE REHACE

- E1: granadas sin `Obj_BoundsTouch` (0x4C) ante las explosiones de guion 0/5: detonan a 376–470, el original no.
- E2: el informe dice que no hay escenarios del oráculo en los niveles del humo y la clase 4; los hay, solo no
  llegan al efecto.
