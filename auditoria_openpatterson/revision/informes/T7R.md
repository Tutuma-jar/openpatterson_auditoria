# T7R — Revisión de T7 (M06: efectos, sonido y HUD), tercera vuelta

**VEREDICTO: OK.** Los dos errores de la segunda revisión (E1 y E2 de `T7R_2.md`) están resueltos, y no hay nada nuevo
roto. Errores pendientes: ninguno.

Revisado: el commit 7adf8a5 sobre d6abaf8, con `informes\T7.md`.
- Solo lectura. Las mutaciones se hicieron en worktrees `--detach` de `oraculo_moh\worktrees\` (`T7R` y `T7R_check`),
  ya quitados.
- Builds en `target_revision` y `target_revision_tmp`.
- Guiones y registros en `C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t7r3\`.
- No he mirado nada de moh99_native_making. El decomp lo he leído en local.

## 1. E1: el fundido de la muerte lo cuenta el juego

**El cambio en el juego** (jugador.rs):
- `avanzar_fundido_muerte(fundido, empieza)` hace lo mismo que el código que había en línea en `Jugador::paso`:
  - con `empieza` y sin fundido, lo pone a 1, y luego sube uno por paso;
  - `empieza` es «acabada la cámara de la muerte, o sin cámara», incluido el caso de `self.camara` sin `esc.camara`.
- `replay todas` da 20 de 20 iguales, así que el juego no ha cambiado.

**`color_fundido_muerte` frente a fade.c:12-52.** El fundido se crea en el paso en que el contador vale 2, con
`delay` 0x32, `steps` 0xF y `hold` 0 (con cámara) o 0x78 (sin cámara). Lo nuevo se actualiza en el paso siguiente
(`ObjList_InsertAfterCamera`).

| contador | qué pasa en el nativo | qué da el port |
| --- | --- | --- |
| de 3 a 52 | descuenta la espera; en la 52 llega a 0 y pone `onDraw` | antes de la 52, nada (`DIBUJA = 2 + 0x32`) |
| de 53 a 67 | los 15 pasos de color; en LEVEL la primitiva sigue con el color inicial, 0 | 52 a 67, `Some(0)` |
| 68 | `setRGB0` con el color final; con `hold` 0, `Obj_Delete` | con cámara, `None`: 68 es `fin_fundido_muerte(true)` = `PASOS_MUERTE` |
| 68 a 187 | sin cámara, se ve con 0xFF hasta que `hold` llega a 0 | `Some(0xFF)` hasta `fin_fundido_muerte(false)` = 68 + 0x78 |

Coincide. `negro_de_la_muerte` es «`color_fundido_muerte` da 0xFF», igual que antes: con cámara nunca, y sin cámara
de 68 a 187.

**La prueba ya no copia la lógica.** `fundidos_de_pantalla` hace esto con cada uno de los 11 fundidos:
- crea el contador con `avanzar_fundido_muerte(0, true)` en el paso en que el nativo crea el fundido;
- lo avanza con la función del juego;
- en cada paso de la traza compara `color_fundido_muerte`: nada durante la espera, 0 después;
- en el paso en que el nativo lo borra, el contador tiene que valer `fin_fundido_muerte(true)` y no dibujar nada.

Ya no hay `k` inventado. De fuera solo toma el paso en que se crea el fundido, y ese sale del nativo.

**Mutaciones** (`t7r3\mut.py`, sobre 7adf8a5):

| id | cambio | resultado |
| --- | --- | --- |
| x04 | el contador sube de 2 en 2 (la de T7R_2) | falla `fundidos_de_pantalla` |
| y1 | `DIBUJA = 2 + 0x31` (la espera) | falla `fundidos_de_pantalla` |
| y2 | color inicial `Some(1)` | falla `fundidos_de_pantalla` |
| y3 | se borra un paso más tarde (`>` en vez de `>=`) | falla `fundidos_de_pantalla` |
| y4 | el contador vale 2 al crearse, en vez de 1 | falla `fundidos_de_pantalla` |
| y5 | color final 0xFE (solo sin cámara) | nada: no hay grabación con muerte sin cámara |
| p04 | `empieza` siempre `true` en `Jugador::paso` | `t7_m06` nada; `replay todas`: 8 de 20 distintas |

**p04: basta con `replay todas`.**
- p04 no cambia cómo avanza ni cómo se dibuja el fundido. Cambia cuándo acaba la cámara de la muerte. Eso es de
  `Player_UpdateDead` (src/level/player.c), una fila de T3 que T3R ya aceptó como excepción, y de la cámara de la
  muerte.
- La prueba de `ScreenFade_*` toma ese paso del nativo, que es lo correcto para probar el fundido.
- Es el mismo caso que n04 y que O1 de T7R_2: la llamada desde otra parte del juego queda vigilada por `replay todas`,
  que es parte de la verificación obligatoria.

**y5:** es el riesgo que T7 ya declara (el fundido sin cámara, `hold` 0x78, no sale en las grabaciones). Leído frente
al C, está bien (tabla de arriba).

## 2. E2: las referencias del port

- **El guion:** `t7\refs_t7.py`, corrido contra mi worktree de 7adf8a5 (copia en `t7r3\refs.py`), da `mal 0`. Las 75
  filas con `equivalente_port` apuntan cada `ruta:línea (nombre)` a la definición de ese nombre. Las otras 21 dicen
  «ninguno» y son todas excepciones sin código.
- **Las cinco filas de T7R_2:** señalan el código que se arregló:
  - `ScreenFade_Update`: `FundidoVida::paso` y `FundidoVida::color`; `avanzar_fundido_muerte`,
    `color_fundido_muerte`, `fin_fundido_muerte` y `negro_de_la_muerte`; `avanzar`; `fundidos_reaparicion`.
  - `ScreenFade_Create`: `al_empezar`, `nuevo`, `cargar`, `vida_nueva_si_muerto`, `avanzar_fundido_muerte` y
    `restar`.
  - `Sparks_Update`, `Sparks_Create` y `Sparks_Spawn`: `chispas.rs` (`avanzar_chispas`, `crear_chispas`),
    `direccion_rafaga` y `gpf12`, y `Efectos::paso`.
  - Las notas ya no hablan de la «divergencia de sitio» ni de `NEGRO_VIDA`.
- **Muestra de lo que significa cada referencia:** 10 filas al azar (semilla 20261217) más las 8 filas tocadas
  (las cinco, `HitIndicator_Show`, `Smoke_SetPos` y `Text_Update`). Cada función señalada es la que hace lo de la
  función del C. Por ejemplo:
  - `Explosion_Update` → `paso`, `avanzar_luz`, `sacudir_cerca` y `paso_explosiones`;
  - `Sound_StopAll` → `callar`;
  - `HitIndicator_Show` → `flecha_golpe`, llamada desde `danar_jugador`;
  - `Smoke_SetPos` → `paso_proyectiles` y `Humo::paso`.

## 3. Nada nuevo roto: verificación sobre 7adf8a5

La corrí con `t7r3\verif.sh`, con `CARGO_TARGET_DIR=target_revision`, `OPENPATTERSON_DISC` y `ORACULO_VECTORES`.

```
HEAD 7adf8a5
fmt 0           cargo fmt --all -- --check
clippy 0        cargo clippy --workspace --all-targets -- -D warnings
wasm 0          cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings
test 0          cargo test --release --workspace: 606 pasan, 0 fallan, 1 ignorada (t7_m06: 29 pruebas)
todas 0         replay todas: 20 grabaciones, 0 distintas
oraculo 0       replay oraculo: 30 grabaciones, las 30 «como estaba»
comprobar 0     comprobar_funciones.py: RESULTADO: OK (también tras poner revisada_por)
```

7adf8a5 es el HEAD, así que la verificación de arriba es también la prueba de que compila solo. Los 7 commits
anteriores compilaban solos (T7R_2, §5).

## Observaciones (no son errores)

- **O1, números de línea viejos en `notas`** (no en `equivalente_port`). `refs_t7.py` no mira las notas:
  - `inl_DistAbs`: «proyectil.rs:1891»; `sacudir_cerca` está en la 2173.
  - `Text_RemoveById`: «pausa.rs:164 (textos)»; `textos` está en la 206.
  - `SmokeSource_Create`: «guion.rs:928 (efecto)»; esa línea es `cantidad,` del `Crea::Recogible`.
  - `Sound_Play`: «lib.rs:954 avanzar», como pista histórica del inventario; `avanzar` está en la 882.

  El texto de esas notas sigue siendo cierto, y la referencia que vale es la de `equivalente_port`. Se pueden corregir
  cuando se toquen esas filas.
- **O2:** siguen las observaciones de T7R_2, que no piden cambios.
  - x03: la llamada a `al_empezar` en `Visor::cargar`.
  - x02: el `<< 16` del sitio de las chispas en `Efectos::paso`.
  - El tope de 5 casquillos, que no sale en los datos.

## Cambios en la revisión

- **`funciones.csv`:** `revisada_por = T7R` en las 96 filas de T7. El `revision_excepcion` de las 65 excepciones sigue
  «aceptada (T7R)»; su texto y su método no han cambiado desde la primera revisión. Copia de antes en
  `oraculo_moh\t7r3\funciones_antes_t7r3.csv`.
- **`informes\T7R_2.md`:** es el informe de la segunda revisión, renombrado.
- Este informe.

## Qué probar jugando (T7 entera)

- **Disparos a las paredes:** las chispas, 8 naranjas que se apagan en 4 pasos, con el giro y el largo del original.
- **Partida a dos jugadores (12_1):** al empezar no hay negro.
- **Un jugador, al empezar y tras morir:**
  - negro 15 pasos al empezar cada vida;
  - al morir, la cámara de la muerte sin negro;
  - la vida nueva llega cuando se acaba el fundido.
- **Golpes casi en diagonal (piloto_9_1):** la flecha del indicador puede encender el lado contrario que antes.
- **7_1 o 9_x con el bazuca:** el humo del cohete sale como antes; la diferencia es de una unidad.
- **Niveles con granadas (4_2, 5_3, 9_2):**
  - la explosión tiembla un paso más tarde;
  - hace daño menos tiempo: ya no hiere a quien entra en el fuego pasados unos 9 pasos;
  - las estelas blancas salen un paso después;
  - la luz empieza naranja suave.
- **Disparos contra las paredes con dos jugadores:** nunca hay más de 5 grupos de esquirlas con humo a la vez.
- **El sonido en cualquier nivel:**
  - los disparos y los pasos lejanos se oyen menos y se apagan a la mitad de distancia;
  - el reparto entre izquierda y derecha cambia más deprisa al girar.
- **Sonidos a un lado con la vista muy inclinada** (o en la cámara de la muerte): en el original suenan algo más
  fuertes y centrados. Es la divergencia del oyente, ya declarada.
- **3_2, al empezar:** el texto del guion se ve un paso más (100).
- **Recoger cosas:** el aviso de lo cogido dura lo del original y se sustituye si se coge otra cosa.

**VEREDICTO: OK**
