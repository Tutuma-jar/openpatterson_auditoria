VEREDICTO: OK

# T2R (quinta revisión): T2 rehecha por quinta vez (M02: proyectiles y choques)

Soy una revisora nueva y de solo lectura. He revisado la quinta entrega de T2: `cdd22f6` a `9862824`, sobre `5432d23`. Las revisiones anteriores están en `T2R_1.md` a `T2R_4.md` (la última, renombrada desde `T2R.md`).

- **Dónde lo revisé.** En dos worktrees aparte, ya borrados con `git worktree remove`:
  - `oraculo_moh\worktrees\T2R5`, en `9862824` limpio: la verificación completa y la prueba con entradas nuevas;
  - `oraculo_moh\worktrees\T2R5_extra`, en `9862824` con cambios provisionales: las versiones de antes de los arreglos (con variables de entorno) y una medición. Su diff está en `oraculo_moh\t2r5\extra.diff`.
- **Qué no he tocado.** Ni el checkout del repo (sigue en `9862824`, limpio) ni sus commits.
- **Qué he escrito en `revision\`:**
  - `T2R.md` → `T2R_4.md`, y este informe;
  - en `funciones.csv`, las columnas `revisada_por` (= `T2R`) y `revision_excepcion` de las filas de T2. Solo cambian 3 filas: `Obj_TraceSphere`, `Vec_AnglesTo` y `Projectile_AimFromCamera`. La copia de antes está en `oraculo_moh\t2r5\funciones.antes_t2r5.csv`.
- **Mis scripts y logs** están en `oraculo_moh\t2r5\` (`verif.sh`, `extra.sh`, `x_*.log`, `alt.log`).

## Resumen

- **Los dos errores de `T2R_4.md` están corregidos**, con pruebas con datos del nativo que fallan antes y pasan después. Lo he repetido yo, y he añadido una variante que se pasa de largo:
  1. **El radio del otro jugador en la mira sigue el orden de LEVEL2P** (cdd22f6). El jugador 1 ve al 0 como estaba al empezar el paso, y el 0 ve al 1 ya actualizado. Es lo que hace el C.
  2. **`Vec_AnglesTo` da la vuelta en 16 bits** en `arma_fija::angulos` (1a808ad), en las tres componentes.
- **El cambio de `tools/nativo` (`--angulos-prueba`, b3d6eb0) no tapa nada:**
  - solo añade una opción que sale antes de `arranque::correr`;
  - llama al `Vec_AnglesTo` del C compilado en el nativo;
  - he vuelto a generar el archivo de la prueba con el nativo de `9862824` y sale **idéntico, byte a byte**;
  - las entradas son de las que da el juego;
  - con 200 000 entradas nuevas (semilla 11) el port sigue dando lo mismo que el C.
- **La verificación completa pasa.** El clippy del nativo cayó la primera vez por un fallo del script de compilación (`0xc0000409`), y al repetirlo pasa.
- **Muestra del 10 % (7 funciones):** el código es fiel al C en todas. Hay debilidades en algunas pruebas, pero no son errores (ver §3).
- **Un riesgo nuevo para T9, que no cuento como error de T2** (ver «Decisiones»):
  - en el port, la bala del jugador 0 ve al jugador 1 después de la pasada de choques (`choques`, `montar`, `cuerpo_a_cuerpo`);
  - en el C lo ve antes de `Obj_CollideAll`;
  - no pasa en ningún paso de los datos: 0 de 3600.

## Los errores de `T2R_4.md`, punto por punto

### Error 1: el radio del otro jugador en la mira (`Obj_TraceSphere`)

**El C, comprobado otra vez:**

- `main_loop.c:208-209` (LEVEL2P) llama a `Obj_UpdateAll` y después a `Obj_CollideAll`.
- En `Player_Update`, `Player_Control` (level2p/player.c:1257) llama a `Player_UpdateAim` (:3226 o :3291) antes de `Obj_UpdateAnim` (:1332). Es `Obj_UpdateAnim` la que corre el programa del arma que cambia `boundRadius` (`QRY_BOUND_RADIUS`, anim_cmd.c:699-700).
- En la lista, el jugador 1 va antes que el 0. Lo vio T2R4 en los vectores: en el paso 1553, el primer `Player_UpdateAim` es el del 1.

**El port (cdd22f6):**

- `Mundo::paso` guarda `esferas_jugadores()` antes del bucle de los jugadores (mundo.rs:175) y se las pasa a `mirar_enemigos` y a `disparos` → `disparar_con` → `mira_objetos` → `candidatos_mira`.
- En `candidatos_mira`, el jugador `yo` ve a los de número menor (`k < yo`) con la esfera guardada, y a los de número mayor con la de ahora. Vale para el radio, el centro y la posición.
- `radio_limites` solo lo cambian `armas.rs:277` y `:421` (los programas de las armas, dentro del bucle). Así que el radio que ve cada jugador es el del C en los dos sentidos.
- `Mundo::disparar` queda en `#[cfg(test)]` y llama a `disparar_con(…, &[])`, que es «ahora» para todos.

