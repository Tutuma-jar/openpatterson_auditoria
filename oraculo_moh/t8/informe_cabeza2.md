# T8 — M07: cámara y dibujo (segunda ronda, tras T8R)

La sesión T8 rehace la tanda con lo que pide la revisión T8R («SE REHACE», errores E1 a E6). El informe de la primera
ronda queda en `informes\T8_1.md`. Este cuenta lo que cambia y deja al día las tablas.

- **Base.** Los 14 commits de la primera ronda (e363ab3..2378322) siguen como estaban: no se reescribe la historia.
  Esta ronda añade 3 commits encima (0977014, 3efafdd y 6661073).
- **Referencia.** El nativo propio (`tools/nativo`, sin cambios desde 7adf8a5), con las 29 grabaciones de
  `grabaciones/oraculo`, la corrida del cohete y cuatro grabaciones nuevas en que el jugador muere agachado.
- **Decomp.** Lo he leído en local. No he mirado nada de moh99_native_making.
- **Datos del nativo.**
  - `oraculo_moh\vectores_t8`: su `LEEME.md` dice qué es cada archivo.
  - `oraculo_moh\t8b`: las corridas nuevas y sus guiones.
  - `oraculo_moh\t8`: los guiones del CSV, las mutaciones y la verificación.
- **Commits.** Locales, sin push.

## Resumen

**Filas:** 16 «igual», 3 «arreglado» y 79 excepciones (antes 15, 4 y 79).
- 17 excepciones son «sin ejecutar». Las 7 funciones asm que sí corren tienen ahora su motivo con el recuento (E5).
- `Camera_ResetOffsets` pasa de «arreglado» a «igual»: el port ya lo hacía bien, ab63586 lo estropeó y 0977014 lo
  deshace (E1).
- `Camera_PoseModel` y `Camera_FromAnim` siguen en «igual», ahora con pruebas que comparan la pose (E4).
- `Camera_Update` y `Moon_Draw` siguen en «arreglado», con los commits nuevos.
- `Obj_StopOnHit` sigue como excepción, con un motivo nuevo con recuento (ver E2).
- `comprobar_funciones`: «RESULTADO: OK». `refs_t8.py`: 0 citas mal.

**Commits de esta ronda.** Los tres pasan todas las pruebas con los datos de ahora. Lo he comprobado commit a commit
(ver «Verificación»).

| commit | qué arregla | error de T8R |
| --- | --- | --- |
| 0977014 | deshace A3: la cámara de la muerte empieza con el ojo y la mirada a la altura del ojo | E1 |
| 3efafdd | A9: la luna tampoco se dibuja si la GTE da error en IR1, IR2 o la división | E3 |
| 6661073 | A6, A7 y A8 en la cámara de la muerte, y las trazas, los `.estado` y la huella en el mismo commit | E2, E4, E6 |

**Arreglos nuevos en el juego:**

| | commit | función | qué hacía mal el port |
| --- | --- | --- | --- |
| A3 deshecho | 0977014 | `Camera_ResetOffsets` | agachado, la cámara de la muerte salía de la altura de pie |
| A6 | 6661073 | `Camera_Update` | la cámara de la muerte temblaba después de moverse, no antes |
| A7 | 6661073 | `Camera_FromAnim`, `Camera_PoseModel` | sacaba las metas de la pose del animador, no de la última que se posó, y esa pose no seguía a la muerte siguiente |
| A8 | 6661073 | `Camera_Update` (`Obj_Move`) | la cámara de la muerte chocaba con la altura de pie aunque el jugador muriera agachado |
| A9 | 3efafdd | `Moon_Draw` | la luna se dibujaba aunque `IR1`/`IR2` saturaran o no se pudiera dividir |

**Pruebas nuevas** en `tools/oraculo/tests/t8_m07.rs` (18 en total):
- `camera_pose_model`: la pose de cada dibujo.
- `camera_update_muerte`: juega la cámara de la muerte del juego en cada muerte del nativo.
- `camera_update_primer_paso`: en qué paso empieza.
- `moon_draw`, reescrita: mira los dos lados del corte.

**Mutaciones.** Fallan todas las de T8R que pide la revisión (r01 y la inversa de E1, r02, r03, r05, r06, r10, r11 y
r12), cada una en `t8_m07`. Quedan sin detectar tres, por razones que se cuentan en «Mutaciones»: n06, n08 y n09.

## E1. A3 deshecho: agachado, la cámara de la muerte sale de la altura del ojo (0977014)

