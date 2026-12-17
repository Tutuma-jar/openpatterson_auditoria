VEREDICTO: OK

# T1R (tercera revisión): la tanda T1 (M13), tercera vuelta

Revisora nueva y de solo lectura. La hace la sesión de T9R por encargo de la orquestadora. Estado revisado: `16029f5`. Commits de T1: `68f9329..e1150db`, `a3d2795..7ba4ceb` y `7307596..16029f5`.

- **Dónde:** dos worktrees aparte, ya borrados:
  - `oraculo_moh\worktrees\T1R_3`, en `16029f5`;
  - `T1R_3_antes`, en `16029f5` pero con el arreglo de `ObjDef_Find` quitado. El diff está en `oraculo_moh\t1r3\variante_antes.diff`.
- **Qué he tocado:**
  - no he tocado el checkout del repo ni he hecho commits;
  - en `revision\`, `T1R.md` pasa a `T1R_2.md` y este informe es el nuevo `T1R.md`;
  - en `funciones.csv`, solo las columnas `revisada_por` y `revision_excepcion` de las 141 filas de T1.

## Resumen

- **Todo lo que señalaron T1R_1 y T1R_2 está corregido** (tabla del punto 0). No quedan menores obligatorios.
- **El arreglo nuevo de código es fiel a `objects.c:321-337`.** Es `ObjDef_Find` con el id −1 (`7307596`), y su prueba fallaba antes del arreglo: `1_1 ObjDef_Find(-1)`, left `Some(3)`, right `None`.
- **Las 7 excepciones que se reescribieron se sostienen leyendo el C.** También `TransMatrix` y `TransposeMatrix`, que pasan a `igual`, y la divergencia nueva «Sin escala de objetos».
- **La muestra del 10 % sale limpia,** con la semilla `20261214`: 5 de 42.
- **La verificación completa en el worktree pasa** (sección 5).
- **Hay `revisada_por = T1R` en las 141 filas.** `herramientas/comprobar_funciones.py` da `RESULTADO: OK`.
- Dejo cuatro observaciones menores que **no obligan a rehacer** (sección «Menores»).

## Qué se ha comprobado

### 0. Las revisiones anteriores, punto por punto

| Punto | Estado en `16029f5` |
|---|---|
| T1R_1, error 1: unas 35 `igual` sin comparación real | Corregido en la 2.ª tanda. T1R_2 lo dio por bueno y no ha cambiado. |
| T1R_1, error 2: `inl_Rand` sin vector que falle | Corregido: vector de 8_1. Comprobado por T1R_2 y sin cambios. |
| T1R_1, error 3: 10 excepciones | Corregido. Sin cambios desde `7ba4ceb`, salvo `ObjDef_Find`, que es el error 1 de T1R_2. |
| T1R_1, menores: `RotMatrixYXZ`/`obj_update_matrix`, notas de `ratan2` y `SquareRoot12`, seis P | Corregidos. Las seis P se resuelven en la fila siguiente. |
| T1R_2, error 1: `ObjDef_Find` mal dada por igual | **Corregido**, en `7307596`. Ahora es `arreglado`. Ver 1 y 2. |
| T1R_2, error 2: `TransposeMatrix` dada por arreglada | **Corregido**: `igual`, V y `gte_cruzado`, sin commit. La nota dice que ya era la traspuesta. |
| T1R_2, error 3: 8 excepciones rechazadas | **Corregido.** `TransMatrix` pasa a `igual` (ver 2). Las otras 7 tienen ya un motivo que se sostiene (ver 4). |
| T1R_2, error 4: `Obj_UpdateMatrix` solo con escala 1 | **Corregido.** La divergencia declarada «Sin escala de objetos» está en `docs/divergencias.md:224` (`16029f5`). La fila lo dice, y la prueba cuenta las escaladas: 60 llamadas iguales y 0 escaladas. |
| T1R_2, menor: nota de `RotMatrixX` | **Corregido.** Cita `Grenade_Create` (`projectile.c:1201`) y `gte::lanzamiento`. |
| T1R_2, menor: la pausa no compara la lectura del eje | Queda como riesgo para T3 en el informe de T1. Es lo que se pidió. |
| T1R_2, menor: `Obj_RotMatrix` sin prueba propia | **Corregido**: `t1::obj_rot_matrix`, en `84c8e69`, con 60 llamadas iguales. Lee la `MATRIX` de los bytes de después: `m[3][3]` en 0..18 y `t` en 20..32, como en `MATRIX` de 32 bits. |
| T1R_2, menor: `equivalente_port` de `Obj_FindByType` | **Corregido.** Cita `enemigo.rs:1917` (`por_tipo`) y `jugador.rs:311` (`fin_fundido`), por `player.c:166`, el `TYPE_FADE`. Las líneas existen y son esas funciones. |

### 1. Las pruebas fallaban antes del arreglo

- **Único arreglo de código nuevo:** `7307596`.
- **Variante «antes»:** `obj_def_find` sin `if id == u32::MAX { return None; }`, que equivale al `iter().find` de antes. Las pruebas nuevas se mantienen.
- **Resultado** (registro en `oraculo_moh\t1r3\antes_objdef.log`):

| Prueba | Antes | Con el arreglo |
|---|---|---|
| `t1::obj_def_find_menos_uno` | **falla**: `1_1 ObjDef_Find(-1)`, left `Some(3)`, right `None` | pasa: «no está» en 24 niveles, y los 24 tienen relleno de id −1 |
| `t1::obj_def_find` | pasa: los 33 vectores no traen el −1, como dice T1 | pasa: 33 iguales |

- **La prueba discrimina:** exige que haya relleno con id −1 (`con_relleno > 0`) y llama ya a la función del port, `Bsd::obj_def_find` y `Bsd::obj_def`.
- **El resto de la tanda:**
  - `84c8e69` y `16029f5` son pruebas y documentación, no arreglos;
  - los arreglos de las tandas 1.ª y 2.ª no han cambiado desde `7ba4ceb`. Ya los comprobaron T1R_1 y T1R_2 y no los repito.

### 2. Los cambios frente al decomp

- **`ObjDef_Find`** (`objects.c:321-337`):
  - **El C:** `if (id != -1) { busca en g_pObjDefs; en LEVEL2P, también en g_ExtraObjDefs, con índice + g_ObjDefCount } return -1;`.
  - **El port:** `obj_def_find` devuelve `None` con 0xFFFFFFFF y, si no, la primera posición con ese id, como el `for` del C. Las `ObjDef` de `TWOPLAYR` van detrás de las del nivel, así que el índice es el del C también en LEVEL2P.
  - **`obj_def` usa `obj_def_find`**, así que todos sus llamadores siguen la regla del C. Son 26 sitios en `app`, `game`, `assets` y `oraculo`, y los he revisado con grep.
  - **Efecto en `recogibles`:** una clase con modelo −1 queda con `modelo: None`, y el centro y el radio salen de `map_or(([0;3], 15))`.
    - En el C, `Pickup_Create` (`pickup.c:209-238`) pasa el −1 a `Obj_Create`. `RenderObj_InitByType` (`objects.c:579-587`) no encuentra la `ObjDef`, y luego lee `p->render->def->corners` igualmente.
    - Es un camino sin `ObjDef` (comportamiento indefinido) que solo se tomaría si se creara un recogible de esa clase. Lo apunto como riesgo, no como error. No cambia ninguna grabación ni ningún `.estado`: lo he comprobado en la verificación.
- **`TransMatrix` como `igual`:**
  - la función es `m->t = v` y la comparan sus dos llamadoras en `Obj_UpdateMatrix` (`objects.c:268-269`) y `Obj_RotMatrix` (`objects.c:302-303`);
  - `t1::obj_update_matrix` compara `m.t[k]` con `pos >> 16`, y `t1::obj_rot_matrix` con 0;
  - en el port, `acople::colocar` usa `base = pos >> 16` (`crates/sim/src/acople.rs:106`), lo mismo que pone `TransMatrix`;
  - tiene más llamadoras (`projectile.c:1202` con v = 0, `matrix.c:92`, `enemy_attach.c:165`, la cámara, `decal.c` y `blood.c`), pero la función no tiene ramas. Lo acepto.
- **«Sin escala de objetos»** (`docs/divergencias.md:224`). He comprobado las citas:
  - `objects.c:540` (`copyVec3(&obj->scale, &def->scale)`);
  - `anim_cmd.c:684` (`QRY_SCALE`);
  - `objects.c:270-271`;
  - `obj_collide.c:467-468` (`gte_SetRotMatrix(&obj->m)` para lo que no es el jugador).

  El cohete con escala 1,8 ya lo midió T1R_2. Ver el menor 1.

### 3. Muestra del 10 % de las 42 `igual`

`random.seed(20261214)` y `random.sample(sorted(igual), 5)`. Es distinta de las semillas 20261212 (T1R_1) y 20261213 (T1R_2).

| Función | Juicio |
|---|---|
| `Level_InitSystems` | **Bien, como flujo** (T, `or`). `main_loop.c:52-63` es una lista de llamadas a subsistemas: reservas, mando, GPU, CD, sonido, textos, HUD. Corre una vez por nivel (17 niveles en el nativo), y lo que deja lo comparan las funciones de cada subsistema en su tanda. |
| `Player_NewLife` | **Bien**, con un menor. En `main_loop.c:295-324` llama a `Player_Restart` (arreglada y comparada), pone a 0 los contadores, sube `restarts` (que nadie lee en LEVEL: `level.h:2723`), pone la salud a 0x800000, llama a `Player_PlaceAtStart` y a `Obj_UpdateMatrix`. La salud y la posición entran en el volcado. La rama `medalCode != 0` (salud guardada del nivel) no la puede tomar el port, porque no tiene contraseñas: está en la divergencia «Pantallas de la shell que faltan». La fila no lo dice (menor 2). |
| `ResetLevelStats` | **Bien.** `main_loop.c:190-226` pone a cero 27 globales y las bajas de las 13 armas. La llama `Player_Restart` (`main_loop.c:234`) en cada vida, y el port crea `Estadisticas::default()` en cada vida nueva (`partida::vida_nueva` → `crear_seguido`). Las seis `g_Level*` del volcado son iguales, y `zonas` y `bajas_arma` también quedan a 0. `g_LevelReloads` (`projectile.c:1365`) no está en el port, pero ningún C la lee. |
| `LevelInit_Stub` | **Bien:** está vacía (`main_loop.c:47`) y la llama `main_loop.c:56`. |
| `Frame_Sync` | **Aceptable como flujo**, igual que la juzgaron T1R_1 y T1R_2. El cálculo de pasos (`idle.c:59-95`) en el nativo da un paso por fotograma, como el `FixedStep` del port. El trabajo de relleno (`Frame_IdleStep` y `Frame_IdleWork`) está en excepción, con la divergencia «Nada depende del tiempo de CPU». La diferencia de un paso del soldado la explica `f3f0764`. |

### 4. Excepciones (82)

- **Las 75 que aceptó T1R_2** no han cambiado: lo he comprobado con el CSV. Mantengo su `revision_excepcion`.
- **Las 7 reescritas** las he comprobado leyendo el C, y las acepto:

| Función | Comprobación |
|---|---|
| `ScaleMatrix` | La divergencia «Sin escala de objetos» cubre `obj->scale`. Además de `objects.c:271`, la misma escala entra por `Matrix_FromPosRotScale` (`matrix.c:85-95`, que llaman `obj_collide.c:1241`, `obj_collide.c:1283` y `objects.c:1612`) y por los acoples sin esqueleto (`enemy_attach.c:75` y `166-167`). Todo sale de `obj->scale`, que el port no guarda. Ver el menor 1. |
| `RotMatrixY` | Solo la llama la cámara (`camera.c:420`, `593` y `648`; comprobado con grep en `src/`), y la cámara no está en el volcado. Pendiente de herramienta. |
| `OuterProduct12` | Solo `camera.c:728-729` llama a la función (los acoples usan `gte_op12` directamente). La divergencia «El punto de mira de las balas» dice «no con la vista invertida» (`docs/divergencias.md:239`). |
| `InitRenderObject` | Pone `alpha = 0x80` y `semiTrans = 0` (`objects.c:361-363`), que lee `Player_OnTouch` (`player.c:1252`). En el port son `anim.rs:457-458` y se leen en `mundo.rs:431`. La pose queda a `NULL` (`objects.c:454`), y `Attachment_Place` se para con la pose nula, así que nada lógico lee la pose inicial. Ver el menor 3. |
| `Obj_DefaultDraw` | `objects.c:156-161`: pose y límites. Divergencias «La pose de los soldados y perros se calcula en cada paso» (`:113`) y «Nada se borra fuera de la vista» (`:541`). |
| `Obj_DrawModel` | `obj->drawn` (`objects.c:1836`) lo lee `SYS_DRAWN` (`anim_cmd.c:1932`). La cuenta fuera de pantalla está en `objects.c:1838-1846`. Divergencias «Se dan por dibujados» (`:299`) y «Nada se borra fuera de la vista». |
| `Obj_DrawAll` | `objects.c:1466-1472`: `MSG_OFFSCREEN` y `Obj_Delete`. Divergencia «Nada se borra fuera de la vista». |

### 5. Verificación completa (worktree en `16029f5`)

- **Variables:**
  - `CARGO_TARGET_DIR=oraculo_moh\target_revision`, y para el nativo `target_revision_nativo`;
  - `OPENPATTERSON_DISC`, `OPENPATTERSON_DECOMP` y `ORACULO_VECTORES=oraculo_moh\vectores_t1`.
- **Script y registros:** `oraculo_moh\t1r3\verif.sh`; los registros están en `oraculo_moh\t1r3\`.

```text
cargo fmt --all -- --check                                   0
cargo clippy --workspace --all-targets -- -D warnings        0
cargo clippy --workspace --target wasm32 -- -D warnings      0
cargo test --release --workspace                             0  (35 binarios, 350 pasan, 0 fallan, 1 ignorada)
replay todas <cue> grabaciones                               0  20 grabaciones, 0 distintas
replay oraculo <cue>                                         0  24 frente al nativo, 0 cambian respecto a su .estado
tools/nativo: cargo fmt --check                              0
tools/nativo: cargo clippy -- -D warnings                    0
tools/nativo: cargo test --release                           0  (7+7+7+15+2+1+1+4; gte_cruzado a 0 diferencias)
```

- **`t1_m13`:** pasan las 23 pruebas. Con `--nocapture`:
  - `Obj_RotMatrix`: 60 llamadas iguales;
  - `Obj_UpdateMatrix`: 60 con escala 1 y 0 escaladas;
  - `ObjDef_Find`: 33 iguales;
  - `ObjDef_Find(-1)`: «no está» en 24 niveles, los 24 con relleno.

### 6. El CSV

- `revisada_por = T1R` en las 141 filas de T1.
- `revision_excepcion` = «aceptada: …» en las 7 reescritas. Las otras 75 excepciones conservan la aceptación de T1R_2, que comparto.
- `herramientas/comprobar_funciones.py` da `RESULTADO: OK`.
- Solo cambian esas dos columnas en filas de T1: lo he comprobado frente a la copia `oraculo_moh\t1r3\funciones.antes_t1r3.csv`.
- El script está en `oraculo_moh\t1r3\rellenar.py`.

## Menores (no obligan a rehacer; para quien toque estas filas)

1. **El texto de «Sin escala de objetos» cita solo `obj->m` en `Obj_UpdateMatrix` y `Obj_Collide`.** La misma escala entra también por:
   - `Matrix_FromPosRotScale` en el choque: `obj_collide.c:1241` y `1283`, y `objects.c:1612`;
   - los acoples sin esqueleto: `att->scale = obj->scale`, `enemy_attach.c:75` y `166-167`. Sus ángulos se sacan luego de esa matriz con `TransposeMatrix` (`enemy_attach.c:307`).

   Conviene nombrarlas en la tanda de proyectiles y colisión.
2. **`Player_NewLife`:** la nota podría decir que la rama `medalCode` (`main_loop.c:314`) no se alcanza en el port, por la divergencia «Pantallas de la shell que faltan» (contraseñas).
3. **`InitRenderObject`:** si se agota `EnemyMeshPool_Alloc` (`objects.c:422`), falla la creación del soldado o del perro. El port no tiene esa reserva. No lo he medido. Seguramente no se alcanza con los tamaños del juego, pero es un efecto lógico que no cubre «Sin el montón de la consola» al pie de la letra.
4. **`Pickup_Create` con un modelo −1** lee `render->def` sin `ObjDef` (comportamiento indefinido en el C). El port usa el centro 0 y el radio 15. Solo importa si algún nivel crea un recogible de una de esas clases.

## Decisiones tomadas sin preguntar

- **El encargo.** Hago de T1R, tercera vuelta, en la sesión de T9R, por orden de la orquestadora, y sigo `prompts/T1R.md`. Los worktrees se llaman `T1R_3` y `T1R_3_antes`.
- **La variante «antes» de `ObjDef_Find`.** Quito solo la comprobación del −1 y dejo la firma `obj_def_find`, para que compile la prueba nueva. Equivale al `iter().find` de antes.
- **`TransMatrix` como `igual`.** La acepto aunque la prueba compare su efecto con `pos >> 16` escrito en la prueba: la función no tiene ramas, y el port usa ese mismo `pos >> 16` en `acople::colocar`.
- **Los cuatro menores no hacen rehacer.** Son precisiones de texto, o caminos que el port no alcanza por divergencias ya declaradas. Ninguno es una función mal dada por igual, una prueba que no fallaba, un arreglo infiel ni una excepción sin base.
- **La muestra** es de 5 de 42 (12 %), con la semilla 20261214.

## Riesgos y dudas abiertas

- **Los de T1 siguen abiertos:**
  - la lectura asimétrica del eje en la pausa (`CtlAxisRead`), para T3;
  - el choque con el cohete escalado, para la tanda de proyectiles y colisión;
  - `Obj_FindByType` con los props, que el port no tiene en su vista.
- **Los menores 3 y 4** (la reserva de mallas de los soldados y el recogible con modelo −1) no se han medido.

## Lo que necesita la fase siguiente

- **T1 queda cerrada por la revisora.** Falta la prueba jugando del usuario, con la lista del informe de T1.
- **Tanda de proyectiles y colisión:** el menor 1 (todas las entradas de `obj->scale`).
- **Herramientas de esta revisión,** en `oraculo_moh\t1r3\`:
  - `antes.sh` y `variante_antes.diff`: la comprobación «antes»;
  - `verif.sh`: la verificación completa;
  - `rellenar.py`: el CSV;
  - los registros `*.log` y `resumen.txt`.

## Qué tiene que probar el usuario jugando

No he encontrado ningún arreglo infiel. El port de `16029f5` se prueba con la lista del informe de T1:

1. **Recogibles en 1_1 y 2_1:** los botiquines y la munición se ven y se recogen como antes.
2. **Granadas de los soldados** (2_1, 3_1): salen y caen con normalidad.
3. **Empujar a un soldado o a un perro** andando contra él (1_1): el empuje es suave y sin tirones.
4. **Soldados que mueren o se mueven con animación:** el casco, el arma y la granada siguen pegados donde deben.
5. **Pausa con mando analógico:**
   - los sticks cambian de opción;
   - mantener no repite;
   - un toque pequeño hacia la izquierda no debería cambiar la opción.
6. **1_1, en la primera zona con soldado:** el soldado aparece en su sitio.
7. **Lo de la primera tanda:** la caída a ras de suelo al empezar y al reaparecer, y las estrellas de 1_1.
