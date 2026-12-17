# T8 — M07: cámara y dibujo (comparar y arreglar)

Sesión T8, sobre la base 7adf8a5 de openpatterson_rust. 98 filas con `tanda = T8` (68 P, 25 T, 5 V), contando las dos
que K pasó de NA a T8 (`inl_StripVisible` y `Compartment_DrawWire`).

- Referencia: el nativo propio (`tools/nativo`, sin cambios desde 7adf8a5), con las 29 grabaciones de
  `grabaciones/oraculo` y la corrida del cohete.
- El decomp lo he leído en local. No he mirado nada de moh99_native_making.
- Datos del nativo en `C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t8` (su `LEEME.md` dice qué es cada
  archivo) y guiones y registros en `oraculo_moh\t8`.
- Mutaciones en el worktree `--detach` `oraculo_moh\worktrees\t8`, y el `cargo check` de cada commit en
  `worktrees\t8_check`. Los dos están quitados.
- Commits locales, sin push.

## Resumen

**Filas:** 15 «igual», 4 «arreglado» y 79 excepciones.
- 24 de las excepciones son «sin ejecutar»: ninguna llamada en las 30 corridas.
- Una excepción, `Camera_Create`, lleva un arreglo (af9d699) que no tiene prueba con datos del nativo (ver A5).
- `comprobar_funciones`: «RESULTADO: OK».
- `refs_t8.py`: 0 citas de `equivalente_port` mal en HEAD.

**Arreglos en el juego:**

| | commit | función | qué hacía mal el port |
| --- | --- | --- | --- |
| A1 | 0d78df7 | `Camera_BuildMatrix` | normalizaba la derecha y la vertical |
| A2 | 28d0de1 | `Camera_Update` | la cámara de la muerte empezaba un paso antes y con otra matriz |
| A3 | ab63586 | `Camera_ResetOffsets` | agachado, la cámara de la muerte salía de la altura del ojo |
| A4 | ff92751 | `Moon_Draw` | la luna se cortaba antes de tiempo a la izquierda y arriba |
| A5 | af9d699 | `Camera_Create` | la cámara de la muerte se volvía a crear en cada vida |

Además, varias funciones del juego salen a la luz, sin cambiar lo que hacen, para que el juego y la prueba usen el mismo
código:
- `app::camara_de_puntos` (e363ab3);
- `sim::camara::{matriz_vista, metas, acercar, vista_animada, desplazamientos_iniciales}`;
- `app::distancia_vision`;
- `app::primitiva_marca`.

**Trazas** (c2c00fd): las trazas de regresión y los `.estado` de `replay oraculo` se rehacen con estos cambios.
- La huella del mundo cambia desde el paso 0, por el campo nuevo `Jugador::rot_camara`.
- En los campos cambian las 8 trazas en que alguien muere: la vista de la cámara de la muerte empieza un paso más tarde,
  y tras la vida nueva el azar sigue otro camino.
- Cambian 6 estados (nivel_1_3, 4_3, 5_3, 5_4, 7_1 y 9_2), todos después de la primera muerte del port.
- El port ya se separa del nativo en el paso 1 (la semilla), así que estos cambios no se pueden leer como mejora o
  empeoramiento.
- La huella dorada de `sim::mundo::tests::huella_dorada` se pone al día en el commit siguiente, por lo mismo.

**Pruebas:**
- `tools/oraculo/tests/t8_m07.rs`: 15 pruebas con datos del nativo.
- `crates/game/tests/disco.rs`: `la_camara_de_la_muerte` ampliada y una prueba nueva, `la_camara_de_la_muerte_agachado`.
- Mutaciones: las 29 se detectan (ver «Mutaciones»).

**Las dos filas que K pasó a T8** (`inl_StripVisible`, `Compartment_DrawWire`) solo corren con `g_TspDebugDraw`. Esa
variable solo la pone el truco `CHEAT_WIREFRAME` (main_loop.c:982, level2p/main_loop.c:946). El port no tiene trucos:
es la divergencia declarada «Pantallas de la shell que faltan», que nombra el dibujo en alambre. Ninguna llamada en las
30 corridas, así que las dos quedan «sin ejecutar».

## Arreglos

### A1. La matriz de la vista no normaliza la derecha ni la vertical (0d78df7)

**El fallo.** La cámara de la muerte del port giraba la vista con la mirada y el punto de al lado, con los tres ejes
unitarios.

**El decomp** (camera.c:705-733, `Camera_BuildMatrix`):
- normaliza (`VectorNormal`) la mirada y la dirección al punto de al lado;
- la vertical es su producto (`OuterProduct12`), y la derecha, el de la vertical y la mirada, y **estas dos no se
  normalizan**;
- si el punto de al lado no queda perpendicular a la mirada, la derecha y la vertical encogen (en las grabaciones, la
  derecha llega a quedarse en el 39 %), y con ellas la imagen y los ejes del oyente (`Sound_ToListener`).