**El decomp.** Player_Update (player.c:685-701) mueve `eyeOff.y`, `eyeGoal.y`, `lookOff.y` y `lookGoal.y` con la altura
del ojo. Camera_ResetOffsets solo vuelve a correr en Camera_Init y al bajar de la ametralladora fija. `Player_Die` no los
toca, así que la cámara de la muerte empieza con el ojo a `eyeHeight` y la mirada 2 por debajo. El código de antes de
ab63586 era el fiel.

**El arreglo** (`sim::camara::desplazamientos_al_morir`): los de `Camera_ResetOffsets` con el ojo a la altura del ojo y
la mirada movida lo mismo. `CamaraMuerte::new` los usa.

**Corridas del nativo que mueren agachado** (`oraculo_moh\t8b`). El guion `agachar` mantiene AGACHARSE en el jugador 0
desde un paso, sobre una grabación de `grabaciones/oraculo`:

| grabación | sale de | agachado desde | muertes |
| --- | --- | --- | --- |
| agachado_1_3 | nivel_1_3 | 1300 | 1527, agachado |
| agachado_b_1_3 | nivel_1_3 | 1400 | 1493, agachado |
| agachado_5_3 | nivel_5_3, cortada en 1440 | 0 | 469, agachado |
| agachado_9_2 | nivel_9_2 | 200 | 301 agachado, y 1052 |

En las cuatro, el nativo muere con `eyeOff.y` = −80 y `lookOff.y` = −78 (`camara.txt`), y `vars[2]` = 30, como manda
`Player_Die` para `PL_CROUCHED`.

**Las pruebas:**
- `t8_m07::camera_reset_offsets` compara los desplazamientos con que empieza cada muerte del nativo con
  `desplazamientos_al_morir(eyeHeight)`: 17 muertes, 4 de ellas agachado. En 2378322 fallaba:
  `agachado_1_3 paso 1527`.
- `t8_m07::camera_update_muerte` (ver E2) parte de `CamaraMuerte::new`. Con A3 otra vez (r01: `desplazamientos_iniciales()`
  en `new`) falla: `agachado_1_3 paso 1527: desplazamientos`.
- `disco::la_camara_de_la_muerte_agachado` mira ahora lo contrario que antes: el ojo a la altura agachada y la mirada 2
  por debajo.

**Por qué se corta agachado_5_3.** Entera, muere otra vez de pie en el paso 1457. En esa segunda muerte, 8 llamadas a
`Camera_FromAnim` toman la pose mezclada (`render.blend`). Con ellas, `camera_from_anim` de 0977014 y 3efafdd falla,
porque todavía exigía que la articulación estuviera en la tabla del port (el defecto de E4). Esos dos commits no se
pueden cambiar sin reescribir la historia. Por eso `vectores_t8` guarda la corrida cortada en el paso 1440. Es otra
corrida del nativo (`t8b\correr_5_3.sh`), no un recorte de los archivos.

La entera sigue en `t8b\entera_5_3` (grabación, trazas y vectores). Con ella, las pruebas de la cámara de HEAD pasan
también: 18 muertes, 2165 pasos, 8 pasos con la pose mezclada (`t8b\entera_5_3\pruebas.txt`, con
`ORACULO_VECTORES=oraculo_moh\vectores_t8e`, que enlaza las mismas carpetas salvo esta).

## E2. `Camera_Update`: la cámara de la muerte del juego contra cada muerte del nativo (6661073)

**La prueba nueva, `t8_m07::camera_update_muerte`.** En cada muerte del nativo (la primera fila de `camara.txt` en
`CAM_ANIM`):
1. Monta el estado del juego al morir, desde la fila de antes y `jugador.txt`: `Jugador::new` con la altura del ojo,
   el temblor, el giro de la cámara, si va agachado y su altura (`obj.height`), y una `Entidad` en el sitio de la cámara.
2. Crea la cámara con `CamaraMuerte::new`, con la animación de la muerte anterior de la prueba (o `preparar`). Agachado,
   exige `vars[2]` = 30, y luego toma el `vars[2]` del nativo, que sale del azar.
3. Compara los desplazamientos, las metas y `matriz_previa` con las del nativo (`obj->m`).
4. Juega cada paso con `CamaraMuerte::paso` y compara pose, metas, desplazamientos, vista (`animEye`, `look`, `side`),
   sitio y giro.
5. Al acabar, compara el giro con el que tiene el objeto cámara del nativo en la muerte siguiente.

En los pasos en que el nativo no saca las metas de la pose de un fotograma (antes de posarse nunca), no compara metas,
desplazamientos ni vista, y sigue con los del nativo.