**La prueba** `t2_m02::radio_del_otro_jugador_en_la_mira`:

- Guarda las esferas antes de `mundo.paso` y llama a `candidatos_mira(…, &antes)` después del paso. Ese es el estado con el que `paso` llama a la mira: lo he comprobado midiendo que nada mueve a los jugadores entre el bucle y `disparos` en estas corridas (ver «Riesgos»).
- El jugador mirado se encuentra por su posición de antes o de después, solo para identificarlo. Lo que se compara es el radio.
- Hay una corrida nueva, `2p_12_1_cambiada`: la misma grabación con los mandos de los dos jugadores cambiados. La genera `oraculo_moh\t2d\cambiar`, un programa de 10 líneas que solo hace `swap(0, 1)` de los mandos. Sus vectores salen del nativo como los demás.
- **Resultado (mío):** el 1 mira al 0, 2378 iguales (12 en pasos en que cambia el radio); el 0 mira al 1, 2140 iguales (3 en pasos en que cambia).

**Fallan antes (repetido por mí,** `x_resumen.txt`**):**

| Variante en `candidatos_mira` | `radio_del_otro_jugador_en_la_mira` |
|---|---|
| Actual | pasa |
| `T2R5_ORDEN`: la esfera de ahora para todos (lo de `5432d23`) | **falla**: «2p_12_1 paso 1553: boundRadius del jugador 0 en la mira del jugador 1», 400 en el port y 200 en el nativo |
| `T2R5_TODOS_ANTES`: la esfera de antes para todos (variante mía, que se pasa de largo) | **falla**: «2p_12_1_cambiada paso 1607: boundRadius del jugador 1 en la mira del jugador 0», 200 en el port y 400 en el nativo |

Así que la prueba distingue los dos sentidos, como pedía T2R4. Las otras pruebas de la mira (`mira_del_jugador` con 15 204 llamadas, `objetos_que_ve_la_mira`, y las 6 sintéticas de la mira) pasan en las tres variantes. Era lo esperable: `mira_del_jugador` recibe los candidatos del nativo.

**docs/divergencias.md** (a126dee) dice que entre jugadores el momento se sigue. Para el radio es cierto. Para el centro y la posición hay un matiz en `disparos`: lo dejo como riesgo para T9 (abajo).

### Error 2: `Vec_AnglesTo` sin la vuelta en 16 bits

**El C** (projectile.c:792-815): `(to - from) >> 16` en 32 bits, así que dx, dy y dz quedan en `[−32768, 32767]`. Esos mismos valores entran en `ratan2`, en IR1-IR3 de `gte_sqr_r2` y en `y`.

**El port (1a808ad):**

