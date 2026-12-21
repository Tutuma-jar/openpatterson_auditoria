# F8R: revisión de la tanda F8 (modelos y actores 3D de la shell)

Commits revisados: `bfac574`, `0041685`, `1adee43`, `e822c31` (base `29c6d6f`), con el informe `informes/F8.md`.
Trabajé en dos worktrees aparte, `worktrees\F8R` (en `1adee43`) y `worktrees\F8R_m` (en `e822c31`, para las
mutaciones), ya quitados. Usé `CARGO_TARGET_DIR` propios (`target_revision_F8R`, `_F8R_m`, `_F8R_nativo` y
`_F8R_recuento`) y el disco `MOH\Medal of Honor (USA).cue`. No toqué el checkout del repo.

## 1. Lo que F8 no portó «porque ningún dato lo usa» (punto 1 de la orquestadora)

**Medido en el disco.** Hice un recuento propio fuera del repo, con `assets::rsc` y `assets::sst`. Recorre los
**182 `.RSC` del disco** (no solo `GLOBAL.RSC`) y cada `.sst` que contienen:

- 29 guiones, todos en `GLOBAL.RSC`.
- **4 `REC_ACTOR`**, solo en `mtitle1.sst` y `mtitle2.sst` (dos en cada uno: `clerkb` de GLOBAL2 con `altRsc` 1,
  `clerka`/`clerkc` del `.rsc` del título). Todos tienen `flags` 0x3 (GT3), `hasShadow` 0 y `tex2` `NULL`.
- **56 `REC_KEY`**, ninguna con `blend` distinto de 0.
- **2 `REC_MODEL`** (uno por título, no fijos), con `name`, `texName` y `tex2Name` **los tres `NULL`**.

**Citado del C.** Todas las pantallas leen su guion de `g_pGlobalRsc`: las 27 creadoras con `Menu_ParseRsc`
(inlines.h:198) y el título con `Menu_Parse` (title_menu.c:55-61). Ninguna otra parte de la shell crea modelos: los
únicos `Model_Create` son menu.c:841 (`MenuModel_Load`), :948 y :961 (`Menu_LoadActors`). Con los tres nombres a
`NULL`, `MenuModel_Load` no carga textura ni modelo (menu.c:789-845), y `MenuModel_Draw` solo pone y repone
`SetGeomOffset` (menu_draw.c:383-414). Tampoco hay `TexList_Load` que mueva la VRAM.

`Model_StepLightBlend` muerta (model.c:526-538) y `MenuActor.hidden` que nadie escribe (shell.h:158): coinciden con
el C. Así que lo que el plan esperaba en «otras pantallas» no existe en el disco: no hay ningún modelo fuera del
título. Lo no portado está bien justificado.

## 2. Fiel al decomp

Leí junto al C `ActorTrack_Step` y `ActorTrack_NextKey` (actor_track.c:233-384), `MODEL_RTPT`, `MODEL_CULLED`,
`MODEL_IF_ON_SCREEN`, `MODEL_LINK` y `MODEL_BOX_TEST` (model.c:726-762), `MenuModel_Load` y `Menu_LoadActors`, y
`TitleMenu_Create` y `OnEnter` (title_menu.c:37-69, :125-135). También `PADBTN_TOGGLE` y `Pad_Update`
(pad.c:20-24, :125-154). `g_TitleCount` solo lo tocan la shell y `srand` (grep en `src/`), así que el nivel no lo
cambia y la vuelta lo trae bien en `Shell::volver`. El port hace lo mismo: el orden de la pista, el sonido solo con
`onSound` y `sfxId > 0`, `NextKey` sin sonido, la escala guardada y repuesta, y el descarte por caja y por cara.

La comparación con el nativo es la prueba fuerte: 16 grabaciones, 13 424 pasos con triángulos y 2,2 millones de
triángulos con la misma huella (cuántos, puntos, UV, colores, página, paleta y orden). El estado (cuenta y variante)
también es igual que el del nativo en `shell_modelos` y `shell_vuelta_titulo1`.

## 3. La comparación de triángulos compara de verdad (punto 3): mutaciones en el port

Cada mutación la hice sobre `e822c31` y corrí `cargo test --release -p oraculo --test f8_modelos`. La base pasa
(4/4).