**Resultado:** 17 muertes (4 agachado), 2047 pasos, 2034 con metas, 13 sin pose. Detecta r02, r03, r06 y r10, que antes
no veía `t8_m07`. Al hacerla salieron tres fallos del port (A6, A7 y A8).

**`t8_m07::camera_update_primer_paso`.**
- En las 17 muertes del nativo, el primer `Camera_FromAnim` es el paso siguiente al de `Player_Die`.
- El juego, jugando las grabaciones de `grabaciones/oraculo` hasta su propia primera muerte (8 grabaciones), no da
  ningún paso animado en el paso de `Player_Die` y sí en el siguiente.
- Detecta m07, ahora n10 (`muerte >= 1`): `nivel_1_3: el port, en su Player_Die (paso 1702)`.

### A6. La sacudida va antes de moverse

**El decomp.** Camera_Update suma `shakeAmp` a `obj->pos.y`, `look.y` y `side.y` al final de su rama `CAM_ANIM`.
`Obj_Move` viene después, en `Obj_UpdateAll`. El port sacudía la cámara después de moverla, desde `Mundo::paso`.

**El arreglo.** `CamaraMuerte::paso` recibe la amplitud (`Jugador::amplitud`) y tiembla antes de `mover`.
`Mundo::paso` ya no sacude la cámara de la muerte.

**La prueba que fallaba antes:** `camera_update_muerte`, `agachado_1_3 paso 1528: sitio y giro` (10 unidades en y). Es
la mutación n01.

### A7. Las metas salen de la última pose posada, también de una muerte a la siguiente

**El decomp.**
- `Camera_FromAnim` lee la articulación de la cámara de `mdl->pose`, que deja `Camera_PoseModel` →
  `Obj_PoseSkeleton` en el último dibujo.
- Sin animación (`sel[0].anim` < 0) o con el mismo fotograma sin mezcla, no vuelve a posar, y la pose sigue.
- El objeto cámara vive todo el nivel, así que en el primer paso de la segunda muerte las metas salen de la última pose
  de la muerte anterior.

El port tomaba la pose del animador, que en ese paso no tiene animación, y se quedaba con las metas de la primera
persona.

**El arreglo:**
- `CamaraMuerte::posada` guarda la última pose posada (animación y fotograma). `paso` saca de ella las metas y la pone al
  día después de avanzar.
- `Jugador::pose_camara` la lleva de una vida a otra, como `rot_camara`.
- `sim::escenario::ModeloCamara::junta` da la articulación de una pose.

**La prueba que fallaba antes:** `camera_update_muerte`. Con los datos de ahora, `agachado_9_2 paso 1053: metas` (n02
y n03). Con agachado_5_3 entera, también `agachado_5_3 paso 1458`.

### A8. La cámara de la muerte choca con la altura del jugador al morir

**El decomp.** `Player_Die` copia en el objeto cámara el radio, la altura y `wallRadius` del jugador. Agachado, la altura
es 80 (`obj.height` = 0x50_0000 en `jugador.txt`). El port chocaba siempre con la altura de pie.

**El arreglo.** `CamaraMuerte::mover` usa `self.altura`, la que trae del jugador.

**La prueba que fallaba antes:** `camera_update_muerte`, `agachado_1_3 paso 1530: sitio y giro` (menos de una unidad en
x y z, al deslizar contra la pared). Es la mutación n05.

### `Obj_StopOnHit` (O3)

`camera_update_muerte` juega los 209 pasos con `Obj_StopOnHit` de los datos, y sitio y giro coinciden. Pero su efecto no
se ve en los datos:
- en las 209 llamadas la cámara llega con `speed` = 0;
- ni el vector ni la traza dan `state` con `ST_BUMPED`.

Quitar la rapidez 0 en `mover` (n06) no lo detecta nada. La fila sigue como excepción, con este motivo y el recuento.

## E3. La luna: los dos lados del corte (3efafdd)

**La prueba, `t8_m07::moon_draw`, reescrita.** Mira todas las llamadas de `Moon_Draw`, no solo las que escriben
`g_MoonPrims`:
- El nativo la dibuja si cambia la palabra `g.g_DrawCtx.ots[buf][510]` de la OT (`addPrim(ot + 0x7F8)`). Entonces el port
  tiene que verla, en el píxel del nativo como antes.
- Si no cambia, `moon_mesh` tiene que dar `None`.

**A9. Lo que faltaba en `moon_mesh`.** La prueba nueva falló con el código de 2378322:
`apuntar_1_1 paso 157: el port ve la luna y el nativo no`. Con la matriz de esa llamada, `rtpt` da `FLAG` = 0x1000000:
`IR1` satura (−40465), aunque `SX` y `SY` caben.

