# F1R — Revisión de la tanda F1 (trucos de campaña y `m_secret`)

Revisado: `d1e45e6..ece0930` sobre `83fd4bf`, informe `informes/F1.md`. Worktree aparte
`C:\Proyectos\Open Patterson\worktrees\F1R` (detached en `ece0930`, ya quitado), `CARGO_TARGET_DIR=target_revision`,
disco `C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`, vectores `oraculo_moh\f1\vectores_f1`.

## 1. Fiel al decomp

Leído cada cambio junto al C:

| truco | C | port | veredicto |
|---|---|---|---|
| CHEAT_AMMO al empezar | `main_loop.c:243-252`: con el truco `ammo = ammoMax` **dentro** del bucle, antes de elegir la primera ranura con munición | `armas.rs` `reiniciar`: llena antes de `primera` (antes de F1, `municion_llena` llenaba **después** de elegir) | fiel; además arregla el orden |
| CHEAT_AMMO al recargar | `projectile.c:1339-1360` (`Player_Reload`, `inf`) | `armas.rs` `recargar` | fiel |
| CHEAT_AMMO, granada | `player.c:1639-1642` (`Player_ThrowGrenade`) | `armas.rs` `lanzar` | fiel |
| CHEAT_INVINCIBLE | `player.c:1330-1384`: sin `Obj_DefaultOnDamage` la salud no cambia y todo lo de después depende de `health != self->health`; `ST_LANDED_HIT` y `Obj_DisarmParts` del soldado son de `Obj_DefaultOnDamage` (`obj_collide.c:719-735`) | `proyectil.rs` `danar_jugador` y `golpe_al_jugador` vuelven antes | fiel. La caída fuera del mundo es `Obj_Hurt` directo (`player.c:421,502`) y el port la deja igual (`jugador.rs:814`): bien |
| CHEAT_RICOCHET | `projectile.c:1229,1279,1318` (bala, cohete, perdigón del jugador) | `proyectil.rs:1431`: el mismo `rebote` que el potenciador de LEVEL2P, que ya cubre los tres | fiel |
| CHEAT_RAPID_FIRE | `player.c:1784-1811`: tramos <20 ×4, 20-29 igual, 30-34 >>1, ≥35 >>2, mínimo ±1; `fireWait = abs(autoFire)` | `armas.rs` `espera_rapida`, `disparar` | fiel (con `g_HeapFree` fijo, declarado) |
| CHEAT_ALARM | `prop.c:720-741`; dos llamadas a `Alarm_Create` (`prop.c:877`, `anim_cmd.c:1795`) | `alarma.rs` `sonido_truco` desde `encender_alarma`, que sirve a las dos; `rand.hasta(n)` = `(rand()*n)>>15` | fiel |
| CHEAT_TAF | `main_loop.c:1005` (también `level2p/main_loop.c:967`), `load_scene.c:592` | `nivel.rs` `cargar_con`, variante por `o.trucos` (LEVEL y LEVEL2P) | fiel |
| CHEAT_WIREFRAME | `main_loop.c:982`, `free_later.c:80` | `render::escena::tsp_alambre` | aproximado y declarado como divergencia |
| LEVEL2P | `src/level2p` solo lee `CHEAT_DROPS`, `CHEAT_TAF`, `CHEAT_WIREFRAME` y `CHEAT_AMMO` (`main_loop.c:301`, `player.c:2384`) | `truco::DE_PARTIDA` = esos cuatro | fiel |
| `m_secret` | `secret_menu.c:72-213`: fila `id` = bit `1<<id`, visibles/abiertas las ganadas, opción según `cheatsOn`, cursor en la primera abierta; START/X → `CMD_RIGHT`, triángulo sale con `SFX_BACK`, arriba/izquierda y abajo/derecha suenan si la fila está abierta; sonido 0x12/0x13 en el id 1 y 0xD en el resto | `flujo.rs` `secreto_entrar`, `leer`, `secreto_cambiar` | fiel |
| entrada de opciones | `option_menu.c:49-59`: solo se oculta el vídeo | `flujo.rs:689`: ya no se deshabilita la 1 | fiel |
| lanzar con trucos | `shell_main.c:903-907` (sin nota: solo DROPS y TAF) | `progreso.rs:284-286` (ya estaba) y `app/src/lib.rs:1508-1520` | fiel |

Nada de lo que pedía F1.md queda sin portar. La red: los trucos viajan en `Arranque.partida.trucos`
(`OpcionesPartida`, serializable); `Mundo.partida.trucos` sale de `configurar_partida`. Grabación v6 con lectura de v5
y v4 (`municion_llena` → `MUNICION`).

## 2. Las pruebas fallan sin el cambio

En el worktree, con las pruebas intactas, anulé las ramas del port (`if false && self.infinita` en `reiniciar` y
`recargar`, granada siempre gastada, `fuego_rapido` apagado, `rebote` sin el truco, las dos vueltas de invencible y el
truco de `encender_alarma`):

- `cargo test -p sim --lib`: fallan las 7 unitarias nuevas (`con_el_truco_la_sirena_es_otra`,
  `con_municion_infinita_{recarga_sin_gastar,empieza_todo_lleno,la_granada_no_se_gasta}`,
  `el_fuego_rapido_acorta_la_espera`, `con_el_truco_de_rebote_las_balas_rebotan`,
  `con_el_truco_de_invencible_las_balas_no_quitan_salud`).
- `tools/oraculo/tests/f1_trucos.rs` con los vectores: fallan 4 de 5 (`player_reload`, `player_fire`,
  `player_on_damage`, `bullet_create`); `alarm_create_truco` **pasa** (ver O1).