| Mutación | Resultado |
|---|---|
| `DISTANCIA` 443 → 444 | falla (2262/2262 pasos distintos en `shell_modelos`) |
| `ZSF3` 0x155 → 0x156 | falla (todos los pasos) |
| color del modelo 0x80 → 0x7F | falla |
| `NCLIP` `opz <= 0` → `< 0` | falla |
| `tick_paso` 2 → 1 | falla |
| redondeo de la división UNR (`+0x8000` fuera) | falla (528 pasos) |
| luz alterna invertida | falla |
| `ASPECTO` 5/8 → 5/7 | falla |
| fondo de luz `<< 4` → `<< 3` | falla |
| `OT_MODELO` 0x100 → 0x101 | **pasa** (ver O1) |
| sin `dibujar_actores` en `Lista::pantalla` («sin el cambio») | fallan las 4 (port 0 triángulos) |
| variante siempre 1 (como `29c6d6f`) | fallan 3 (`titulo` 2 frente a 1) |
| sin `con_sonido` | falla `el_sonido_de_las_claves…` |
| sin sumar los flancos a `g_TitleCount` | fallan las dos de estado (`cuenta_titulo`) |

**Sonido.** Saqué mi propia presentación del nativo: compilé `nativo_shell` desde el worktree y lo corrí con
`--presentacion` sobre `shell_modelos.entrada`. Las muestras 0x0E7C0 y 0x09030 se encienden en los pasos 204, 594,
1300, 1690 y 2244, como dice la prueba. Los demás encendidos de esas muestras (199, 500, 1374…) caen en las
pulsaciones del cursor de la entrada.

## 4. Trazas

- **Las 21 `.nativo` regeneradas.** Comprobé campo a campo que **ningún valor que ya existía cambia**, línea a
  línea y con el mismo número de líneas.
- **Los `.gt3`, los `.estado` y las grabaciones nuevas** se explican por la tanda. Las trazas de nivel y las
  `grabaciones/*.traza` no cambian.

## 5. Red

No hay cambios en `crates/sim` ni en `crates/net`: la shell no viaja en la simulación. `lockstep` está en verde en
las dos verificaciones (debug y release).

## 6. Documentos

La entrada vieja de `docs/divergencias.md` está quitada y la nueva es correcta. Los añadidos al README (controles
de la shell) y a `tools/nativo/FORMATO.md` dicen la verdad.

## 7. Verificación completa (README §10, con el disco)

| Commit | fmt | clippy workspace | clippy wasm32 | `test --workspace` | `test --release` con disco |
|---|---|---|---|---|---|
| `bfac574` | 0 | sin avisos | sin avisos | — | — |
| `0041685` | 0 | sin avisos | sin avisos | — | — |
| `1adee43` (punto 2: su pasada propia) | 0 | 0 | 0 | 0 | 0 (110 grupos, 1700 pasadas, 0 fallos, con `lockstep`) |
| `e822c31` | 0 | 0 | 0 | 0 | 0 (110 grupos, 1704 pasadas, 0 fallos, con `lockstep`) |

Cada commit compila solo. `tools/nativo` compila en release desde el worktree.

## Observaciones (no bloquean)

- **O1.** El `.gt3` no guarda el puesto `#k` de cada triángulo en la tabla. Por eso no compara cómo se mezclan los
  triángulos con las imágenes (la mutación de `OT_MODELO` pasa). Lo medí aparte con mi presentación del nativo en
  los pasos 5, 300, 1000 y 2000 de `shell_modelos`: en el nativo y en el port los triángulos van seguidos, con 6
  primitivas debajo (las imágenes de profundidad 1022–1023) y las de profundidad 5 encima. Los triángulos caen en
  z 396–542, lejos de las imágenes, así que hoy no hay fallo detrás. Si se quiere blindar, la huella podría llevar
  `#k`.
- **O2.** El informe dice que las 21 `.nativo` cambian «por los dos campos nuevos». En 19 de ellas la regeneración
  añade además 8–16 campos de tandas anteriores (de `galeria` a `calib`), que esos volcados viejos no traían. Ahora
  se comparan y dan igual, y ningún valor existente cambia. Es una omisión, no una afirmación falsa.
- **O3.** En `docs/divergencias.md`, la mezcla de luces va en la lista de lo que «ningún guion usa». En realidad no
  se usa porque el C nunca la prepara (model.c:526-538), como sí dice bien el informe. Es una cuestión de matiz.
- **O4.** `Lista::triangulo` no limita la entrada a 0..0x5FF como las imágenes. Con `otz < 0x4E1`, `+0x100` y los
  `otBias` del disco (0) no se sale, así que no hay fallo.

VEREDICTO: OK

Errores bloqueantes: ninguno.