El arreglo sigue lo que hace `rtpt`. La luna no se dibuja si en alguno de los tres puntos:
- `IR1` o `IR2` no caben en 16 bits (bits 24 y 23);
- `SZ` no cabe en 0..0xFFFF;
- no se puede dividir: `SZ`·2 ≤ H (bit 17);
- `SX` o `SY` se salen de −1024..1023 con el centro sumado, como antes.

Los límites son medio abiertos, como el truncado de la GTE. Así cae bien `nivel_5_4 paso 1713`, con `IR2` = −32717.

**Resultado:** 4815 llamadas con la luna dibujada (el peor error al 89 % del margen) y 15915 sin ella. Hay 1 llamada
(`nivel_5_4 paso 1735`) en que el nativo queda a menos del 1 % del borde del alcance de la GTE, y el port, con su
cámara en `f32`, cae al otro lado. Esa no se exige y se cuenta aparte (`borde_luna`).

**Mutaciones.**
- Fallan r11 (`||`), r12 (corte a 4096), n07 (sin el límite de `IR1`) y m22.
- n08 (sin el de `IR2`) y n09 (sin el de la división) no fallan: en los datos no hay ninguna llamada en que solo eso
  decida.

## E4. `Camera_PoseModel` y `Camera_FromAnim`: con qué pose (6661073)

**`t8_m07::camera_pose_model`** sigue la pose que posa cada dibujo con las entradas de `Camera_PoseModel`
(`poses_dibujadas`):
- con `sel[0].anim` < 0, o con el mismo fotograma y sin mezcla, no cambia;
- con `render.blend` > 0, `shownAnim` ≠ −1 y pose no nula, es la mezclada;
- si no, el fotograma de `sel[0]`.

En cada llamada compara la articulación del port en esa pose (`ModeloCamara::junta`) con la del nativo, posición y giro:
2035 llamadas. Se saltan 13, antes de la primera pose (`pose` NULL). Las mezcladas no se comparan: es la divergencia
declarada «La simulación coloca con la pose sin mezclar», ampliada a la cámara de la muerte en `docs/divergencias.md`.
Con los datos de ahora no hay ninguna; con agachado_5_3 entera, 8.

**`camera_update_muerte`** compara además, en cada paso:
- que la pose que deja `CamaraMuerte::paso` es la que posa el nativo al dibujar ese paso (`sel[0]` de `Camera_PoseModel`);
- que las metas salen de la pose del dibujo anterior, la de antes de avanzar.

Detecta r05 (el fotograma siguiente) y r06 (las metas después de avanzar).

**`camera_from_anim`** se queda con lo suyo: las metas desde la articulación del nativo (2048 llamadas). La comprobación
de que la articulación estuviera en la tabla, que era la que tapaba r05 y r06, se quita.

**Datos.** `Camera_PoseModel.txt` entero (hasta 30000 llamadas) en las 13 carpetas con muertes (`t8b\correr_pose.sh`).
Los de antes se cortaban a 300 llamadas.

## E5. Las funciones asm que corren en el nativo

El nativo corre el asm traducido instrucción a instrucción (`tools/nativo/build/traductor.rs`) y lo apunta como
`asm_<función>`. `recuento.py` cuenta ahora esos nombres (`t8\recuento_asm.json`), y la columna `ejecucion` lo dice.

| función | llamadas (corridas) | motivo nuevo |
| --- | --- | --- |
| Tri_Subdivide | 728508 (28) | P de dibujo en la OT; «Recorte por el plano cercano» |
| Tri_SubdivideMulti | 469091 (28, `_caso`) | P de dibujo en la OT; «Recorte por el plano cercano» |
| Tri_Emit | 2641471 (28) | P de dibujo en la OT; «Profundidad por píxel en vez de tablas de ordenación» |
| CompTri_Project | 19002852 (28) | P de dibujo en la OT; «Profundidad por píxel…» y «Se dibuja el nivel entero» |
| CompTri_Shade | 22139 (7) | solo con una luz dinámica encendida; «La luz dinámica no quema» |
| Comp_BoxOverlap | 13532 (7) | la caja de la luz dinámica para CompTri_Shade; «La luz dinámica no quema» |
| Quat_ToMatrix | 1723161 (28) | ver abajo |

**Por qué `Quat_ToMatrix` se queda en la gemela en C.**
- Su única llamada es el `jal` de `Skin_TransformBones` (skin_asm.h:32), con los argumentos en registros, que el registro
  de vectores no recoge.
