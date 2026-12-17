VEREDICTO: OK

# T3R (tercera revisión): la tanda T3 rehecha por segunda vez (M01: jugador, armas y mando)

Soy una revisora nueva y de solo lectura (T3R3). He revisado la tercera entrega de T3: los commits `e840c64` a `336bf24`, sobre `a04331d`. Las revisiones anteriores están en `T3R_1.md` y `T3R_2.md` (esta última se llamaba `T3R.md`; la he renombrado).

**Los dos errores de T3R_2 están resueltos:**
- **E5 está corregido y es fiel al C.** Lo he repetido yo con el nativo.
- **E6 no existía.** T3 tiene razón: el muerto ya quedaba fuera de `montar`. Además, el nativo confirma el orden del paso del golpe.

Cada prueba nueva falla sin su arreglo, la verificación completa pasa, y no he encontrado ningún error de los que obligan a rehacer la tanda. Dejo dos notas: una para T6 (el arma fija) y un comentario con un índice mal puesto.

## E5: el stick de andar mueve la mira sin triángulo (e840c64)

### Frente al C

- **`PlayerAxisWith`** (`player.c:2285-2293`): con el digital del cabeceo y el stick del cabeceo a 0, lee `CtlAxisValueWith(pad, 0, 2, 1)`.
  - Es el stick de andar (eje 3) leído con la configuración del cabeceo.
  - En el esquema 1, esa configuración no lleva botón: `CtlAxisSetup(pad, AXIS_PITCH, 1, 0, 0, 0x3C0000, invert)` (`control.c:415`).
  - `CtlAxisRead` solo mira el botón con `cfg->button != 0` (:249).
- **`PlayerAxisWithFlag`** (:2296-2305): lo mismo, pero solo con `PL_AIMING`.
  - Se llama en el modo de apuntar 1 (`CtlGetAimMode`, :2523-2531), en todos los modos salvo la mira móvil.
  - Sin `PL_AIMING` no hay respaldo.
- **La condición del port** (`jugador.rs:846-852`) es `p == 0 && (m < APUNTAR_PRECISION || armas.apuntando) && andar` del stick (no ±127). Es exactamente lo del C:
  - `Player_GetCtlMode` (:1015-1055) da los modos 0 y 1 solo con `PL_AIMING`, y el port los da solo con `apuntando`.
  - Con `PL_AIMING` y un arma fuera de la tabla, el C devuelve `CMODE_SINGLE` y aun así usa el respaldo. El port también: `modo` da `TIRO` y la condición mira `apuntando`.
  - `PL_AIMING` es `armas.apuntando`: los dos se ponen con R2 en el suelo (`player.c:515-526`).
- **El tope.** Con la calibración de serie (centro 0x5B), el stick al tope da el índice 127 de la curva por los dos lados:
  - abajo: `(0x5B·360)>>8 = 127`;
  - arriba: `(0xA4·199)>>8 = 127`.

  La curva vale 255 ahí, así que el valor es `255·(scale>>8)`. La escala del cabeceo (0x3C0000) y la de andar (0x230000) son múltiplos de 256, y por eso `EjeDigital::stick` da exacto `max·255/256`. Ninguna función cambia la escala del cabeceo (`CtlAxisSetScale`/`CtlDigitalSetValue` solo tocan andar y de lado, `player.c:59-62, 108-111`).
- **La inversión** (`invert`) es 0 de serie (`shell_main.c:344`), y el port no tiene esa opción: nada que comparar.
- **La entrada real.** `con_mando` (`app/src/lib.rs:2309`) pasa por `mando::comando`, así que un mando real al tope da ±126 (stick), y el teclado (W/S) da ±127 (cruceta). Es lo que pide el C.

### Los datos del nativo, repetidos por mí

- **Regeneré con el nativo las dos grabaciones nuevas** desde sus `.opgrab` (`oraculo entrada`, `oraculo nativo`, `oraculo filtrar`). `apuntar_stick_1_1.nativo` y `lanzar_stick_1_1.nativo` salen **idénticos** a los del repo; la única diferencia son los CRLF del checkout.
- **La entrada en el tramo del stick es la que dice T3**:
  - `apuntar_stick_1_1`, pasos 630-689: `0002 80 80 80 01` y luego `… FF`;
  - `lanzar_stick_1_1`, pasos 150-229: lo mismo.

  Es R2 (0x0002), sin triángulo (0x0010), con el eje 3 al tope.