**El arreglo:**
- `sim::camara::matriz_vista` es la función en entero.
- `render::Camera` lleva lo que encoge (`escala`).
- El sonido (`matriz_oyente`) y la luna usan esa escala.

**La prueba que fallaba antes:** `t8_m07::camara_de_la_muerte` (`t8\oyente_antes.log`):
`nivel_1_3 paso 1451: fila 0: port [[8044, 1506, -390], …], nativo [[3136, 588, -154], …]`.

**Ahora:**
- `camera_build_matrix` da iguales las 51294 matrices de las grabaciones (1591 de ellas, de la cámara de la muerte).
- `camara_de_la_muerte` da 1591 pasos: 7955 puntos en el píxel del nativo y la matriz del oyente a menos del 1 %.
- `t7_m06::matriz_de_la_vista` compara ahora también el largo de las filas.

### A2. La cámara de la muerte empieza el paso después de `Player_Die` (28d0de1)

**El fallo.** El port ponía la vista de la cámara de la muerte en el mismo paso de `Player_Die`, con el giro del jugador.

**El decomp:**
- `Camera_Update` corre antes que `Player_Update` en la lista de objetos.
- En el paso de `Player_Die` (player.c:210-262) la cámara aún está en primera persona.
- El primer paso en `CAM_ANIM` (camera.c:163-206, `Camera_UpdateLookAt`/`Camera_Follow`) monta la vista con `obj->m`
  de antes de morir: el giro de la última cámara de la muerte y el ojo en primera persona.

**El arreglo:**
- `CamaraMuerte` lleva `animada` y `matriz_previa`.
- `Jugador::rot_camara` guarda el giro de la cámara entre vidas.
- La vista animada sale de `sim::camara::vista_animada`.

**La prueba que fallaba antes:** `t8_m07::camera_vista_animada`, con la matriz `obj->m` y `m.t` del nativo del paso
anterior. Fallaba el primer paso animado tras cada una de las 12 muertes de las grabaciones. Ahora pasan todos (1579 pasos).

### A3. La cámara de la muerte empieza con los desplazamientos de `Camera_ResetOffsets` (ab63586)

**El fallo.** El port empezaba la cámara de la muerte con el ojo a la altura del ojo del jugador (`j.ojo`): agachado,
más bajo.

**El decomp:**
- `Player_Die` (player.c:210-262) no toca `eyeOff`, `lookOff` ni `sideOff`.
- Siguen los de `Camera_ResetOffsets` (camera.c:218): el ojo a −0xF0, la mirada 200 por delante a −0xEE y el punto
  de al lado 200 a la derecha.

**El arreglo:** `sim::camara::desplazamientos_iniciales`.

**Las pruebas:**
- La que fallaba antes es `disco::la_camara_de_la_muerte_agachado`: se agacha con `accion::AGACHARSE`, muere y mira los
  desplazamientos. No usa datos del nativo, porque ninguna grabación muere agachada.
- La del nativo, `t8_m07::camera_reset_offsets`, compara la función con las 73 llamadas y con los 12 primeros pasos de
  la cámara de la muerte. Con el código de antes pasaba, porque en ninguna muerte de las grabaciones el jugador estaba
  agachado.

### A4. La luna se deja de dibujar donde la GTE satura (ff92751)

**El fallo.** El port dejaba de dibujar la luna con `|x| ≥ 768` o `|y| ≥ 904` alrededor del centro de la pantalla.

**El decomp** (sky.c:48-69, `Moon_Draw`): mira la saturación de SX y SY de la GTE, en −1024..1023 **con** el
desplazamiento de la pantalla (256, 120) ya sumado. Por eso el corte cae en −1280..767 en x y en −1144..903 en y
alrededor del centro: la luna muy a la izquierda o muy arriba sí se dibuja.

**La prueba que fallaba antes:** `t8_m07::moon_draw`: `apuntar_1_1 paso 378: el port no ve la luna`.

**Ahora:** 922 llamadas.
- Cada una proyecta los tres primeros vértices de la luna con la cámara del port montada desde el ojo y la mirada del
  nativo.
- El margen es de 1,25 píxeles más la anisotropía de la matriz del nativo, porque `VectorNormal` no da 4096 justos.
- El peor error se queda en el 89 % del margen.
- Se saltan 2 llamadas, en pasos sin cámara en la traza.

### A5. La cámara de la muerte sigue de una vida a otra (af9d699), sin prueba del nativo

**El fallo.** El port volvía a crear la cámara de la muerte (su animación) en cada vida.

**El nativo.** `Camera_Create` va una sola vez por nivel: 32 llamadas en las 30 corridas, una por cámara al empezar
(dos en las de LEVEL2P), aunque hay 11 vidas nuevas en 9 corridas. La vida nueva (`InitNewLife`) solo hace `Camera_Init`.

**El arreglo** (`game::partida::vida_nueva`): la animación de la cámara y su giro siguen. Así, la vida nueva no gasta el
azar del primer paso de su animación.