- `arma_fija::angulos` toma `hasta − desde` con `wrapping_sub` y lo pasa a `i16`, en las tres componentes. Es lo mismo que la resta en 16.16 seguida de `>> 16` cuando los puntos son enteros (`SVECTOR << 16`).
- `(d0·d0).wrapping_add(d2·d2)` no desborda en el producto, que con `i16` no pasa de 2³⁰; la suma da la vuelta como el MAC de 32 bits.
- **Los llamadores, comprobados uno a uno:**
  - **`Projectile_AimAngles` con blanco** (soldados, `enemigo.rs:2411`, y arma fija sin jinete): `from` es `tip << 16` sin fracción (`projectile_aim_angles` lo comprueba en sus 373 llamadas).
  - **`Projectile_AimAngles` sin blanco:** de `rear` a `tip`, los dos enteros.
  - **`V2_StartDive`** (`mundo.rs:733`): el C pasa `b = 2a − pos` en 16.16, con fracción. Pero `a − b = pos − a`, y `>> 16` da `pos_entera − a` porque la fracción es ≥ 0. El port toma `p = pos >> 16` y da lo mismo. La vuelta en 16 bits de la diferencia también coincide.
  - **`angulos_hacia`** (la bala del jugador): ya restaba en 16.16 con `wrapping_sub` y desplazaba.

**La prueba** `t2_m02::vec_angles_to_al_azar` y el cambio del nativo (b3d6eb0), mirados con atención:

- **Qué hace `sdk::angulos_prueba`:**
  - busca `Vec_AnglesTo` en el catálogo del nativo, es decir, la función del C compilada con clang;
  - la llama con `VECTOR` de 4 enteros y un `Vec3` de 3 `s32` de salida (level.h:155-159);
  - escribe `from`, `to`, `height` y `out.x`, `out.y`.
  - Sale en `principal.rs` antes de `arranque::correr`, como `--sdk-prueba`. No cambia nada de las corridas normales.
- **Las entradas:**
  - **Las pares** son puntos 16.16 con fracción, a menos de 0x1000 unidades entre sí. Es el rango de la bala del jugador (la mayor diferencia de las 889 llamadas reales es 3320).
  - **Las impares** son puntos `SVECTOR << 16` en todo el rango de 16 bits. Son los de `Projectile_AimAngles` y, en la diferencia, los de `V2_StartDive`, cuyas posiciones son `s16` en el mapa.
  - `height` es 0, como en las 5 llamadas del C (projectile.c:845, 857, 869, 887 y v2.c:656).
  - Son entradas que el juego puede dar.
- **Lo que compara la prueba:**
  - las 20 000 líneas con `angulos_hacia`;
  - las 10 000 enteras también con `arma_fija::angulos`;
  - exige al menos un caso de vuelta.
- **Comprobado por mí:**
  - `nativo_level --disco <cue> --semilla 7 --angulos-prueba 20000:…`, con el nativo compilado en `9862824` (`target_revision_nativo`), da un archivo **idéntico** a `vectores_t2\azar\Vec_AnglesTo.txt` (`cmp`).
  - Con `--semilla 11` y **200 000** llamadas (`oraculo_moh\t2r5\alt\azar`), la prueba da **200 000 iguales**, 100 000 con puntos enteros y 57 862 con una diferencia de 0x8000 o más (`alt.log`).
- **Fallan antes (repetido por mí,** con `T2R5_ANGULOS`, la resta en 32 bits de `5432d23`**):**
  - **falla** `vec_angles_to_al_azar` en la «línea 2: arma_fija::angulos([15169, −3721, −22699], [−7333, 32349, −6175])»: (−38993920, −40042496) en el port y (34799616, −40042496) en el nativo;
  - **falla** también la sintética `arma_fija::la_diferencia_da_la_vuelta_en_16_bits`;
  - `vec_angles_to` y `projectile_aim_angles` pasan con y sin el arreglo, como dice T2: sus vectores no llegan a 0x8000.
- **Una errata del informe de T2, sin importancia:**
  - el par es (`out.x`, `out.y`), es decir, (cabeceo, guiñada);
  - en la línea 2 lo distinto es **el cabeceo**: dy = 32349 + 3721 = 36070 da la vuelta;
  - la guiñada es la misma;
  - T2 escribe «guiñada distinta». El arreglo cubre las tres componentes, así que da igual.

### Lo demás que pedía T2R4

- **El predicado de `objetos_que_ve_la_mira`: corregido.** Ahora es solo `flags2 & (OBJ2_NO_TOUCH | OBJ2_BULLET | OBJ2_NO_AIM) == 0` (player.c:2081-2083). Aparte, comprueba que lo que se mira lleva `OBJ_PROP`. Salen los mismos 9 tipos.
- **`Zone_Init` y `g_FloorAtTri` en `Zone_FloorAt`: sin tocar.** T2R4 las dejaba como debilidades, no como errores. Siguen igual.

