# T8R — 2.ª revisión de T8 (M07: cámara y dibujo)

**VEREDICTO: OK** (sin errores; 6 observaciones, O1 a O6).

Los seis errores de la primera revisión (`informes\T8R_1.md`) están arreglados:
- E1: A3 deshecho, con datos del nativo agachado.
- E2 y E4: pruebas que juegan la cámara de la muerte del juego contra el nativo.
- E3: la luna, por los dos lados del corte.
- E5: las 7 funciones asm, con sus cuentas.
- E6: los 3 commits nuevos, sanos uno a uno.

Los arreglos nuevos A6 a A9 siguen al decomp, y cada uno tiene una prueba con datos del nativo que falla sin él. La verificación completa sobre 6661073 pasa.

Revisado: los 3 commits nuevos (0977014, 3efafdd y 6661073) sobre 2378322, con `informes\T8.md`.
- Solo lectura. Los worktrees `--detach` (`T8R`, `T8R_c` y `T8R_mut` en `oraculo_moh\worktrees\`) ya están quitados.
- Builds en `target_revision` y `target_revision_tmp`.
- Guiones y registros en `oraculo_moh\t8r\`: `verif2.sh` y `verif2\`, `commits.sh` y `commits\`, `mut2.py` y `mut2\`.
- No he mirado nada de moh99_native_making. El decomp lo he leído en local.

## 1. E1: A3 deshecho (0977014)

**El código.** `desplazamientos_al_morir(ojo)` toma los de `Camera_ResetOffsets`, pone el ojo a `ojo << 16` y mueve la mirada lo mismo (`+ (ojo + 0xF0) << 16`). El punto de al lado se queda. Es lo que hace player.c:698-701 sumado desde el último reset. `CamaraMuerte::new` los usa.

**Datos del nativo** (`t8b`, 4 corridas con el guion `agachar` sobre grabaciones del oráculo). En 2378322, con `vectores_t8`, `camera_reset_offsets` falla en `agachado_1_3 paso 1527`:

| | ojo | mirada | lado |
| --- | --- | --- | --- |
| nativo | −80 | −78 | −240 |
| port (A3) | −240 | −238 | −240 |

Es lo que decía E1, ahora con datos del nativo. Las corridas son del nativo de verdad (`correr.sh` y `correr_5_3.sh` llaman a `oraculo nativo` sobre las `.opgrab`).

**r01 y su inversa:**
- **r01** sobre 6661073: volver a poner `desplazamientos_iniciales()` en `new`. Fallan `t8_m07::camera_update_muerte` y `disco::la_camara_de_la_muerte_agachado`. `camera_reset_offsets` no lo ve, porque llama a la función directamente; el cableado lo vigila `camera_update_muerte`.
- **La inversa**: el código de 2378322 con los datos nuevos. Falla `camera_reset_offsets` (arriba).

**Mutaciones propias**, sobre `desplazamientos_al_morir`. Fallan `camera_reset_offsets`, `camera_update_muerte` y `disco::…_agachado`:
- q05: la mirada no se mueve con el ojo;
- q06: el punto de al lado también se mueve con el ojo.

**agachado_5_3, cortada en el paso 1440.** Es otra corrida del nativo (`correr_5_3.sh`), no un recorte de archivos. Se corta para que los commits intermedios no fallen por el defecto viejo de E4. No tapa nada en HEAD: con `vectores_t8e` (la corrida entera) he corrido `t8_m07` de 6661073 y pasan 18 de 18. Hay 18 muertes y 2165 pasos, y `camera_pose_model` aparta 8 pasos con la pose mezclada (`t8r\verif2\test_t8e.log`).

## 2. E2: `camera_update_muerte`, `camera_update_primer_paso`, A6, A7 y A8 (6661073)

**Las pruebas.**
- `camera_update_muerte` monta el `Jugador` y la `Entidad` desde la fila de antes de `Player_Die` (`camara.txt`, `jugador.txt`). Crea la cámara con `CamaraMuerte::new` y la juega con `CamaraMuerte::paso`. En cada paso compara pose, metas, desplazamientos, vista, sitio y giro con el nativo: 17 muertes (4 agachado), 2047 pasos.
- Los pasos que aparta (13, uno por cada primera muerte) los decide el estado del objeto del nativo (`render.pose` nulo), no el resultado.
- `vars[2]` se toma del nativo salvo agachado, donde antes exige que sea 30. Está dicho en la prueba: la animación sale del azar o de la causa.
- `camera_update_primer_paso` mira las dos cosas: en el nativo, el primer `Camera_FromAnim` es el paso siguiente al de `Player_Die` (17 de 17); en el juego, en 8 grabaciones del oráculo, la cámara no está animada en su `Player_Die` y sí en el siguiente.

**A6, la sacudida antes de moverse.** camera.c:197-204: la sacudida es lo último de `Camera_Update`; sube `obj->pos.y`, `look.y` y `side.y`, no `animEye`. `Obj_Move` viene después, en `Obj_UpdateAll` (objects.c:1032-1053). `CamaraMuerte::paso` hace `temblar(sacudida)` y luego `mover`, y `temblar` toca `pos.y`, `vista_mira` y `vista_lado`. Coincide.
- n01 (la sacudida después de moverse) y q01 (la cámara de la muerte sin sacudida): falla `camera_update_muerte`.

**A7, la pose posada.** Lo que dice el decomp:
- `Camera_FromAnim` (camera.c:127-160) lee `jointPos` y `pose` del `RenderObj`, y esos los deja `Camera_PoseModel` → `Obj_UpdatePose` → `Obj_PoseSkeleton` (camera.c:56-79, pose.c:389-487) en el último dibujo;
- con `sel[0].anim < 0`, o con el mismo fotograma sin mezcla, no vuelve a posar (pose.c:401-408);
- el objeto cámara vive todo el nivel.

`CamaraMuerte::posada` saca las metas antes de avanzar y se pone al día después solo si `pose.anim >= 0`, y `vida_nueva` la lleva a la muerte siguiente. Coincide.
- Fallan `camera_update_muerte` con n02, n03, r05 y r06, que son de T8, y con q02, que es mía: posar también sin animación.
- `camera_pose_model` también falla con q09, mía: el fotograma 0 toma el 1.

**A8, la altura.** `Player_Die` copia `radius`, `height` y `wallRadius` del jugador en el objeto cámara (player.c:244-246). `CamaraMuerte::mover` desliza ahora con `self.altura`, la de `j.altura`, la misma que usa el jugador en su propio `deslizar` (jugador.rs:1133). El radio sigue siendo `RADIO`, también en el jugador. Coincide.
- n05 (la altura de pie): falla `camera_update_muerte` en `agachado_1_3 paso 1530`.

**A2, el de la primera ronda.** Ya lo ve una prueba del nativo: r02, r03 y r10, de la primera revisión, fallan en `camera_update_muerte`, y también q10, mía: `matriz_previa` con el temblor restado. La prueba compara `matriz_previa` con `obj->m` del nativo en el paso de `Player_Die`.

## 3. E3: la luna por los dos lados (3efafdd)

**La prueba.** `moon_draw` mira ahora las 20 730 llamadas con cámara en la traza:
- 4815 en que el nativo la dibuja: cambia `g_DrawCtx.ots[]`, que en `Moon_Draw` solo es `addPrim(ot + 0x7F8)`, sky.c:68. Ahí compara los píxeles.
- 15 915 en que no la dibuja. Ahí exige que `moon_mesh` dé `None`.

r11 y r12, de la primera revisión, fallan.

**A9.** sky.c:59 corta con `flag < 0`. El bit 31 del FLAG es el OR de los bits 30 a 23 y 18 a 13, y para `rtpt` aquí eso son:
- IR1 e IR2 saturados (bits 24 y 23; IR3, el 22, no entra);
- SZ fuera de 0..0xFFFF (bit 18);
- la división (bit 17: SZ·2 ≤ H, o sea SZ ≤ 200);
- SX y SY saturados (bits 14 y 13).

Las sumas de 44 bits y MAC0 no pueden saltar con estas magnitudes. `moon_mesh` mira justo IR1, IR2, SZ en 201..65536 y SX/SY, con intervalos medio abiertos sobre el valor real. Eso equivale al truncado hacia abajo (`>> 12`) de la GTE. Coincide.

**La llamada al borde.** Es `nivel_5_4`, llamada 1733, paso 1735, en la cámara de la muerte. La he recalculado con la matriz del nativo:
- el punto derecho de la luna da IR1 = 32 792, un 0,07 % por encima del límite (32 768), y el nativo no la dibuja;
- el port, con la cámara en `f32` montada desde los puntos, cae justo por debajo;
- y da igual en pantalla: la esquina queda en SX ≈ 561..620, fuera de los 512 de ancho.

Apartarla está justificado. El umbral del 1 % es más ancho de lo que hace falta (O1), pero solo se aplica si port y nativo no coinciden, y solo aparta una llamada.

**n08 y n09 no se detectan.** Basta: con la luna del juego no se pueden ver.
- La luna está en (0, −17 142, 21 341) en todos los niveles que la tienen (es el `g_MoonPos` de `InitMoon` en las 14 carpetas con `Moon_Draw`). Sus tres puntos están a 25 375..27 467 unidades.
- **n09 (la división).** SZ ≤ 200 pide que la luna quede casi a 90° de la vista. Entonces IR1 o IR2 valen al menos unas 22 000·escala, y SX o SY se van muy fuera de −1024..1023 (o IR satura). Así que la división nunca decide sola.
- **n08 (IR2).** Para que IR2 sature con SY dentro de rango, el punto tiene que estar a más de unos 72° de la vista en vertical. La pantalla solo cubre unos ±25,6° en vertical (120 / (400 · 5/8)), y la luna ocupa unos 7,7°. Así que, cuando decide solo IR2, la luna está entera fuera de la pantalla, y la mutación no cambia nada visible.

**Mutaciones propias que no detecta** (O2):
- q07: IR1 sin la escala de la vista;
- q08: el corte de abajo de SY, 20 píxeles más arriba.

No hay datos en esas franjas: en las llamadas con luna la escala es casi 1, y ninguna esquina cae entre SY 883 y 903. No es un error: el código sigue al C y la prueba mira los dos lados con lo que hay.

## 4. E4: `camera_pose_model` y la divergencia de las poses mezcladas

**La prueba.** `camera_pose_model` sigue la pose que posa cada `Camera_PoseModel` con las mismas reglas que `Obj_PoseSkeleton`:
- no posa con `anim < 0` ni con el mismo fotograma sin mezcla;
- toma la mezclada con `blend > 0`, `shownAnim ≠ −1` y pose no nula;
- si no, la del fotograma.

Compara la articulación del port en esa pose con `eyeGoal` y la matriz de la GTE que deja `Camera_FromAnim`: 2035 llamadas. Aparta 13 por `render.pose` nulo, mirando el objeto, no el resultado. Con la corrida entera, 2145 llamadas y 8 mezcladas apartadas. r05 y q09 fallan.

**La divergencia.** «La simulación coloca con la pose sin mezclar» se amplía a la cámara de la muerte en `docs/divergencias.md`:363-379, con la causa, los pasos que cuenta (13 sin pose y 8 mezcladas en la corrida entera) y la prueba que la mide. Está bien declarada.

Hay un detalle de redacción (O3). Dice que antes de posarse «el original lee la pose a 0». En los vectores, `jointPos` sí está a 0, pero el giro sale de `prevPose`, que es memoria sin inicializar: en nivel_1_3, nivel_5_4, agachado_1_3 y nivel_9_2 es el mismo contenido sin sentido del montón del nativo. Lo que hace el nativo ahí no se puede reproducir, y quedarse con los desplazamientos de la primera persona es razonable. Solo conviene decirlo así. El comentario de la prueba (`PoseNativa::SinPose`) ya lo dice bien.

## 5. E5: las 7 funciones asm

**Las cuentas.** Las cuentas de `ejecucion` y del motivo de las 7 filas son las que conté en la primera revisión:

| función | llamadas | corridas |
| --- | --- | --- |
| `asm_Tri_Subdivide` | 728 508 | 28 |
| `asm_Tri_SubdivideMulti_caso` | 469 091 | 28 |
| `asm_Tri_Emit` | 2 641 471 | 28 |
| `asm_CompTri_Project` | 19 002 852 | 28 |
| `asm_CompTri_Shade` | 22 139 | 7 |
| `asm_Comp_BoxOverlap` | 13 532 | 7 |
| `asm_Quat_ToMatrix` | 1 723 161 | 28 |

**Los motivos.**
- Las 4 de la subdivisión y la proyección del TSP son P de dibujo, con «Recorte por el plano cercano», «Profundidad por píxel…» y «Se dibuja el nivel entero».
- `CompTri_Shade` y `Comp_BoxOverlap` van con «La luz dinámica no quema».
- Las divergencias existen.

**Quat_ToMatrix.** El motivo se sostiene:
- Su única llamada es el `jal` de `Skin_TransformBones` (skin_asm.h:32); el cuerpo está en skin_asm.h:226 y usa la GTE.
- Las matrices de cuaternión de la simulación salen de `inl_QuatToMatrix` en C (camera.c, enemy_attach.c, ai_sight.c y otros), y `t1_m13` la compara con `pose::quat_matrix`, la única del port.
- Además, lo que de verdad llega a la simulación desde la pose de la cámara (la articulación y su giro) lo compara `camera_pose_model` en 2035 llamadas, y es igual.

Así que, aunque el asm redondeara distinto, solo cambiaría el dibujo de las mallas (P).

**`Skin_TransformBones`.** Su motivo ya no dice que de ella salga la articulación de la cámara. Está bien.

## 6. E6: commits sanos

**Los 3 nuevos, uno a uno** (`t8r\commits.sh`, worktree `T8R_c`, con disco):

| commit | `cargo test --release --workspace` | `t8_m07` (`vectores_t8`) | `replay todas` | `replay oraculo` | `git status` |
| --- | --- | --- | --- | --- | --- |
| 0977014 | OK | 15 de 15 | 20, 0 distintas | 0 cambian | vacío |
| 3efafdd | OK | 15 de 15 | 20, 0 distintas | 0 cambian | vacío |
| 6661073 | OK, 625 pasan | 18 de 18 | 20, 0 distintas | 0 cambian | vacío |

- 0977014 no cambia las trazas, y está bien: ninguna grabación de regresión muere agachada.
- 6661073 rehace en el mismo commit las 20 trazas, `nivel_5_3.estado` y la huella dorada.

**Los viejos** (28d0de1..c2c00fd, y ab63586..2378322 con los datos nuevos). La declaración basta:
- `informes\T8.md` («E6») dice commit a commit qué prueba falla y por qué;
- arreglarlos pide reescribir la historia y hacer push forzado, y eso no se hace;
- HEAD y los commits de esta vuelta están sanos.

Si algún día se hace bisect, esa tabla dice qué saltar.

## 7. n06: `Obj_StopOnHit`

camera.c:240-246: con `COLL_FLOOR` pone `speed = 0` y `state |= ST_BUMPED`. En las 209 llamadas de `vectores_t8` la cámara llega con `obj.speed=0` y `obj.state=32768` (0x8000, ya puesto), así que la llamada no cambia nada que se vea en los datos. Y `camera_update_muerte` juega esos 209 pasos con sitio y giro iguales.

El motivo de la excepción, con el recuento, es correcto. Se acepta.

## 8. Verificación sobre 6661073

`t8r\verif2.sh` en el worktree `T8R`, con `CARGO_TARGET_DIR=target_revision`, `OPENPATTERSON_DISC` y `ORACULO_VECTORES`. Registros en `t8r\verif2\`.

```text
HEAD 6661073
fmt 0           cargo fmt --all -- --check
clippy 0        cargo clippy --workspace --all-targets -- -D warnings
clippy_wasm 0   cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings
test 0          cargo test --release --workspace (vectores_t7): 625 pasan, 0 fallan, 1 ignorada
test_t8 0       cargo test --release -p oraculo --test t8_m07 (vectores_t8): 18 pasan (cuentas como en T8.md)
test_t8e 0      la misma con vectores_t8e (agachado_5_3 entera): 18 pasan
todas 0         replay todas: 20 grabaciones, 0 distintas
oraculo 0       replay oraculo: 30 grabaciones frente al nativo, 0 cambian respecto a su .estado
status          vacío
comprobar       herramientas/comprobar_funciones.py: RESULTADO: OK (también tras rellenar el CSV)
refs            t8\refs_t8.py: mal 0
```

## Mutaciones de T8R (2.ª vuelta)

`t8r\mut2.py`, sobre 6661073. Registros en `t8r\mut2\<id>.log` y `mut2\resumen.txt`.

| id | función | cambio en el juego | resultado |
| --- | --- | --- | --- |
| r01 | Camera_ResetOffsets | A3 otra vez | fallan `camera_update_muerte` y `disco::…_agachado` |
| q01 | Camera_Update (A6) | la cámara de la muerte no tiembla | falla `camera_update_muerte` |
| q02 | Camera_PoseModel (A7) | posa también sin animación | falla `camera_update_muerte` |
| q03 | Camera_Create (A7) | `Jugador::reaparecer` no guarda la pose | no falla nada (O4) |
| q05 | Camera_ResetOffsets | la mirada no se mueve con el ojo | fallan `camera_reset_offsets`, `camera_update_muerte` y `disco::…_agachado` |
| q06 | Camera_ResetOffsets | el lado se mueve con el ojo | fallan `camera_reset_offsets`, `camera_update_muerte` y `disco::…_agachado` |
| q07 | Moon_Draw (A9) | IR1 sin la escala | no falla: sin datos (O2) |
| q08 | Moon_Draw | el corte de abajo de SY, 20 px más arriba | no falla: sin datos (O2) |
| q09 | Camera_PoseModel | el fotograma 0 toma el 1 | fallan `camera_pose_model` y `camera_update_muerte` |
| q10 | Camera_Update (A2) | `matriz_previa` con el temblor restado | falla `camera_update_muerte` |
| q11 | Camera_Update (A6) | `amplitud = self.sacudida` aunque no queden pasos | no falla: equivalente en la práctica (O5) |
| q12 | Camera_Update (A6) | el jugador pasa amplitud 0 a la cámara de la muerte | solo `disco::grabaciones_de_regresion` (O5) |

Comprobación del 1 % del borde: `nivel_5_4` paso 1735, IR1 = 32 792 en el nativo (arriba, punto 3).

## Observaciones (no son errores)

- **O1.** El umbral de `borde_luna` (1 %) es unas 14 veces más ancho que el único caso que aparta (0,07 %). En IR eso son 327 unidades, y en SX unos 10 píxeles. Bajarlo a un 0,2 % seguiría cubriendo ese caso y exigiría más.
- **O2.** `moon_draw` no ve q07 (IR1 sin la escala) ni q08 (el corte de SY movido 20 px). No hay llamadas con la luna en la cámara de la muerte con la escala lejos de 1, ni esquinas con SY entre 883 y 903. El código sigue a la GTE; son límites de los datos.
- **O3.** La redacción de la divergencia (`docs/divergencias.md`:374-375) dice que antes de posarse el original lee «la pose a 0». En realidad `jointPos` está a 0 y el giro sale de `prevPose` sin inicializar (punto 4). Basta cambiar la frase.
- **O4.** `Jugador::reaparecer` (jugador.rs:578) lleva la pose posada como lleva `rot_camara`, y nada la prueba (q03). Para un jugador solo, `vida_nueva` la pone aparte (partida.rs:297, que n04 vigila en `disco`), y `reaparecer` solo se usa con `REINICIAR` y con varios jugadores, donde el nativo (LEVEL2P) nunca pone `CAM_ANIM` (level2p/player.c:181). No hay nada del nativo con que compararlo.
- **O5.** El cable del jugador a la cámara de la muerte (`let amplitud = self.amplitud()` → `c.paso(…, amplitud, …)`) solo lo vigilan las trazas de regresión (q12): `camera_update_muerte` pasa a `paso` la amplitud del nativo, y `camera_shake` mira el `Jugador`. Se podría cerrar montando en la prueba `sacudida` y `sacudida_pasos` del `Jugador` desde la fila del nativo y pasando `j.amplitud()`. q11 es equivalente en la práctica: con `-(x >> 1)` la amplitud llega a 0 antes de que se acaben los pasos.
- **O6.** Siguen las O1 y O2 de la primera revisión: `vista_animada` en `i32` frente a los 16 bits de `gte_stsv_mac`, sin casos en los datos (T8 da un máximo de 21 388), y los worktrees viejos `t3_*`/`t4_*` registrados.

## Cambios en la revisión

- **`informes\T8R.md` → `informes\T8R_1.md`** (la primera revisión); este informe es el nuevo `T8R.md`.
- **`funciones.csv`**, solo dos columnas de las 98 filas de T8. Copia de antes en `oraculo_moh\t8r\funciones_antes_t8r2.csv`; comprobado que no cambia nada más.
  - `revisada_por` = T8R en las 98.
  - `revision_excepcion`: «aceptada (T8R)» en las 83 con texto de excepción (las 79 excepciones y las partes de excepción de `Camera_Update`, `Camera_UpdateLookAt`, `Camera_Follow` y `Flash_Init`). En `Camera_Create`, con el motivo.
  - Vacía en las 15 sin excepción: se quitan los «rechazada» de la primera revisión en `Camera_ResetOffsets`, `Camera_PoseModel`, `Camera_FromAnim` y `Moon_Draw`.

## Qué probar jugando

1. **Morir de pie** (1_1, el primer soldado).
   - En el fotograma de la muerte aún se ve en primera persona.
   - Luego la cámara de la muerte se separa del cuerpo sin saltos.
   - Si te dan al morir, tiembla, y el temblor no se queda «pegado» al posarse.
2. **Morir agachado** (agáchate y deja que te maten). La cámara de la muerte empieza a la altura del ojo agachado, no de pie, y al caer no atraviesa techos bajos ni se queda más alta que el cuerpo agachado.
3. **Morir dos veces en el mismo nivel** (9_2 o 5_3).
   - La segunda cámara de la muerte arranca desde donde acabó la primera, sin un salto a la vista en primera persona en su primer fotograma.
   - El giro también sigue.
4. **La luna** (1_1, 2_3, 5_4, 7_1…).
   - Gira despacio hasta llevarla a los bordes de la pantalla: sale entera por el borde, sin cortarse antes ni aparecer de golpe.
   - Mirando muy arriba o muy abajo, no aparece donde no debe.
   - En la cámara de la muerte, con la luna cerca del borde, puede no verse un fotograma, como en el original.
5. **El cielo y las marcas**: estrellas, degradado y relámpagos como antes, y las marcas de bala igual (gris 0x50).

**VEREDICTO: OK**