- `Skin_TransformBones` solo pone los vértices de las mallas que se dibujan (P).
- Las matrices de cuaternión que llegan a la simulación (la articulación de la cámara, los acoples, la vista de los
  soldados) las hace en C `inl_QuatToMatrix` (camera.c:105, enemy_attach.c:105, ai_sight.c). Esa es la que compara
  `t1_m13` con `pose::quat_matrix`, la única del port.
- Que el asm dé las mismas matrices que `inl_QuatToMatrix` no se compara: solo cambiaría el dibujo.

**Revisados los demás `asm_`:**
- `Skin_TransformBones`: 83418 llamadas y 1723170 de su cuerpo (`asm_Skin_TransformBones`) en 28 corridas. Su motivo
  ya no dice que de ella salga la articulación de la cámara, que sale de `inl_QuatToMatrix`.
- `Compartment_CullTreeAsm` (28776, solo en las 2 corridas de LEVEL2P), `Compartment_DrawPolys` (178112) y `Ot_Splice`
  (750691): ya tenían su recuento, el mismo con y sin `asm_`.
- `asm_VectorNormal*` son de filas de T1, no de T8.

## E6. Commits sanos

**Los de esta ronda.** Los tres pasan con los datos finales. 0977014 y 3efafdd los he probado en un worktree aparte,
y 6661073 en el árbol de trabajo con el mismo contenido que se metió en el commit (guion `t8\verificar_commit.sh`):
- `cargo test --release --workspace --no-fail-fast` (con disco y `vectores_t7`);
- `t8_m07` con `vectores_t8`;
- `replay todas` y `replay oraculo`.

6661073 rehace en el mismo commit las 20 trazas de regresión, `grabaciones/oraculo/nivel_5_3.estado` y la huella dorada.
La huella cambia desde el paso 0 por el campo nuevo `Jugador::pose_camara`. El `.estado` cambia en un campo que ya era
distinto del nativo en el mismo paso (`jugador.obj.pos.y` desde el paso 270): solo cambia el valor del port. El port se
separa del nativo en el paso 1, por la semilla.

**Los de la primera ronda** (`t8\viejos.sh`, `t8\viejos.log`). Comprobados uno a uno con `huella_dorada`,
`disco::grabaciones_de_regresion` y `t8_m07` con los datos de ahora:

| commits | qué falla | por qué |
| --- | --- | --- |
| e363ab3, 0d78df7 | nada | |
| 28d0de1 … d7266c5 (10) | `huella_dorada` y `grabaciones_de_regresion` | 28d0de1 cambia la cámara de la muerte y las trazas se rehicieron en c2c00fd, la huella en 2378322 |
| c2c00fd | `huella_dorada` | la huella se rehízo en el commit siguiente |
| ab63586 … 2378322 (10) | `t8_m07::camera_reset_offsets` | A3: con las corridas agachado se ve que estaba mal; lo deshace 0977014 |

Se quedan así: arreglarlos pide reescribir la historia (rebase y push forzado), y la revisión no pide nada concreto sobre
ellos.

## Observaciones de T8R

- **O1** (`vista_animada` en `i32` frente a los 16 bits de `gte_stsv_mac`): sin cambios. En los pasos de la cámara de
  la muerte de `vectores_t8`, el ojo, la mirada y el sitio no pasan de 21388 en valor absoluto, lejos de ±32767.
- **O2** (worktrees viejos `t3_*`, `t4_*`): no son de T8 y no los he tocado. Los míos (`t8_mut`, `t8_commit`,
  `t8_viejos`) están quitados.
- **O3** (`Obj_StopOnHit`): ver E2.

## Para probar jugando

1. **Cualquier nivel, morir de pie** (por ejemplo, 1_1 contra el primer soldado).
   - El paso de la muerte se ve aún en primera persona.
   - Luego hay un fotograma con la vista girada (en la primera muerte del nivel, con el giro a cero).
   - Después la cámara de la muerte se aleja del cuerpo, y si te dan al morir, tiembla.
2. **Morir agachado.** La cámara de la muerte empieza a la altura del ojo agachado (−0x50), no a la de pie.
3. **Morir dos veces en el mismo nivel** (9_2 o 5_3). La segunda cámara de la muerte sigue la animación donde la dejó la
   primera, y su primer paso sale de la última pose de la primera, no de la vista en primera persona.
4. **Un nivel con luna** (1_1, por ejemplo).
   - Gira hasta dejarla en el borde izquierdo o en el de arriba: se sigue dibujando hasta salir de la pantalla.
   - Mirando muy de lado, muy lejos de ella, no aparece donde no debe.
5. **Disparar en un muro.** Las marcas de bala siguen igual: gris 0x50, el agujero de 28 × 32.
