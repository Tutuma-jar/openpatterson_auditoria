# F10bR: revisión de la tanda F10b (las pantallas de dos jugadores de la shell)

Commits revisados: `19c3ee7..f7ef47b` (687c35e, 6bb68f0 y f7ef47b), con `informes/F10b.md`. He trabajado en
`worktrees\F10bR` con el target `target_revision_F10bR` (se borran al acabar). No he tocado el checkout de
`openpatterson_rust`.

## Errores (bloquean)

Ninguno.

## 1. Las pantallas contra la C

He leído línea a línea `play_menu.c`, `uniform_menu.c`, `mult_opt_menu.c`, `title_menu.c`, `war_menu.c`,
`mission_menu.c`, `ctrl_menu.c`, `shell_main.c`, `progress.c` y `main_text2.c:677-685` contra el port. Coinciden:

- Quién lee cada mando: el 2 solo acepta en el título desde la opción 2; la partida nueva de la sala de guerra y el
  lanzamiento de misiones son del 1; `m_play` lee los dos juntos; en los personajes cada uno lleva el suyo; en las
  opciones manda el 1 y el triángulo vale desde los dos.
- Bloqueos: el mismo personaje se niega, triángulo suelta la elección y, sin nada que soltar, sale; sin mandos no se
  empieza.
- Lo desbloqueado y los escenarios abiertos, con el primero abierto al entrar.
- Escenario a nivel: 0→`12_4`, 1→`12_2`, 2→`12_3`, 3→`12_6`, 4→`12_5`, 5→`12_1`, 6→`12_7`.
- La partida nueva repone los personajes y el escenario, y conserva el límite y las armas.
- La imagen y el color de la barra de carga.

**Sonidos.** Ninguna prueba los compara, así que los he comparado con el nativo: en los cuatro escenarios, los ~137
sonidos no ambientales salen en el mismo fotograma (con el desfase constante de uno que tiene el volcado) y cada id
corresponde siempre a la misma muestra. No falta ni sobra ninguno, salvo los ambientales aleatorios del título, que ya
diferían antes.

**Imagen.** Los uniformes y el tablón de opciones se ven igual en el nativo y en el port. Es una comparación a ojo, no
píxel a píxel. `m_play` no la he comparado con el nativo en imagen.

## 2, 3 y 4. Jugado desde la shell

Con la aplicación de verdad, la ventana oculta y los mandos y las teclas simulados por un parche mío, que no está en
ningún commit.

| Recorrido | Resultado |
|---|---|
| Teclado y un mando (es del 2); personajes 2 y 3, límite 1, armas 2, escenario 1 | `12_2` a dos con esos valores. **Acaba por tiempo** en el paso 9000. SELECT del mando del 2 → imagen de fin → `m_play` con lo elegido → título → campaña `1_1` con **un** jugador y sin límite |
| Dos mandos; límite 5, armas 1, escenario 2 | `12_3`. **Acaba por bajas** al llegar a 3. SELECT del mando del 1, del mando del 2 y la tecla T: las tres salen, y la partida se relanza cada vez |
| Salir desde la pausa del 2 | `m_play` → título → campaña `1_1` con un jugador; al salir de esta, al título y no a `m_play` |

- **Las bajas no son de disparos**: las sumé llamando a `sumar_bajas` desde el parche. El fin por bajas está
  recorrido; matar tres veces jugando, no.
- Las opciones de mando de los dos llegan a la partida. En lo jugado eran las de fábrica; las de un esquema distinto
  las cubre `la_partida_a_dos_ida_y_vuelta`, que falla si se quitan las del 2.
- Sin mandos no deja empezar; un mando solo, en la segunda ranura, también es del 2; su START abre su pausa.
- **El stick en los menús** es el de la C (`Any(BTN_X, BTN_STICK_X)`). Con el `replay` de `19c3ee7` y el de `f7ef47b`,
  los resultados de todas las grabaciones anteriores son iguales línea a línea.