## 2. El diff frente al decomp

| Commit | Juicio |
|---|---|
| cdd22f6 `sim: La mira ve al otro jugador en el momento del original` | Fiel para el radio (arriba). El comentario de `candidatos_mira` cita bien el C. El riesgo de los choques va abajo. |
| 1a808ad `sim: Vec_AnglesTo da la vuelta en 16 bits` | Fiel (arriba). |
| b3d6eb0 `nativo: --angulos-prueba …` | Correcto, y no toca las corridas (arriba). |
| 0ff0aad, 9862824 (pruebas) | Comparan lo que usa el juego y fallan antes (arriba). |
| a126dee (docs) | Correcto para el radio. Para el centro en `disparos`, ver «Riesgos». |

- Los mensajes de commit siguen el formato `área: Resumen`, sin atribución.
- En el CSV, frente a `oraculo_moh\t2\funciones.antes_t2_5.csv`, T2 solo cambió `Obj_TraceSphere` (`equivalente_port`, `commit`) y `Vec_AnglesTo` (`resultado` → `arreglado`, `prueba`, `commit`, `equivalente_port`, `notas`), como dice.

## 3. Muestra del 10 % de las `igual`

`random.seed(2026121205)` y `random.sample` de 7 entre las 62 `igual` de T2, ordenadas por nombre. La hizo un subagente leyendo el C, el port y las pruebas; yo comprobé lo de `Wall_TestTri`.

| Función | C | Port | Juicio |
|---|---|---|---|
| `Wall_TestTri` | walls.c:256 | paredes.rs:111 `toca_tri` | **Fiel; la prueba directa es débil.** Las 1320 llamadas son de los pasos 1 a 4 (`--vectores-max 60`). Según el subagente, ninguna llega a la prueba del vértice dentro del radio, y solo 7 al NCLIP en planta, todas con ny ≥ 0. Pero `toca_tri` es la que usa `Walls_CollectTris` (paredes.rs:278), y `walls_collect_tris` compara con el nativo los triángulos recogidos en 1301 llamadas (76 añaden). Debilidad, no error. |
| `Wall_TriNear` | walls.c:23 | paredes.rs:79 | **Bien.** 1119 llamadas, con las 4 ramas de signo y resultados 0 y 1 en cada una. |
| `Floor_HeightAt` | floor.c:115 | suelo.rs:66 | **Bien.** `\|ny\| > 0x100` estricto, `d << 15`, la división y el recorte a s16. 1243 llamadas. |
| `Zone_Contains` | collide.c:609 | escenario.rs:91 | **Bien.** Rectángulo inclusivo en los dos. 1229 llamadas (307 con zona). |
| `inl_RayDots` | collide.c:231 | gte.rs:14 `punto` (rayo.rs:98-99) | **Bien.** MVMVA con sf = 0, MAC1 y MAC3 en 32 bits. 1260 llamadas. |
| `Coll_RayTris` | collide.c:251 | rayo.rs:80 `en_hoja` | **Bien** (ya salió en T2R4). Compara el triángulo y `limit`. El punto y la normal se comparan en `coll_trace_tree` y `world_trace_line`. |
| `inl_DotPlane` | obj_collide.c:5 (:482-486) | objetos.rs:447 (`punto`) | **Fiel; sin prueba propia.** Se compara dentro de `obj_collide` (362 llamadas con planos, 6 chocan), aunque hay 420 vectores propios. Debilidad. |

**Una debilidad común**, ya conocida: sin `ORACULO_VECTORES` u `OPENPATTERSON_DISC`, las V pasan con 0 llamadas. La verificación las corre con las dos variables.

## 4. Excepciones (38)

