VEREDICTO: OK

# T4R (tercera revisión): la tanda T4 rehecha por tercera vez (M04: animación, matrices, poses y texturas animadas)

Soy la revisora nueva, de solo lectura, de la tercera entrega de T4: los commits `b1bc38b..883256e` (4, sobre `84bde77`). Comprobé punto por punto el error que señaló la revisión anterior (E1 de `T4R_2.md`) y revisé todo lo que cambia. No he tocado el checkout del repo ni hecho commits en él.

- **Dónde trabajé:**
  - en el worktree `oraculo_moh\worktrees\T4R3` (en `883256e`, separado y ya borrado), con `CARGO_TARGET_DIR=oraculo_moh\target_revision` (el nativo, en `target_revision_nativo`). Para un escaneo de los programas usé un segundo worktree, `T4R3b`, ya borrado;
  - mis scripts, logs y vectores están en `oraculo_moh\t4r3\`.
- **Lo que he escrito en `revision\`:**
  - he renombrado la revisión anterior a `T4R_2.md`, y este informe es el nuevo `T4R.md`;
  - en `funciones.csv`, `revisada_por = T4R` en las 128 filas de T4 (ver «CSV»). `comprobar_funciones.py`: `RESULTADO: OK`.

**Resumen:**
- **E1 de T4R_2 está corregido y es fiel al C.** Un objeto que llega por una variable se da aunque esté muerto, en todos los llamadores de M04. Las búsquedas por tipo siguen saltando a los muertos.
- **La prueba nueva falla sin el arreglo.** Lo he repetido: `anim_cmd_query` da 233 llamadas distintas, y la primera es `1_3 llamada 2028 (paso 1450)`: `vars[0]` vale 0 en el port y 255 en el nativo.
- **883256e no es una forma de que la prueba pase: solo la endurece.** Con el arreglo, la prueba da exactamente lo mismo con 883256e y sin él. Sin el arreglo, 883256e convierte en fallos 45 llamadas que la versión anterior escondía como «el ojo».
- **Los datos del nativo son de fiar.** Las 386 llamadas de `AnimCmd_Query` de `vectores_t4\1_3` son idénticas byte a byte a las de la corrida independiente de T4R_2. Las 142 de `Ai_CanSee` son idénticas a las de una corrida mía. La traza de esa corrida es la misma.
- **La verificación completa pasa.**
- **Solo dejo notas** (imprecisiones de texto y un camino inalcanzable), ninguna que obligue a rehacer.

## E1 de T4R_2: un objeto por puntero se da aunque esté muerto (b1bc38b)

### El diff

- `Ctx::objeto` (`crates/sim/src/enemigo.rs:2098`) busca ahora `o.h == h`, sin `&& o.vivo`. Un borrado no está en la vista (`mundo.rs:1167`), así que sigue dando `Nada`.
- Con varios jugadores, la divergencia de 2P sigue igual: «el jugador» de la variable es el que atiende. `blanco` (`enemigo.rs:880`) da el vivo más cercano o, si no queda ninguno, el más cercano. Con un jugador, es el cuerpo, como `g_pPlayerObj`.

### Todos los llamadores de `objeto`, frente al C

| Orden (port) | C (anim_cmd.c) | Qué hace el C con un puntero | Port ahora |
|---|---|---|---|
| 0x2E `consulta` (arg. 4 y `QRY_DIST_ARG`) | `AnimCmd_Query`, :999-1126 | usa `subject` tal cual; busca por tipo solo si es 0 (:1015-1025) | igual: `Otro` vivo o muerto; `Nada` → `por_tipo`/`mas_cercano`/`Yo` |
| 0x1F (arg. 4) | `AnimCmd_SetOnObj`, :664-677 | `o` tal cual; si es NULL, por tipo o el propio | igual al elegir; ver N1 sobre escribir en otro |
| 0x37 con tipo −1 (arg. 3) | `AnimCmd_GetQuadrant`, :1510-1538 | `o` tal cual; sin él, 0 y 0 | igual |
| 0x3F/0x40 | `AnimCmd_RequestTo`/`StateTo`, :1641-1660 | `other->request/state \|=` si no es 0 | `sal.bits`; `mundo.rs:1193` lo aplica sin mirar `vivo`, como el C |
| 0x46 | `AnimCmd_FaceObj`, :1704 | usa `t->pos`, `t->rot` | `datos(t)` y `rot_y` del `Otro`, vivo o muerto |

- **Las búsquedas por tipo siguen saltando a los muertos**, como el C:
  - `por_tipo` → `Obj_FindByType` (objects.c:1927-1936, `OBJ_DEAD | OBJ_DELETED`);
  - `mas_cercano` → `Obj_FindNearestOfType` (ai_sight.c:394);
  - `SOLDADOS_CERCA` → `SYS_SOLDIERS_NEAR` (anim_cmd.c:1969).
- **Qué devuelve cada consulta con el jugador muerto, frente al C:**
  - `QRY_HEALTH` da `subject->health`, y en el port la `vida` del `Otro`.
  - `QRY_DIST` (`(obj−subject)>>16`, restando en 16.16) es en el port `resta_pos`, igual.
  - `QRY_ANGLE` es el valor absoluto de `Obj_AngleTo` en los dos.
  - `QRY_SEES`, `QRY_SEES_NEAR` y `QRY_SEES_IGNORE_OBJS` van a `Ai_CanSee` (anim_cmd.c:894), que no mira `OBJ_DEAD` del blanco. Solo lo mira en los objetos que tapan (`OBJ2_BLOCKS_SIGHT`). En el port, `ve` → `puede_ver` con la posición, la altura y el agachado del `Otro`.
  - `QRY_HEARS` no mira el sujeto.

  Todo está bien.

### La prueba: falla sin el arreglo (lo he repetido)

Script `oraculo_moh\t4r3\antes.sh`. Corre en serie en el worktree, con `vectores_t4`; los logs están en `t4r3\antes\`.

| Variante | `enemigo.rs` | `t4_m04.rs` | `anim_cmd_query` | Apartadas por «el ojo» |
|---|---|---|---|---|
| head | HEAD | HEAD | **pasa**: 1125 comparadas, 265 con el jugador muerto | 5 |
| e3 | `&& o.vivo` otra vez | HEAD | **FALLA**: 892 iguales, 233 distintas; primera `1_3 llamada 2028 (paso 1450)`: `vars[0]` port 0, nativo 255 | 5 |
| e3_sin883 | `&& o.vivo` otra vez | la de 172302c | **FALLA**: 892 iguales, 188 distintas | 50 |
| head_sin883 | HEAD | la de 172302c | **pasa**: 1125 comparadas, 265 con el jugador muerto | 5 |

- **En las cuatro**, `anim_cmd_get_quadrant` pasa con 26 comparadas (4 aparte). Sus llamadas con el jugador muerto van por tipo, como dice T4.
- **Las demás categorías aparte** son las mismas en las cuatro: `QRY_HEARS` 365, `QRY_SELF` 47, sin el jugador en la traza 36, `QRY_IN_SIGHTS` 6, no es soldado ni perro 2. Son las de la tabla de T4.
- **e3 en `replay`:**
  - `replay todas` da 8 distintas: `combate_dos_jugadores_1_1` (500), `piloto_1_1` (3172), `piloto_1_3` (2193), `piloto_4_1` (1032), `piloto_5_1` (909), `piloto_7_1` (664), `piloto_9_1` (761) y `piloto_dos_jugadores_1_1` (3402);
  - `replay oraculo` cambia 8 `.estado`: 1_3, 4_3, 5_1, 5_3, 5_4, 7_1, 7_2 y 9_2.

  Son exactamente las de 7edf4ed y las que predijo T4R_2.
- **Las 8 trazas se separan 1 o 2 pasos después de que muera un jugador.** Lo he mirado en la columna de la vida: `piloto_7_1` muere en el 663, `piloto_9_1` en el 760, `piloto_4_1` en el 1030, y en `combate_dos_jugadores_1_1` el segundo jugador muere en el 498. Es lo que dice T4.

### 883256e: una divergencia declarada y cierta, no un atajo

- **Qué cambia.** Antes, una consulta de vista distinta del nativo se apartaba como «el ojo de la pose dibujada» si, con el ojo del C sacado del nativo, `desde_el_ojo` daba lo del nativo. Ahora también se pide que el port haya escrito lo que da su `puede_ver` con ese blanco, es decir, que haya mirado al blanco.
- **Por qué es correcto.** Sin sujeto (`Nada`), el port escribe 0 en `VE`/`VE_CERCA` sin mirar a nadie. Con el criterio viejo, esa diferencia pasaba por «el ojo» siempre que el ojo del nativo diera 1. Así, el criterio viejo tapaba justo el fallo que se arreglaba.
- **Lo que mide la tabla de arriba.**
  - Con el arreglo, la prueba da lo mismo con 883256e y sin él: 1125 comparadas y 5 por el ojo. 883256e no hace pasar nada que antes fallara.
  - Sin el arreglo, el criterio viejo apartaba 50 llamadas por el ojo: las 5 de verdad y 45 del jugador muerto. Con 883256e esas 45 son fallos: de 188 a 233.
- **Las 5 que se apartan con el arreglo** las he listado con una traza temporal (`t4r3\ojo.log`): `2_2 llamada 11 (paso 15)`, `5_1 llamadas 47, 48 (paso 243) y 52 (paso 245)` y `5_3 llamada 43 (paso 37)`.
  - Todas son con el jugador vivo (`health` 0x800000), en pasos tempranos, y en los dos sentidos: el port ve y el nativo no, o al revés.
  - En las cinco, el port escribió lo que da su `puede_ver`, y el ojo del C da lo del nativo. Es la divergencia declarada «La simulación coloca con la pose sin mezclar», ampliada a los soldados sin dibujar, que ya aceptaron T4R_1 y T4R_2 en `ai_can_see`.
  - Ninguna es del jugador muerto.
- **El cálculo del criterio es coherente con lo que hace el juego.**
  - `suyo` llama a `puede_ver` con el mismo blanco que la prueba puso en la vista: la posición, `height` y `flags2` del `Ai_CanSee` del nativo. Usa también el alcance del nativo, el mismo que el port saca de `alcance_vista`/`alcance_oido` con el agachado deducido.
  - Usa `foto_de(actor, &a0)`, la foto del `Animador` de antes de la orden, que es la que usa `consulta`.
  - El destino es `a0.arg(1, …)`, como `consulta` (`dst = a.arg(1, mk, w(1))`).

### Los vectores nuevos del nativo

- `t4r3\cotejo.py`:
  - las 386 llamadas de `vectores_t4\1_3\AnimCmd_Query.txt` (60 primeras y 326 de los pasos 1440 en adelante) son idénticas byte a byte a las mismas llamadas de `t4r2\q13`, la corrida independiente de la revisión anterior;
  - las 60 primeras de `Ai_CanSee.txt` son las de antes (`t4c\Ai_CanSee.antes.txt`).
- **Corrida mía del nativo** (`t4r3\v13.sh`: `nivel_1_3`, solo `Ai_CanSee`, `--vectores-max 1000`):
  - da las mismas 421 llamadas;
  - las 142 de `vectores_t4` son idénticas byte a byte;
  - la traza es idéntica a la de `t4c\q13` (`cmp`).

### Lo que pedía T4R_2 además

- **«Decisiones y riesgos» corregido.** Ahora dice «el jugador muerto, por los dos caminos», y reconoce que la frase de la segunda entrega era falsa por la variable.
- **El punto 9 de «Qué probar jugando»**, reescrito con los dos caminos.
- **Las trazas regeneradas** (7edf4ed): explicadas una a una y repetidas por mí (arriba).

## Lo demás de la tanda

- **No cambia código fuera de `objeto`.** El diff de `84bde77..883256e` solo toca `enemigo.rs` (las 4 líneas de `objeto`), `t4_m04.rs` y las trazas.
- **El perro (8b360af), `Obj_FindByType` con el muerto (813f7e3), `orden_del_personaje` y los cuatro arreglos de la primera entrega** no cambian. T4R_1 y T4R_2 los aceptaron y repitieron que fallaban antes; la verificación los vuelve a pasar (`personaje_al_nacer`, `anim_cmd_get_quadrant`, `soldado_*`, `obj_angle_to`, entre las 74 de T4).
- **Las 57 excepciones** no cambian y conservan su `revision_excepcion` = `aceptada: …` de T4R_1 y T4R_2. Ninguna fila de T4 queda con «rechazada».

### Muestra del 10 % de las «igual» (semilla 4343: `random.seed(4343); random.sample(sorted(igual), 7)`)

| Función | Lo que he mirado |
|---|---|
| `AnimCmd_SetTrigger` / `Anim_SetTrigger` | anim_cmd.c:387-490 frente a `poner_disparador` (anim.rs:1061): condiciones en el orden de los bits, la tabla (la del modelo en su primera animación, la del canal 0 con 0xE o la del canal), el mismo disparador o el primer libre, `0xF` borra, `modo = h.b.b`, los argumentos copiados con `k_AnimOpWords`. La prueba compara el `Animador` entero en 1268 llamadas. Igual. |
| `Ai_AvoidWalls` | anim.c:397-460 frente a `evitar_paredes` (enemigo.rs:1827): las dos paredes laterales (la más cercana), delante con lado 1/2 y sin lado según `cross` (<0 y 0 → +0x400, >0 → −0x400), `spin.y = 0`, los bits `AIS_TURN_*`. El valor de vuelta no lo usa nadie (anim.c:531, :729). T por traza, 725 llamadas antes de diferir. Igual. |
| `Obj_SetAnim` | `poner` (anim.rs:546): `n as i16 < 0` → falso, máscaras y mezcla, forzar. `obj_set_anim` compara el `Animador` y el valor de vuelta en 1136 llamadas; aparta solo los modelos sin programas, con motivo. Igual. |
| `AnimCmd_SetFlags` | anim_cmd.c:500-509 frente a 0x10 (anim.rs:861): `h.b.a ≠ 0` → `flags2`, si no `flags`; `\|=` con `Anim_EvalArg(1, …)`; avanza 1. 66 llamadas. Igual. |
| `AnimCmd_ClearTriggers` | anim_cmd.c:1756-1764 frente a 0x47 (anim.rs:1037): apaga los `flags` de los disparadores del canal actual; avanza 0. 21 llamadas. Igual. |
| `Obj_CheckAnimTriggers` | Prueba de 1320 llamadas con la semilla de `rand` del nativo, que mira también el estado de `rand` al salir. Aparta los disparadores de botones y los que leen el mundo, con motivo. Su código no cambia desde T4R_1. Igual. |
| `Anim_EvalArg` | anim_cmd.c:2077-2087: `mask & (1 << (bit−1))` → `Obj_GetVar`. `Animador::arg` (anim.rs:537) hace lo mismo. Prueba de 1308 llamadas; solo aparta las variables de sistema. Igual. |

Ninguna de las siete compara en vacío: todas usan datos del nativo, y aparte solo dejan casos con motivo.

## Verificación en el worktree (`883256e`)

Script `oraculo_moh\t4r3\verif.sh`, el de T4 con mis rutas; los logs están en `t4r3\verif\`. Usé `OPENPATTERSON_DISC` (el `.cue`) y `CARGO_BUILD_JOBS=2`.

```
cargo fmt --all -- --check                                               OK
cargo clippy --workspace --all-targets -- -D warnings                    OK
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings  OK
cargo test --release --workspace --no-fail-fast                          OK: 38 binarias, 516 pasan, 0 fallos
pruebas T4 (vectores_t4)                                                 OK: 74 passed
pruebas T3 / T2 / T1                                                     OK: 9 / 74 / 23 passed
replay todas                                                             20 grabaciones, 0 distintas
replay oraculo                                                           29 frente al nativo, 0 cambian respecto a su .estado
tools/nativo: fmt --check / clippy -D warnings                           OK / OK
tools/nativo: cargo test --release (target_revision_nativo, desde cero)  OK: 7+7+7+15+2+1+1+4 pasan
```

- **Una primera corrida la paré y la repetí entera:** sin querer, añadí al worktree una prueba temporal mientras corría. La que vale es la segunda, con el worktree limpio (`git status` vacío antes y después).

## CSV

- **`revisada_por = T4R`** en las 128 filas de T4. Las 4 que T4 tocó en esta entrega (`AnimCmd_Query`, `AnimCmd_GetQuadrant`, `AnimCmd_SetOnObj` y `Ai_CanSee`) estaban vacías.
- **`revision_excepcion`:**
  - las 57 excepciones conservan su «aceptada»;
  - las filas que no son excepción quedan vacías, también las tres que T4R_2 marcó «rechazada (T4R2 E1)» y que T4 vació al arreglarlas.
- **La copia de antes** está en `oraculo_moh\t4r3\funciones.antes_t4r3.csv`. `comprobar_funciones.py`: `RESULTADO: OK`.

## Decisiones tomadas sin preguntar

- **Repetí la prueba con y sin 883256e,** además de con y sin el arreglo, para separar lo que hace cada uno. Es lo que pedía la orquestadora.
- **Saqué una corrida mía del nativo** (`Ai_CanSee` en 1_3) para no fiarme solo de los vectores que dejó T4. Los de `AnimCmd_Query` ya tenían la corrida independiente de T4R_2.
- **Escaneé los programas del disco** para ver si `SetOnObj` llega alguna vez a otro objeto (N1). Lo hice en un worktree aparte, ya borrado, con una prueba temporal que no está en el repo.
- **Las imprecisiones de texto no las cuento como error** (N1, N2): no esconden ningún fallo ni cambian ningún resultado.

## Notas (no obligan a rehacer)

- **N1. `AnimCmd_SetOnObj` sobre otro objeto.**
  - La fila del CSV dice que «el camino por puntero sigue al C desde b1bc38b». No es exacto: `objeto` elige como el C, pero la orden 0x1F del port solo escribe en el propio objeto, y sobre un `Otro` no hace nada. En el C, `o->health` y demás se escriben en el otro objeto. El informe de T4 sí lo dice bien en «Decisiones y riesgos».
  - **Es inalcanzable.** Las 348 `SetOnObj` de los programas y disparadores de los 31 niveles (24 de campaña y 12_1..12_7) llevan máscara 0, tipo −1 y sujeto 0: siempre el propio objeto. Lo cuento por lo alto, contando toda palabra con el byte alto 0x1F (`t4r3\set_on_obj.log`: `qry 1`: 107, `qry 19`: 229 y `qry 3`: 12).
  - Conviene corregir el texto de la fila cuando se toque, pero no cambia el resultado.
- **N2. Cifras del informe de T4.**
  - «Sin el arreglo, 50 llamadas sin sujeto se apartaban así»: de esas 50, 45 eran del jugador muerto, y las otras 5 son las del ojo de verdad, que se apartan también con el arreglo.
  - «386 de `AnimCmd_Query`… de los pasos 1440 en adelante»: las 386 incluyen las 60 primeras; de los pasos 1440 en adelante son 326 (y 82 de `Ai_CanSee`, de 142).
- **N3. Siguen valiendo** N1 y N2 de T4R_2 (el momento del `vivo` en la `Vista` y la instancia en `s8`), y N1 y N2 de T4R_1. T4 los pasa a la fase siguiente.
- **N4. Los worktrees de T4** (`t4_f1..t4_f4`, `t4b_e1`, `t4b_e2`, `t4c_e3`) siguen ahí; no son míos. Los míos, `T4R3` y `T4R3b`, ya están borrados.

## Lo que necesita la fase siguiente

- **Rutas:**
  - `oraculo_moh\t4r3\antes.sh`: las cuatro variantes y los replays de e3;
  - `t4r3\verif.sh`;
  - `t4r3\cotejo.py`: compara vectores llamada a llamada;
  - `t4r3\v13\`: la corrida de `Ai_CanSee` de 1_3.
- **Para T5:** la `Vista` como foto del paso (N1 de T4R_2) y `Enemy_OnTouch` con `obj->m` (N1 de T4R_1).

## Qué probar jugando

- **La lista de T4 vale entera** (puntos 1 a 10). Lo nuevo es su punto 9: **morir con soldados cerca** (1_3, 5_1 o 7_1, mejor con varios soldados que te estén viendo). En la cámara de la muerte, los soldados deben seguir «sabiendo» dónde está tu cuerpo, como en el original:
  - la distancia;
  - si lo ven;
  - tu vida a 0.

  Fíjate en si se acercan, si siguen apuntando o si cambian de animación. Lo que buscan por tipo (el cuadrante) ya no te encuentra.