- No probado: mandos físicos, dos personas ni el navegador.

## 5. `tools/nativo`

Solo vuelca. He compilado `nativo_shell` de `19c3ee7` y de `f7ef47b` y les he dado las mismas entradas: en los 26
escenarios comparables (todos menos `dos_partida` y `vuelta_dos`, que piden las opciones nuevas) el volcado, sin los
campos nuevos, y la presentación (OT y SPU) son iguales byte a byte. Los cuatro `.nativo` y `.gt3` nuevos se
regeneran idénticos a los del repo.

## 6. Pruebas

**Fallaban antes.** Con el port de `19c3ee7` salen las cifras de F10b.md: 636 de 1091 desde el 456, 25 de 439 desde
el 415 y 225 de 729 desde el 505; `vuelta_dos` no se puede.

**`reparto::plazas`**, lo que F10b no vio: `las_plazas_son_las_del_reparto` falla si la función no hace caso del
reparto y también si cruza las plazas.

**Se detecta al quitarlo:** las restricciones del mando 2 en título, sala de guerra y misiones; el stick en izquierda y
derecha; la razón al lanzar y al volver; empezar sin mando; la fila del triángulo; el mismo personaje; el filtro de lo
desbloqueado; la reposición de `paso_shell`; y el límite, las armas, los personajes y los mandos del arranque.

**No lo detecta ninguna prueba** (observación, no bloquea):

- Los ids de los sonidos de personajes y opciones, y el 0x28 del título. De las negativas solo se ve la de `m_play`.
- El parpadeo de los rótulos y `encendido`.
- El stick en misiones y evaluación (`cuatro`), y en informe, secretos, enigma, nombre y galería.
- `dos.lanzada = false` en `lanzar` y `de_campana = false` en `lanzar_dos`.
- La reposición de lo de dos jugadores en la partida nueva, y el paso al primer escenario abierto en `abiertas`.
- La rama de `m_ctrl`, `m_config` y `m_calib` de `mando_solo_del_segundo`.
- En `app`: **que `arranque_de_shell` parta de `base` y no del arranque anterior**, la imagen, el color y la vibración
  de `Visor::lanzar`, y que `tick` use el reparto en la shell.

No he encontrado un fallo detrás de ninguno: están leídos contra la C, y los sonidos, `base` y `lanzada` además
medidos o jugados. El de `base` es el que más conviene cubrir: es uno de los dos defectos que la tanda dice arreglar, y
hoy solo lo sostiene lo jugado.

## 7. Comprobaciones en `f7ef47b`

| Comprobación | Resultado |
|---|---|
| `cargo fmt --all --check` | 0 |
| clippy de escritorio (all-targets) y de wasm32 | 0 y 0 |
| `cargo test --workspace` | 0: 898 pasan, 1 ignorada (`lockstep` incluido) |
| Con el disco, `--release` | 0: 898 pasan, 1 ignorada |
| `replay todas` | 0 |
| `replay oraculo` | 1, solo por `nivel_4_2` y `nivel_5_1`, como en `19c3ee7` |
| `tools/nativo`: fmt, clippy y pruebas | 0 |
| `6bb68f0` solo: fmt, los dos clippy y las pruebas con disco | 0: 893 pasan, 1 ignorada |

- `687c35e` no lo he compilado aparte: solo toca `tools/nativo`, que es igual en `f7ef47b`.
- `cargo test -p app --lib` se colgó en 2 o 3 de unos 33 lanzamientos, como avisaba la orquestadora. Paré solo mis
  procesos y repetí.

## Observaciones menores

- `grabaciones/oraculo/README.md:151-152`: a la frase «recorren el cursor del título entran y salen de opciones» le
  falta una coma.
- Lo que dicen F10b.md, el README y `docs/divergencias.md` de esta tanda es cierto.

VEREDICTO: OK