- **Las 37 que no cambian:** mantengo lo que pusieron T2R_1 a T2R4 (aceptadas), con `Obj_Hurt` y la `TYPE_BOX2` de `Obj_TraceLine`.
- **`Obj_TraceSphere`:** la `TYPE_BOX2` sigue **aceptada**. He quitado de `revision_excepcion` el error 1 de T2R4 y he dejado dicho que está corregido y repetido.
- **`Vec_AnglesTo`:** ya no es excepción ni «igual», sino «arreglado» con datos del nativo. En `revision_excepcion` dejo lo que comprobé.
- **`Projectile_AimFromCamera`:** sigue aceptada como pendiente. He quitado del texto la referencia al error 1 de T2R4, que ya está corregido.

## Verificación

Hecha en `oraculo_moh\worktrees\T2R5` (`9862824`, limpio), con:

- `CARGO_TARGET_DIR=oraculo_moh\target_revision`, `CARGO_BUILD_JOBS=4` y `OPENPATTERSON_DISC`;
- para el nativo, además, `OPENPATTERSON_DECOMP` y `target_revision_nativo`.

Script: `oraculo_moh\t2r5\verif.sh`; los logs, en la misma carpeta.

```
cargo fmt --all -- --check                                   OK
cargo clippy --workspace --all-targets -- -D warnings        OK
cargo clippy --workspace --target wasm32-unknown-unknown     OK
cargo test --release --workspace --no-fail-fast              OK (36 binarias "test result: ok", 0 fallos; sim 128)
t2_m02 con ORACULO_VECTORES=oraculo_moh\vectores_t2          74 passed; 0 failed
  Vec_AnglesTo al azar: 20000 iguales; 10000 enteros, 5780 con diferencia >= 0x8000
  radio del otro jugador: el 1 mira al 0 2378 (12 cambian), el 0 mira al 1 2140 (3 cambian)
  objetos que ve la mira: 1770, 1776, 1777 sí; 1771, 1772, 1774, 1775, 1778, 1779 no
replay todas                                                 20 grabaciones, 0 distintas
replay oraculo                                               24 frente al nativo: 0 iguales, 0 cambian respecto a su .estado
tools/nativo: fmt                                            OK
tools/nativo: clippy -D warnings                             1.ª vez: el build script cayó (0xc0000409, STATUS_STACK_BUFFER_OVERRUN);
                                                             repetido: OK (nclippy2.log)
tools/nativo: test --release                                 OK (7+7+7+15+2+1+1+4)
vec_angles_to_al_azar con 200000 entradas de --semilla 11    200000 iguales (57862 con diferencia >= 0x8000)
--angulos-prueba 20000 --semilla 7 con el nativo de 9862824  idéntico al archivo de vectores_t2 (cmp)
```

## Decisiones tomadas sin preguntar

- **La pasada de choques antes de `disparos` no la cuento como error de T2, sino como riesgo para T9:**
  - **El hecho.**
    - En el C, `Obj_CollideAll` corre después de `Obj_UpdateAll` (level2p/main_loop.c:208-209).
    - El empujón de las cajas cambia `obj->pos` (`Obj_Collide`, obj_collide.c:423, desde `Player_OnTouch`, level2p/player.c:2018), y montar en un arma fija también ocurre en `Player_OnTouch`.
    - Así que la mira del jugador 0 ve al 1 antes de los choques de ese paso.
    - En el port, `disparos` (mundo.rs:324) corre después de `choques`, `montar` y `cuerpo_a_cuerpo`, y `objetos::chocar` cambia `e.pos`. Así que el centro y la posición del jugador 1 que ve la bala del 0 pueden ser los de después del empujón.
    - La marca (`mirar_enemigos`, mundo.rs:308) sí va antes de los choques.
    - El radio no lo cambia ninguna de esas funciones: el arreglo del radio es exacto.
  - **Lo medido.** Lo medí en `T2R5_extra` (`T2R5_MEDIR`, `x_medir2.log`) en las dos corridas de dos jugadores: en **0 de 3600 pasos** se mueve algún jugador entre el bucle de los jugadores y `disparos`, y en 0 de los 93 disparos. `separar` y `apartar` tocan `mov`, como el C, y no `pos`.
  - **Por qué no lo cuento como error de T2.**
    - Es parte del momento en que corre `Player_UpdateAim` dentro del paso. Esa función es de M08 (T9) en LEVEL2P y de M01 (T3) en LEVEL.
    - El port calcula toda la mira (también el ojo del que dispara, después de moverse) en otro momento que el C, que la calcula en `Player_Control`, antes de `Obj_Move`.
    - No se puede medir con el nativo, porque las posiciones de `level2p_12_1` difieren desde el paso 1.
    - Y no se da en ningún dato.
  - **Lo que hay que precisar.** La frase de docs/divergencias.md («aquí igual») queda algo larga para el centro en `disparos`. Que la precise T9, o la orquestadora con ella.