- **Las dos de LEVEL2P migradas a ±126.**
  - Su entrada al nativo (jugadores 0 y 1) es igual a la de antes de migrar (`t3\e5\entrada_antes`).
  - Además, regeneradas con el nativo, `level2p_12_1.nativo` y `apuntar_level2p_12_1.nativo` salen **idénticos** a los del repo.
  - Como la migración no cambia el nativo, los `.estado` nuevos solo reflejan el port.

### Las pruebas fallan sin el arreglo (repetido por mí)

- Worktree `oraculo_moh\worktrees\T3R3_antes`, en `336bf24`, con las pruebas y los `.estado` de HEAD.
- Cada variante quita una cosa, con el script `oraculo_moh\t3r3\antes.sh` (`variante.py`).
- Logs y diffs en `oraculo_moh\t3r3\antes\`; target `target_revision_antes`.

| Variante | Qué quito | `t3_m01` | `disco` (arma fija) | `replay oraculo` | Qué falla |
|---|---|---|---|---|---|
| `ninguna` | nada | pasa (9) | pasa | 0 | — |
| `triangulo` | vuelve la regla de 9d29eda (mira móvil, con triángulo, lineal a 127) | **falla** | pasa | **1** | `mira_stick`: `apuntar_stick_1_1`, `pitch` desde el 631 (nativo 3683520, port 2949120) y `crossY` desde el 656; `mira_level2p`: paso 660 |
| `sinrama` | la rama entera del respaldo (mía) | **falla** | pasa | **1** | `mira_stick` (631/656) y `mira_level2p` (`crossY` desde el 656: 59 frente a 56) |
| `flag` | `\|\| armas.apuntando` (solo `PlayerAxisWithFlag`) | **falla** | pasa | **1** | `mira_stick`: `lanzar_stick_1_1`, `pitch` desde el 151 (nativo 1958400, port 0) |
| `tope` | el stick lineal hasta 127 | **falla** | pasa | **1** | `mira_stick`: `pitch` en el 631 (3683520 frente a 3680595); `mira_level2p`: paso 660 |
| `cruceta` | la exclusión de ±127 (mía: la cruceta también movería la mira) | **falla** | pasa | **1** | `mira_level2p`: paso 1525, `crossY` 71 frente a 69 (andar con la cruceta apuntando) |
| `muerto` | el filtro de muertos de `Mundo::objetivos` (mía, ver E6) | pasa | **falla** | **1** | `el_muerto_no_toca_la_ametralladora_fija`: «muerto, la toca en el paso 0», causa 6002 frente a 49 |

Lo que da T3 coincide con lo mío en los mismos pasos y valores. Las variantes `sinrama`, `cruceta` y `muerto` son mías:
- `cruceta` demuestra que hace falta separar el stick de la cruceta;
- `muerto` demuestra que la prueba de guarda caza al muerto que toca el arma.

### La comparación de `apuntar_stick_1_1`

- El jugador de esa grabación difiere desde el paso 400: un golpe de un soldado ya distinto, y la posición desde el 401. Es lo mismo que en `apuntar_1_1`.
- El tramo del stick (630-690) llega después. Aun así, la comparación vale: lo que mira `mira_stick` (`crossX/Y`, `pitch` y `yaw`) no depende de la posición, salvo por `PL_ON_ENEMY`, y es igual en los 1798 pasos.
- `lanzar_stick_1_1` tiene todo el jugador igual en los 398 pasos.

## E6: el muerto y la ametralladora fija

**T3 tiene razón; el E6 de T3R_2 no se daba.**
- `Mundo::objetivos` (`proyectil.rs:855`) salta a los jugadores con `muerte > 0`. Está así desde 44cabe0.
- `montar` ya usaba esa lista en `a04331d` (`arma_fija.rs:203`), y no llama a `toca_arma_fija` sin objetivo.
- La variante `muerto` lo confirma: sin ese filtro, la prueba de guarda falla.

**El paso del golpe.** T3 lo dejaba como riesgo sin datos. He mirado el C y el nativo:
- El C procesa cada paso así:
  1. `Obj_UpdateAll`: `Player_Update`, que llama a `Player_Die` si hay `ST_DIED` (`player.c:505-506`); los proyectiles; los soldados.
  2. `Obj_CollideAll` (`main_loop.c:168-169`).
- El arma fija entra por `Player_OnDamage` con `TYPE_FIXED_GUN` (`player.c:1292-1310, 1381-1383`), que pone `lastHitBy = 0x1772` en cada toque.
- **En `arma_fija_9_4.nativo`**, con el jugador tocando el arma desde el paso 172:
  - en los pasos 216, 220, 225, 232 y 237, el golpe de bala deja `lastHitBy = 5108` (0x13F4) al final del paso;
  - en el paso siguiente vuelve a 6002.

  Es decir, en el nativo el toque del arma va **antes** que el golpe de bala del mismo paso.
- **El port hace lo mismo**: `montar` va antes que `disparos` y `paso_proyectiles` (`mundo.rs:346-349`). En el paso 216, `lastHitBy` es igual en los dos: el `.estado` lo da distinto solo desde el 220, por un golpe que el port no recibe.
- **Por tanto, con balas**, el paso de la muerte no cambia nada: el C tampoco pasaría la causa al arma después del golpe. Solo un golpe que llegue dentro de `Obj_CollideAll` (cuerpo a cuerpo) podría ir después del toque, según el orden de la lista. Lo dejo como riesgo pequeño, sin datos, igual que T3.

## Los errores de T3R_2, uno a uno

| Error | Estado | Cómo lo comprobé |
|---|---|---|
| **E5**: el stick sin triángulo, `PlayerAxisWithFlag`, la excepción de `CtlAxisValueWith` y los textos | **Corregido** | Arriba: el C, la regeneración con el nativo y las variantes |
| **E6**: el muerto toca el arma | **No existía** | El filtro de `objetivos`, la variante `muerto` y los datos del nativo del paso del golpe |
| Nota: el texto del toque de `montar` | **Corregido** | La excepción de `Player_UpdateMounted` dice ahora que lo compara la traza |
| Nota: «23 grabaciones» en `Player_CountHit` | **Corregido** | Ahora dice 28: 22 + `apuntar_1_1` + `arma_fija_9_4` + 2 del stick + 2 de LEVEL2P |
| Nota: las notas de `PlayerAxisWith` y `CtlAxisValueWith` | **Corregido** | — |

Los textos que T3R_2 pidió corregir (el comentario de `controlar`, `T3.md`, el README del oráculo, «Qué probar jugando») ya no dicen que el cabeceo pide triángulo.

## Lo demás que cambió en esta entrega

- **`mando.rs`**: `STICK_MAX = 126`.
  - `stick` recorta a ±126, y `byte_de_stick` lleva ±126 al byte del tope (1 o 255).
  - `pad` ya no puede dar «andar 127 con triángulo» (la cruceta mira) y lo marca como `combinacion`.
  - Las pruebas de ida y vuelta (`mando.rs`) cubren esos casos.
- **`EjeDigital::leer`/`stick`**: la marcha con el stick también usa `max·255/(126·256)`. Al tope es el C; en medio, la divergencia declarada.
- **`docs/divergencias.md`**, «Ejes analógicos lineales», puesto al día. Es correcto.
- **72debe7**: las trazas de regresión de las grabaciones al azar cambian por la escala nueva. `replay todas` da 0 distintas con ellas.
- **Las filas nuevas por traza**:
  - `Player_NextSlot` y `Player_HolsterWeapon` (`player.c:386-402, 2642-2665`) frente a `Armas::siguiente`/`guardar` (`armas.rs:613-631`). Recorren las ranuras igual y salen sin arma siguiente.
  - `lanzar_stick_1_1` las llama en el paso 61, y `slot` pasa a 1 en el 79 en los dos.
  - El sonido de guardar y `PL_HOLSTERING` no se vuelcan: el sonido es de la fase P.
  - Bien dadas por iguales.

## Muestra del 10 % de las «igual» (32; semilla 202612133; 4 funciones)

| Función | Resultado | Por qué |
|---|---|---|
| `Player_UseWeapon` | bien | `player.c:800-817` frente a `Armas::usar` (`armas.rs:846-865`). La granada (3 y 10, `es_granada`), el saludo (`autoFire`/`fireWait`), el resto con cargador y `PVAR_FIRE` a 0 al final; la llamada solo con el jugador vivo. Traza: `zoom`, `ammo` y `clip` en las 28 |
| `inl_DistXZ` | bien | `player.c:1897-1911` (\|dx\|+\|dz\|−mín/2) frente a `proyectil::distancia_xz`. `inl_dist_xz` compara 1051 llamadas del nativo con dx y dz negativos y positivos, de `Player_UpdateAim` |
| `PlayerScaleAim` | bien | `player.c:2308-2321`: `PL_SLOW_AIM` (de serie) `(v>>1)-(v>>3)`, y el freno con `PL_ON_ENEMY` (`flags < 0` es `PL_ENEMY_FAR`). `escala_movil` y `frenar` hacen lo mismo. Traza de `apuntar_1_1` y ahora `apuntar_stick_1_1` |
| `Player_Fire` | bien | `player.c:1658-1810` frente a `Armas::disparar`: retroceso de subfusiles y BAR (tope 0x10000), fogonazo salvo mira o zum suave, una bala menos y `PVAR_EMPTY`, y la espera. El daño fijo 0x28000 del Garand (:1708) es el de la tabla del disco (`assets/tests/disco.rs:310`: el arma 12 da 0x28000), y el port usa la tabla. Traza: `ammo` y `clip` |

## Excepciones (las 5 de las 11 filas que T3 dejó sin revisar)

Las cinco quedan **aceptadas** en `revision_excepcion`:
- `CtlAxisRead`: la curva y la calibración. Al tope coincide con el C (índice 127, valor 255).
- `CtlAxisValueWith`: la curva y la calibración; el respaldo sin botón se compara en `mira_stick`. **Con una nota para T6**, abajo.
- `Player_UpdateMounted`: solo tras la primera diferencia; el texto del toque está corregido.
- `Player_ThrowGrenade`: con `released` 0 y `throwTimer` 0 no hace nada (`player.c:1511-1513`).
- `Player_CountHit`: sin llamadas en las 28 grabaciones.

Las otras 6 filas nuevas (`Player_NextSlot`, `Player_OnDamage`, `PlayerAxisWith`, `PlayerAxisWithFlag`, `Player_Control` y `Player_HolsterWeapon`) son «igual» o «arreglado», y las he comprobado arriba.

## Notas (no obligan a rehacer)

1. **Para T6: el arma fija no cabecea con el stick de andar ni con la cruceta sin triángulo.**
   - `FixedGun_Update` (`prop.c:327-333`) lee el cabeceo con `CtlDigitalUpdate(pad, AXIS_PITCH, 0)`. Con `useButton` 0, la cruceta arriba y abajo cabecea **sin** triángulo.
   - Si da 0, lee el stick del cabeceo y luego `CtlAxisValueWith(pad, 0, 2, 0)`, el stick de andar.
   - `paso_arma_fija` (`arma_fija.rs:361`) solo lee `c.mirar`. Con el comando del port, la cruceta sin triángulo y el stick izquierdo son `andar`, que el arma fija no mira.
   - Es de `FixedGun_Update` (tanda T6), no de una fila de T3: lo apunto en la excepción de `CtlAxisValueWith` y aquí para que T6 lo vea. Con el arreglo de E5 el comando ya distingue el stick (±126) de la cruceta (±127), así que T6 lo tiene fácil.
2. **El comentario de `EjeDigital::stick`** (`jugador.rs:186-190`) y `T3.md` dicen `curva[126]`. El índice que da el stick al tope es 127 (cuentas arriba).
   - El valor, 255, es el bueno: lo confirma el nativo, porque con 254 el `pitch` de `lanzar_stick_1_1` sería 1950720 y no 1958400.
   - Es solo el texto, sin efecto. Se puede corregir de paso.

## Verificación (worktree `oraculo_moh\worktrees\T3R3`, `336bf24` limpio)

Se usaron:
- target `oraculo_moh\target_revision` (el nativo en `target_revision_nativo`), con `CARGO_BUILD_JOBS=2`;
- el script `oraculo_moh\t3r3\verif.sh`, con logs en `oraculo_moh\t3r3\verif\`.

```
cargo fmt --all -- --check                                               OK
cargo clippy --workspace --all-targets -- -D warnings                    OK
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings  OK
cargo test --release --workspace --no-fail-fast                          OK: 37 binarias, 442 pruebas, 0 fallos
pruebas T3 (vectores_t3)                                                 OK: 9 passed (mira 2P 1798 pasos; mira_stick 1798 + 398 pasos, 49 y 62 cabeceando)
pruebas T2 (vectores_t2)                                                 OK: 74 passed
pruebas T1 (vectores_t1)                                                 OK: 23 passed
replay todas                                                             20 grabaciones, 0 distintas
replay oraculo                                                           29 frente al nativo: 0 cambian respecto a su .estado
tools/nativo: fmt, clippy -D warnings, cargo test --release              OK (7+7+7+15+2+1+1+4)
```

- La regeneración con el nativo (`oraculo_moh\t3r3\nat\` y `migra\`) da idénticas las 4 grabaciones: `apuntar_stick_1_1`, `lanzar_stick_1_1`, `level2p_12_1` y `apuntar_level2p_12_1`.
- `herramientas/comprobar_funciones.py`: `RESULTADO: OK`.

## Lo que he escrito y lo que no

- **El checkout del repo, sin tocar.** Sigue en `336bf24` y limpio, y no he hecho commits.
- **En `revision\`:**
  - `informes/T3R_2.md` (la revisión anterior, renombrada) y este informe;
  - en `funciones.csv`, `revisada_por = T3R` en las 11 filas T3 que lo tenían vacío (las 95 quedan con T3R), y `revision_excepcion` en las 5 excepciones de esas filas.
  - La copia de antes está en `oraculo_moh\t3r3\funciones.antes_t3r3.csv`, y el script en `oraculo_moh\t3r3\csv_t3r3.py`.
- **Fuera del repo:** `oraculo_moh\t3r3\`, con `nat\`, `migra\`, `antes\` y `verif\`, y los scripts.
- **Los worktrees `T3R3` y `T3R3_antes`**, borrados con `git worktree remove`.

## Decisiones tomadas sin preguntar

- **VEREDICTO: OK.** E5 está corregido con datos del nativo que he regenerado y con pruebas que fallan sin el arreglo. E6 no existía.
- **El arma fija (nota 1) no cuenta como error de T3.** Falta en `FixedGun_Update`, que es de T6. La regla que se aplicó a E5 (el error es de la tanda de la función que llama) lleva a lo mismo. La excepción de `CtlAxisValueWith` se sostiene para su llamadora de T3, y la nota queda en su fila.
- **`curva[126]` es solo un texto equivocado**: el valor es el bueno.

## Riesgos y dudas abiertas

- **El nativo se cae al morir subido al arma fija** (paso 290 de `fija_9_4`). Sigue sin saberse si es del arnés o del decomp. Es para quien lleve el arnés.
- **Un golpe cuerpo a cuerpo en el mismo paso que el toque del arma** podría dejar en el C la causa en el arma, según el orden de `Obj_CollideAll`. No hay datos. Con balas, el nativo confirma el orden del port.
- **La rama del proyectil propio de `Player_OnDamage`** (`player.c:1311-1316`) sigue sin portar. T3 dice que en el port no puede darse; no lo he comprobado a fondo.

## Qué necesita la fase siguiente

1. **T6:**
   - la nota 1: el cabeceo del arma fija con la cruceta sin triángulo y con el stick de andar (`prop.c:327-333`);
   - las grabaciones del oráculo que la ejerciten: `oraculo_moh\t3\fija` sabe llevar al jugador hasta el arma.
2. **T5:** las 59 llamadas de `Weapon_GetBarrelPoints` desde `Projectile_Aim` (`vectores_t3`).
3. **T9:** las estadísticas y la mira de LEVEL2P (d6ca1d5, 9d29eda), con `estadisticas_level2p` y `mira_level2p`.

## Qué probar jugando

Lo que lista `T3.md` en «Qué probar jugando», sobre todo los puntos 3 a 6:
- **Con mando, apuntando con R2 en 1_1:** el stick izquierdo sin triángulo sube y baja la mira, y en el borde cabecea la vista.
- **Lo mismo con la granada, el fusil de precisión y el lanzacohetes:** el stick izquierdo cabecea la vista solo apuntando.
- **Con la cruceta sin triángulo, apuntando:** la mira no se mueve.
- **Con teclado, Espacio y W apuntando:** la mira no se mueve.
- **Con el stick al tope, sin apuntar:** anda a su velocidad sin rampa.

Además, para T6: **subido a la ametralladora fija (2_3, 9_4), la cruceta sin triángulo y el stick izquierdo.** En el original suben y bajan la mira del arma; en el port, de momento, no (nota 1).