- `flujo.rs` de `83fd4bf` con la prueba nueva: `disco.rs::la_pantalla_de_trucos` falla (disco.rs:1034).

Con el cambio, `f1_trucos` da lo del informe: Player_Reload 57/57, Player_Fire 131/131, Player_OnDamage 22 golpes,
Bullet_Create 131 (855 en el port), Alarm_Create 1.

## 3. Trazas

Las 20 `.traza` cambian por la huella (campos nuevos en `Jugador`/`Armas`), y `grabaciones_de_regresion` (disco.rs)
las reproduce igual. Comparadas sin la columna de la huella (83fd4bf frente a ece0930):

- iguales: `dos_jugadores_1_1`, `escalera_*` (3), `paseo_*` (3);
- distintas: `combate_*` (3), `piloto_dos_jugadores_1_1` y **todos** los `piloto_*`, incluidos `piloto_2_1` y
  `piloto_3_1` (5400 de 5400 líneas). En esos dos el jugador empezaba en la ranura 1 o 2 con 0 de reserva y ahora en
  la 0 con 7 en el cargador y 999 de reserva: las grabaciones llevan munición llena, y el cambio viene de que
  `CHEAT_AMMO` llena ahora **antes** de elegir el arma inicial (`main_loop.c:248`), no de la recarga.

El cambio es correcto y se explica por la tanda, pero el informe dice otra cosa (E1). `replay oraculo`: 44
grabaciones, 0 cambian respecto a su `.estado` (incluido `shell_opciones` tras `ece0930`).

## 4. Red

`crates/net/tests/lockstep.rs` en verde dentro de `cargo test --workspace` (debug y release). Lo nuevo va en
`Arranque.partida.trucos`.

## 5. Documentos

- README: `--trucos`, `--municion` y la pantalla de trucos, correctos.
- `docs/divergencias.md`: la entrada nueva de alambre es correcta; la de fuego rápido tiene una frase falsa (E2).
  La quitada de «Pantallas de la shell que faltan» es correcta.
- `grabaciones/oraculo/README.md` y `tools/nativo/README.md`: correctos.
- `informes/F1.md`: dos afirmaciones falsas (E1, E3).

## 6. Verificación

En el worktree, `ece0930`: `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`,
`cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings`, `cargo test --workspace` (sin la variable)
y `cargo test --workspace --release` con `OPENPATTERSON_DISC=<disco>`: todo con salida 0. Commit a commit
(`d1e45e6`, `f6af05a`, `c244b41`, `bbac592`, `4c4121c`): clippy `--all-targets -D warnings` y `cargo test --workspace`
con salida 0.

## Observaciones (no bloquean)

- **O1.** `alarm_create_truco` compara con el nativo solo `sim::alarma::sonido_truco` con la semilla de la llamada:
  si `encender_alarma` deja de usarla, la prueba sigue pasando. Lo cubre la unitaria `con_el_truco_la_sirena_es_otra`.
- **O2.** Dos comentarios de documentación mal puestos: `jugador.rs:637-639`, el de `reglas_partida` acaba encima de
  `Jugador::truco` y `reglas_partida` se queda sin él; `escenario.rs:168-169`, el de `Escenario` («Todo lo fijo del
  nivel…») acaba encima de `MODELO_ALARMA_TRUCO` y `Escenario` se queda sin él.
- **O3.** Ninguna prueba cubre que la shell lance el nivel con `trucos_activos` (`app/src/lib.rs:1508-1520`).
- **O4.** `Player_Reload` de LEVEL2P (0x80046500) no está en `src/level2p`; el port aplica la recarga infinita en la
  partida como el nativo, que toma la de `src/level`. No se ha comprobado contra el binario de LEVEL2P.
- **O5.** `m_secret` usa la posición de la fila como `item->id`. Con las 8 filas de la prueba de disco cuadra.
- **O6.** No he vuelto a medir los 49 KB de `MEMORIA_LIBRE_KB` (`oraculo_moh\f1\target_heap`).

## Errores

- **E1 (informe, «Trazas regeneradas»; también el mensaje de `f6af05a`).** El informe dice que `piloto_2_1` y
  `piloto_3_1` no llevan `--municion` y salen iguales sin la huella, y que las que sí lo llevan cambian solo porque
  recargar ya no gasta la reserva. Es falso: `piloto_2_1` y `piloto_3_1` cambian en las 5400 líneas (ranura inicial
  1/2 → 0, reserva 0 → 999). En las grabaciones con munición, el arma inicial cambia porque `CHEAT_AMMO` llena ahora
  antes de elegirla (`main_loop.c:248`). Hay que corregirlo en `F1_1.md`, con la lista real de trazas iguales y
  distintas y las dos causas.
- **E2 (`docs/divergencias.md`, «Sin el montón de la consola»).** «con menos de 35 KB libres el original la dejaba en
  la mitad, en el doble o en ±1» es falso. Según `player.c:1787-1811`: de 30 a 34, la mitad; de 20 a 29, la misma;
  con menos de 20, el cuádruple; ±1 es solo el mínimo de los dos primeros tramos.
- **E3 (informe, tabla de funciones, CHEAT_AMMO).** Las citas están cruzadas: dice `player.c:1640` (`Player_Reload`)
  y `projectile.c:1345-1356` (la granada). En realidad `player.c:1640` es `Player_ThrowGrenade` (la granada) y
  `projectile.c:1339-1360` es `Player_Reload`. Los comentarios del código están bien.

El código de la tanda es fiel al decomp y las comprobaciones dan 0. Los tres errores son de texto: los arreglan un
`F1_1.md` y un commit en `docs/divergencias.md`.

VEREDICTO: SE REHACE