- **`Wall_TestTri` e `inl_DotPlane`: debilidades de prueba, no errores.** El código es fiel, y lo ejercitan otras V con datos del nativo (`walls_collect_tris`, `obj_collide`). Es el criterio de T2R4 con `Zone_Init`.
- **He puesto `revisada_por = T2R` en las 105 filas de T2**, como las revisiones anteriores.
- **Un subagente** hizo la muestra. Comprobé su punto más serio (`Wall_TestTri`) en el código.
- **Mis cambios provisionales no están en el repo:** las variantes `T2R5_ORDEN`, `T2R5_TODOS_ANTES`, `T2R5_ANGULOS` y la medición `T2R5_MEDIR`. Están en `oraculo_moh\t2r5\extra.diff`.

## Riesgos y dudas abiertas

- **Para T9 (y T3 en LEVEL): el momento de la mira dentro del paso.**
  - En el C, el jugador mira en `Player_Control`, antes de moverse, y antes de los choques del paso.
  - En el port, la bala mira después de `choques`, `montar` y `cuerpo_a_cuerpo`, con el ojo ya movido.
  - Para el otro jugador: 0 de 3600 pasos afectados en los datos. Ver «Decisiones».
- **Lo de T2R4 que sigue abierto:**
  - el orden de la mira frente a los soldados en LEVEL (T3);
  - `boundRadius = 0xC8` en `Player_OnDamage`, que el port no hace (T3/T9);
  - `Obj_TrackBounds` (T9);
  - una entrada del nativo que llegue a la `TYPE_BOX2` de 4_1;
  - y las debilidades `Zone_Init` y `g_FloorAtTri`.
- **Las debilidades de la muestra:**
  - `Wall_TestTri`: vectores solo de los pasos 1 a 4, sin la rama del vértice dentro del radio;
  - `inl_DotPlane`: sin prueba propia.

  Si se rehacen los vectores con más llamadas por función (`--vectores-max` mayor o `--vectores-repetidas`), mejorarían.
- **El clippy del nativo cayó una vez** en el script de compilación (`0xc0000409`) y pasó al repetirlo. Parece del entorno (memoria), no del código.

## Lo que necesita la fase siguiente

- **T2 está cerrada por la revisión:** `VEREDICTO: OK`.
- **Datos:**
  - `oraculo_moh\vectores_t2` (`LEEME.md`): las secciones de `2p_12_1_cambiada` y de `azar`;
  - mis logs en `oraculo_moh\t2r5\`;
  - la segunda tanda al azar en `oraculo_moh\t2r5\alt\azar\Vec_AnglesTo.txt` (semilla 11, 200 000 llamadas).
- **Para volver a generar las entradas al azar:**
  ```
  nativo_level --disco <cue> --semilla N --angulos-prueba CUANTAS:ARCHIVO
  ```
  (con el nativo de `target_revision_nativo\i686-pc-windows-msvc\release`).
- **Para T3/T9:** los riesgos de arriba.

## Qué probar jugando

Lo que lista T2 vale. Además:

1. **En dos jugadores (12_x), el jugador 1 apuntando al 0 justo cuando el arma del 0 empieza o acaba una animación que agranda su esfera**, apuntando un poco al lado del 0. Debe comportarse como el original: un solo paso de diferencia que ya no existe. Basta con que no se note nada raro.
2. **9_4, la caída en picado del V2**, si se llega a ver. Con el V2 a más de 32 768 unidades en planta de su meta, ahora debe inclinarse como el original.
3. **En dos jugadores, el jugador 1 empujándose contra una caja o un objeto sólido mientras el 0 le dispara rozándolo.** Es el riesgo para T9. Si la bala hace algo raro justo en ese paso, apuntarlo.