**La prueba:** `disco::la_camara_de_la_muerte`, ampliada, falla con el código de antes. No usa datos del nativo:
- para comparar con el nativo hay que llegar con el port a una segunda muerte (las hay en nivel_9_2 y nivel_5_3);
- el port se separa antes del nativo: en nivel_9_2 muere en el paso 610 y el nativo en el 316 (`t8\sonda_9_2.log`).

Por eso la fila es una excepción con el commit apuntado, no «arreglado».

## Decisiones

- **Primera persona** (`Camera_UpdateLookAt`, `Camera_Follow`, `Camera_Update`). La rama `CAM_FIRST_PERSON` la monta
  `app::camara` desde el jugador del port, en f32 y sin el paso de retraso: es la divergencia declarada «Cámara sin
  retraso». Las filas son «igual» o «arreglado» por la rama de la cámara de la muerte, que es entera y se compara, y la
  excepción de la fila nombra la rama que no se compara.
- **`Camera_PoseModel` y `Camera_FromAnim`.** La articulación de la cámara del port se compara en el fotograma del
  nativo. Se saltan las 9 primeras llamadas de las corridas con muerte: en ellas el nativo posa con `pose` NULL, el
  cuaternión local de `prevPose` sin componer y `jointPos` sin iniciar (de `malloc`).
- **`Camera_Shake`.** Si llega otra sacudida en el mismo paso, la primera se salta. La amplitud de `Player_OnDamage` es
  `sim::proyectil::SACUDIDA`.
- **`Sky_FillGradientAlt`.** En el paso de un relámpago, el `rand` de más es el de `Sound_Play` del trueno, y se mira como
  trueno.
- **`Flash_Init`.** Solo se comparan las 39 llamadas del jugador en una partida: la traza de LEVEL2P trae al primer
  jugador nada más. Las de los soldados y la ametralladora no se comparan porque el vector no dice qué arma llevan.
- **`Skin_TransformBones` y `Quat_ToMatrix`.** Son asm. Sus gemelas en C las compara `t1_m13`.
- **Las filas P de dibujo** (la OT de los modelos, el TSP, el volumen de vista, la subdivisión): excepción con la
  divergencia declarada que las cubre («Profundidad por píxel en vez de tablas de ordenación», «Se dibuja el nivel
  entero», «Recorte por el plano cercano», «La niebla», «La luz dinámica no quema», «Las marcas de bala»). Lo que deciden
  y sí tiene equivalente se compara: la primitiva de las marcas, las bandas del cielo, las estrellas, la luna y el
  fogonazo del arma.
- **Mínimos.** Las pruebas de T8 solo exigen un mínimo de comparaciones con la carpeta de datos de T8 (la que trae
  `camara.txt`). Así, `cargo test` con `ORACULO_VECTORES` en `vectores_t7` (la verificación común) no falla por falta de
  datos.

## Riesgos y dudas

- **El arreglo de `Camera_Create`** no tiene prueba del nativo (A5).
- **`camera_reset_offsets`** pasaba también con el código de antes: ninguna grabación muere agachada (A3).
- **El primer paso animado** de la cámara de la muerte usa `obj->m` de antes de morir: en la primera muerte del nivel,
  la matriz identidad. Así lo hace el nativo, y se ve un fotograma con la vista girada al mundo.
- **Los commits intermedios** 28d0de1…d7266c5 no pasan `disco::grabaciones_de_regresion`, `replay todas` ni
  `sim::mundo::tests::huella_dorada`. Las trazas y la huella se rehacen al final, en c2c00fd y el commit siguiente. Todos
  los commits compilan (ver «Verificación»).
- **`Obj_StopOnHit`** (167 llamadas) va dentro de `CamaraMuerte::mover` y no se compara suelto.

## Para probar jugando

1. **Cualquier nivel, morir de pie** (por ejemplo, 1_1 contra el primer soldado).
   - El paso de la muerte se ve aún en primera persona.
   - Luego hay un fotograma con la vista girada (en la primera muerte del nivel, con el giro a cero: mirando a lo largo de +z del mundo).
   - Después, la cámara de la muerte se aleja del cuerpo.
   - El encuadre se achica un poco al principio, cuando el punto de al lado no está en ángulo recto, y el sonido sigue
     esos ejes.
2. **Morir agachado.** La cámara de la muerte empieza a la altura de un jugador de pie (−0xF0), no a la del ojo agachado.
3. **Morir dos veces en el mismo nivel** (9_2 o 5_3). La segunda cámara de la muerte sigue la animación donde la dejó la
   primera, y no empieza desde el principio.
4. **Un nivel con luna** (1_1, por ejemplo). Gira hasta dejarla en el borde izquierdo o en el de arriba: se sigue
   dibujando hasta salir de la pantalla y no desaparece antes.
5. **Disparar en un muro.** Las marcas de bala siguen igual: gris 0x50, el agujero de 28 × 32.
