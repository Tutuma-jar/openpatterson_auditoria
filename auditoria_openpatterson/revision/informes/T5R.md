VEREDICTO: OK

# T5R — quinta revisión de la tanda T5 (M03), tras la 5.ª vuelta

Revisora de solo lectura (T5R5, la misma de T5R4). Reviso los 3 commits de la 5.ª vuelta (073f833, 00ee621 y 7e53ddd,
sobre 53bcc6c). Compruebo:
- E9 y los seis huecos de `T5R_4.md`;
- los cuatro casos nuevos de lógica copiada;
- las mutaciones que siguen pasando, con su motivo contado en todas las grabaciones;
- E1-E8.

Además repaso con mutaciones del juego las 29 pruebas de `t5_m03.rs`, reviso las 54 filas que cambian y una muestra
del 10 %, y paso la verificación completa hasta el final.

- **Worktrees**, los dos en 7e53ddd y ya quitados con `git worktree remove`:
  - `oraculo_moh\worktrees\T5R5`, limpio, para la verificación;
  - `oraculo_moh\worktrees\T5R5_wt`, para las mutaciones y para `cargo check` commit a commit.
- **Guiones y logs** en `oraculo_moh\t5r5\`:
  - `verif.sh` (logs en `verif\`);
  - `mut.py` y `mut_e.py`: 73 mutaciones del juego, logs en `mut\`, con la tabla en `tabla_mut.txt`;
  - `replay_mut.py`: las mutaciones que pasan, contra todas las grabaciones (logs en `replay\`);
  - `motivos.py`: los recuentos sobre los vectores (`motivos.txt`);
  - `check_<commit>.log` y `rellenar.py`.
- Cada mutación cambia `crates/sim` o `crates/game`, nunca la prueba, y se deshace con `git checkout -- .`. El
  worktree quedó limpio al final de cada tanda (`status: ''`).
- No he hecho commits ni push. El checkout del repo sigue en 7e53ddd y limpio.
- No he mirado nada de `moh99_native_making`. Sin subagentes.

## Resumen

- **E9 está resuelto.** Quién oye la voz lo decide el juego también en la reserva del ojo, y solo se pueden apartar
  las 9 llamadas fijadas. Con `!oye_la_voz(…)` en el juego, `enemy_alert_step` falla en 39 llamadas.
- **Los seis huecos están cerrados:**
  1. el ángulo de los tiros;
  2. las voces;
  3. el motivo de la pieza que no golpea;
  4. las líneas del CSV;
  5. cada commit compila;
  6. el repaso de las 29 pruebas.
- **Los cuatro casos de lógica copiada están bien arreglados.** No queda ninguna prueba que aparte llamadas mirando lo
  que da el juego.
- **Las tres mutaciones que pasan tienen bien contado su motivo en los 28 juegos de vectores del nativo.** Una vale
  además en todas las grabaciones; la de la explosión no (ver «Lo que pidió la orquestadora», punto 2).
- **E1-E8 siguen bien**, con el juego cambiado.
- **La verificación completa pasa entera** (`FIN2`).
- Quedan dos menores de texto y varias notas para tandas futuras, sin efecto en el veredicto.

## Lo que pidió la orquestadora

### E9: resuelto

- **El juego** (073f833):
  - `mundo::atender_alerta_con(esc, alerta, enemigos, ojo)`. Con `None` es la de `paso_alerta`.
  - `enemigo::oye_la_voz_desde`. `puede_ver` era ya `desde_el_ojo(esc, &ojo(c, f), c.ia.fov, …)`, así que
    `oye_la_voz` hace lo mismo que antes. Las trazas no cambian.
- **La prueba** (7e53ddd):
  - Fuera de `ALERTA_POR_EL_OJO` (5_3 llamadas 5-12 y 9_2 llamada 47), la petición del juego se compara con la del
    nativo y nada más.
  - Dentro, tiene que salir distinta, y la del juego con el ojo del nativo tiene que ser la del nativo.
  - Al final exige que se aparten exactamente 9.
  - Lo único propio de la prueba es `ojo_del_nativo`: pasa a un `Ojo` la pose dibujada del nativo, que el port no
    tiene. Es la misma conversión que en la prueba `ai_can_see` de T4. Lo cuento como conversión de datos.
- **Cambiando el juego** (`mut\a*.log`):

| Cambio en el juego | `enemy_alert_step` |
|---|---|
| `!oye_la_voz(…)` en la rama sin ojo (`a01`) | **falla, 39**; la primera 4_1 llamada 7 (paso 124), petición port 65536, nativo 0 |
| la rama del ojo dado al revés (`a02`) | falla, 9; la primera 5_3 llamada 5 (paso 255) |
| la rama del ojo dado mira con la foto vacía (`a03`) | falla, 9 |
| `!desde_el_ojo` en `oye_la_voz_desde`, las dos ramas (`a04`) | falla, 39 |
| atiende el primero de la cola (`a05`, E8) | falla, 18; la primera 4_2 llamada 7 (paso 358) |
| no pone la petición (`a06`) | falla, 15; la primera 5_1 llamada 7 (paso 449) |
| alcance a la cuarta parte (`a09`) | falla, 8; la primera 5_3 llamada 5 (paso 255) |
| `fov` 0x800 (`a15`) | falla, 5 |

- Pasan, y son límites de los datos (ver «Notas»): `a07`, `a08`, `a10`-`a14`.

### Los seis huecos

1. **El ángulo de los tiros: cerrado.**
   - `enemy_fire` compara la velocidad de cada tiro con la del rumbo, el cabeceo y la rapidez del nativo. Compara
     también la boca (`prevPos`) y la posición tras `Bullet_PullBack`.
   - Con `con_temblor` +1 falla en 309 (`j01`).
   - Con el cabeceo de la dispersión al revés, en 304 (`j02`).
   - Con el rumbo sin dispersión, en 305 (`j03`).
   - Apartar los 4 tiros con campos reciclados es apartar por el resultado, pero solo si todo lo que se puede comparar
     ya cuadra, así que no esconde nada.
2. **El volumen del culatazo: cerrado.**
   - `sonidos_y_voces` busca cada sonido del juego entre las voces que arranca el nativo y compara muestra, banco,
     volumen, tono y su azar.
   - El culatazo a medio volumen falla en 2 (`v03`).
   - Con otra muestra, en 3 (`v05`).
   - El casco a medio volumen, en 1 (`v04`).
   - El disparo a medio volumen, en 109 (`v01`); con otro azar del tono, en 110 (`v02`).
3. **El motivo de la pieza que no golpea: corregido y bien.**
   - Mi cuenta (`motivos.txt`), sobre las 664 llamadas de `Enemy_OnDamage` y `Dog_OnDamage`, que son todas las de la
     cobertura:
     - 618 golpes del jugador;
     - 36 explosiones;
     - 10 balas.
   - De los golpes del jugador, solo en los 3 culatazos la pieza del golpe es de las que golpean.
   - Con la mutación, `enemy_on_damage` y `dog_on_damage` pasan (`d02`), por lo que dice T5: `tocado_con_pieza` corta
     antes.
   - Con `replay` la mutación sí cambia el juego: 4 grabaciones del oráculo y 6 trazas de regresión, con la salud del
     jugador (0x800000 → 0x760000). Es el golpe de un soldado al jugador, que T5 ya deja para T6. Lo confirma.
   - **Menor M1:** «615 golpes del jugador» (CSV de `Enemy_OnDamage` y `Dog_OnDamage`, informe) son 618:
     582 + 33 + 3 = 618, y 618 + 36 + 10 = 664.
4. **Los números de línea: bien.**
   - De las 54 filas que cambian, en 48 solo cambian números (comparado con dígitos quitados).
   - Las 128 citas `ruta:N (nombre)` de las 90 filas T5 apuntan a una línea que nombra esa función en 7e53ddd.
5. **Cada commit compila:** `cargo check --workspace --all-targets` da 0 en 073f833, 00ee621 y 7e53ddd
   (`check_*.log`).
6. **T5 como revisora de las 29 pruebas: bien.** Lo repaso abajo, con una mutación del juego por prueba como mínimo.

### 1. Los cuatro casos nuevos de lógica copiada: bien arreglados

- **`herida`** ya no calcula el daño, `de_actor` ni de dónde viene. Arma un `Proyectil` o una `Explosion` con los
  datos del nativo y llama a `proyectil::herida_de_proyectil` / `herida_de_explosion`. Son `golpe_en` y
  `golpe_de_explosion`, los mismos que usan `Mundo::danar_enemigo` y `paso_explosiones`.
  - Revisé que `golpe` y el golpe de `paso_explosiones` dan lo mismo que antes: `origen` es `unidades(ex.pos)` como
    `c`, y `contado` se lee del valor actual.
  - Con el juego cambiado fallan:
    - `de_actor: true`, 9 (`x07`);
    - la bala desde `pos`, 10 (`x08`);
    - el daño de la bala a la mitad o +1, 8 (`x10`, `x11`);
    - la explosión con daño 0, 4 (`x03`);
    - la explosión desde otro sitio, 3 (`x04`).
  - Elegir el arma del jugador según el tipo del nativo es conversión. La prueba compara después el tipo que sale.
- **`golpe_del_jugador`** da al juego las piezas del arma del nativo (`pieza_del_jugador_golpea`,
  `tras_pieza_del_jugador`, las de `tocado_por_jugador`) y compara todas después. Sin volverla a normal falla en 3
  (`x06`).
- **`health_pickup_init`** ya no aparta. Sin salud para el grande fallan 11 (`h01`); sin salud para ninguna, 23
  (`h02`).
- **El casco que salta** solo toma la velocidad en planta (x, z) del nativo, y se cuenta (2). La vertical y lo demás
  se comparan.
- **Lo demás que aparta:** repasé todos los `Err` de `t5_m03.rs`. Todos miran datos del nativo, salvo el de los tiros
  reciclados de `enemy_fire`, que solo aparta si todo lo comparable cuadra.

### 2. Las tres mutaciones que siguen pasando

Cuento el motivo en los vectores (`motivos.txt`). Además corro `replay oraculo` (29 grabaciones) y `replay todas` (20
trazas) con el juego cambiado (`replay\resumen.txt`).

| Mutación | Tests | Motivo en los vectores del nativo | `replay` con la mutación |
|---|---|---|---|
| la explosión a medio daño (`x01`) o sin pieza (`x02`) | pasan | **bien contado:** las 36 explosiones (16 en 4_2, 8 en 5_3, 12 en 9_2) son todas las de la cobertura; 32 dan a un soldado con salud ≤ 0 antes y 4 en la pieza 0 (la cabeza); ninguna con salud fuera de la cabeza | `x01`: cambian 4_2 (la partida del port, que ya diverge del nativo desde el paso 1; la salud de un soldado en el paso 297 pasa a 393216) y 4 trazas de regresión. `x02`: 0 del oráculo, 2 trazas |
| las piezas que golpean, sin gastar (`x05`) | pasan | **bien contado:** de los 618 golpes del jugador ninguno lleva más de una pieza que golpea; en los 3 culatazos solo la pieza 0 ([5, 1, 1, 1]) | 0 cambian en las 29 y en las 20 |
| el alcance mayor (`a11` ×2, `a12` 0x7FFF; también `a10`, la mitad) | pasan | **bien contado:** en las 39 llamadas que atienden a alguien la distancia mayor es 1777 y el alcance es 3000 (4500 en 7_1) | 0 cambian en las 29 y en las 20 |

- **Conclusión:**
  - Para las piezas y el alcance, el motivo vale en todas las grabaciones.
  - Para la explosión, el motivo es cierto en todos los datos del nativo. Pero el juego sí da explosiones a soldados
    vivos fuera de la cabeza, en su propia partida de 4_2 y en las trazas de regresión. Ningún dato del nativo lo
    compara.
  - T5 ya lo dice en «Lo que necesita la fase siguiente» («quien revise las explosiones debería buscar una…»). Lo
    dejo como nota para la tanda de las explosiones, con estas grabaciones como pista.
  - No es un error de T5: el daño lo pone la pieza de la explosión (`Explosion_Create`), fuera de T5. Lo que resta
    `Enemigo::danar` está probado con las balas (`x10`, `x11`).

### 3. Las mutaciones de `wt8.sh`, confirmadas

Las corrí yo, una sola vez cada una, en mi worktree:
- la rama del ojo dado al revés (`a02`): falla, 9;
- la rama del ojo dado ignorado (`a03`): falla, 9;
- el alcance a la cuarta parte (`a09`): falla, 8, la primera 5_3 llamada 5 (paso 255).

Son las cifras de T5.

## Repaso con mutaciones de las 29 pruebas

Tabla completa en `oraculo_moh\t5r5\tabla_mut.txt`. Cada prueba falla con al menos un cambio en la función del juego
que dice probar:

| Prueba | Cambio que la hace fallar |
|---|---|
| `angle_wrap` | `envolver` +1 al subir (248) |
| `abs` | pasa con `aprox` >>1 (un solo componente: el cambio no la toca) |
| `vec_approx_len` | `aprox` >>1 (1404) |
| `obj_dist_xz` | `distancia_xz` de enemigo (73), de jugador (180) y `distancia_a_explosion` +1 (17) |
| `obj_quadrant_of` | `cuadrante` +1 (59) |
| `inl_rand_signed` | `con_signo` +1 (3) |
| `inl_jitter` | `con_temblor` +1 (503) |
| `inl_enemy_weapon` | `rafaga` +1 en `game::escenario::armas_enemigo` (19) |
| `pickup_find_kind` | `clase_recogible` +1 (falla, con un índice fuera de la tabla) |
| `health_pickup_init` | `h01` (11), `h02` (23) |
| `matrix_to_angles` | `angulos_de_la_matriz` con los argumentos cambiados (13) |
| `attachment_launch` | `max_botes` +1 (15); el frente sin cabeceo, E5 (15) |
| `attachment_fall` | gravedad al revés (182) |
| `bullet_pull_back` | `retroceso` >>3 (468) |
| `attachment_place`, `enemy_place_attachment` | `colocar` +1 en la posición (1436 cada una) |
| `escala_de_los_personajes` | no tiene función del juego: mira que el disco no escala los modelos (premisa) |
| `dust_puff_add` | `nube` con vida −1 (6) |
| `dust_puffs_update` | `paso_polvo` >>2 (343) |
| `obj_probe_move` | **pasa** con la mitad de la altura a la cuarta parte (nota) |
| `ai_set_scene_point` | `az` +1 (24) |
| `enemy_on_damage` | ver arriba (`x03`-`x11`, `v03`-`v05`, `g02`) |
| `dog_on_damage` | sin `HERIDO_POR` (1) |
| `enemy_set_range_vars` | cerca /4 (1440) y medio >>2 (1440) |
| `enemy_fire` | `j01`-`j03`, `v01`, `v02` |
| `enemy_set_attachments` | rapidez +6 (4, E7), umbral de `vel.y` (4, E7), rumbo −1 (5, E2); **pasa** con la junta +1 (nota) |
| `enemy_update_attachments` | gravedad al revés (67), `muerto` mal (4) |
| `enemy_alert_others` | sin `.rev()` (22, E6); **pasa** con `take(4)` (nota) |
| `enemy_alert_step` | ver E9 |

## E1-E8: siguen bien

- **E1:** con `rumbo_junto_a` desde `c.rot` falla la prueba de `sim` `el_lado_de_la_caja_va_con_la_matriz`.
- **E2:** con el rumbo de la granada −1, `enemy_set_attachments` falla (5).
- **E3:** con la suelta desde los pies pasa, como se aceptó en T5R2: es la rama sin llamadas.
- **E4:** el azar del tono se aparta solo en las llamadas contadas. El tono y el volumen ahora se comparan (`v01`-`v05`).
- **E5:** con el frente sin cabeceo, `attachment_launch` falla (15).
- **E6:** sin `.rev()` falla (22).
- **E7:** la rapidez +6 y el umbral de `vel.y` fallan (4 cada uno).
- **E8:** atender el primero falla (18).

## Menores (de texto, sin efecto en el juego ni en las pruebas)

- **M1.** «615 golpes del jugador» son 618 (ver hueco 3). Está en las filas `Enemy_OnDamage` y `Dog_OnDamage` y en
  el informe.
- **M2.** El CSV de `Enemy_OnDamage` dice todavía «En la 4.ª vuelta (t5f/wt5.sh): sin el daño del causante fallan 9».
  Con el juego cambiado igual (`dano_del_causante`, `None => dano + 1`), ahora pasa (`d01`).
  - Motivo: la rama `None` de `dano_del_causante` no la usa el juego. La bala lleva su daño directo en `golpe_en`
    (`dano: p.dano`), y `dano_del_causante` solo se llama con `Some` (proyectil.rs:2934 y 3059).
  - En la 4.ª vuelta fallaba porque la prueba llamaba ella a `dano_del_causante`.
  - El daño de la bala sí está comparado: con `p.dano` a la mitad o +1 fallan 8 (`x10`, `x11`).
  - Queda una rama muerta en el juego y una frase de la 4.ª vuelta que ya no vale.

## Notas para tandas futuras (riesgos sin efecto en el veredicto)

- **La explosión a un soldado vivo fuera de la cabeza** ocurre en la partida del port (4_2 en el oráculo; `combate_1_1`,
  `combate_dos_jugadores_1_1`, `piloto_5_1` y `piloto_dos_jugadores_1_1` en las trazas), pero no en los datos del
  nativo. Para quien revise las explosiones (`Explosion_Create`, la pieza de daño).
- **`ATTC_JOINT` no corre nunca:** ningún `cmd` de `Enemy_SetAttachments` en los vectores lleva 0x10000000. Con la
  junta +1 la prueba pasa (`s22`). El «igual» de la función se apoya en las demás órdenes. El CSV no lo dice.
- **La cola de la voz de 5** no se da en los vectores: con `take(4)` pasa (`b02`).
- **En `enemy_alert_step`**:
  - el ojo sin la foto de la pose da lo mismo en las 420 (`a07`);
  - `a` y `b` tienen el mismo alcance y el mismo `fov` en todos los vectores (`a08`, `a14`);
  - nadie da la voz agachado (`a13`; lo cubre la prueba de `sim`);
  - el alcance solo se distingue por debajo de 1777.
- **`obj_probe_move`:** la altura de la sonda (`alto >> 1` frente a `>> 2`) no cambia ningún resultado en las 152.
- **Una bala de un soldado** no aparece en los vectores de daño. Con el tipo de bala enemiga cambiado pasa (`x09`).
- **El perro:** en sus 103 llamadas nunca llega al culatazo (`v03`, `v05`, `g01` pasan; `replay` sin cambios con
  `g01`).
- `d02`, la pieza que no golpea con daño, es del golpe al jugador (T6). `replay` muestra que esa rama corre.

## Muestra del 10 % de T5 (semilla 2026121605)

`Ai_InPlayerSights`, `Enemy_OnTouch`, `Pickup_CreateForEntity`, `V2_StartDive`, `Obj_QuadrantOf`, `Dog_Create`,
`Enemy_OnCollide`, `Enemy_OnDamage` y `Obj_ProbeMove`.

- Todas cuadran con el código citado y con la cobertura:
  - `Ai_InPlayerSights`: 2928 llamadas, 0 antes de diferir;
  - `Enemy_OnTouch`: 5869;
  - `Pickup_CreateForEntity`: 48 antes de diferir en 12 grabaciones;
  - `V2_StartDive`: 0;
  - `Obj_QuadrantOf`: 59;
  - `Dog_Create`: 1;
  - `Enemy_OnCollide`: 14 en 4;
  - `Obj_ProbeMove`: 152.
- `Enemy_OnDamage` lleva M1 y M2.

## Verificación completa (en 7e53ddd, worktree limpio; `verif\resumen.txt` acaba en `FIN2`)

| Paso | Resultado |
|---|---|
| `cargo fmt --all -- --check` | 0 |
| `cargo clippy --workspace --all-targets -- -D warnings` | 0 |
| `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` | 0 |
| `cargo test --release --workspace` (con el disco) | 39 binarios, 549 pruebas, 0 fallos |
| t1 / t2 / t3 / t4 | 23 / 74 / 9 / 74, 0 fallos |
| `t5_m03` (`--test-threads=1`) | 29, 0 fallos; cuentas como las de T5 (AlertStep 420 + 9 por el ojo + 19; Fire 35346 + 4; OnDamage 561; Dog 103; HealthPickup_Init 23) |
| `replay todas` | 20 grabaciones, 0 distintas |
| `replay oraculo` | 29 grabaciones, 0 cambian |
| `tools/nativo`: fmt, clippy, test | 0, 0, 44 pruebas |

`git status` en el worktree, vacío al final.

## Lo que he escrito en `revision\`

- `informes\T5R_4.md`: el informe anterior, renombrado.
- `informes\T5R.md`: este.
- `funciones.csv`: solo `revisada_por` y `revision_excepcion` de las 54 filas T5 que estaban vacías.
  - Las 48 en que solo cambió el número de línea recuperan la revisión que tenían; ya comprobé las líneas.
  - Las 6 de texto nuevo llevan revisión nueva: `Enemy_OnDamage` con M1 y M2, y `Dog_OnDamage` con M1.
  - Copia de antes en `oraculo_moh\t5r5\funciones_antes.csv`.
  - `herramientas\comprobar_funciones.py` da `RESULTADO: OK`.

## Decisiones sin preguntar

- **M1 y M2 son menores:** solo afectan al texto. Lo que el juego hace con el daño de la bala está comparado.
- **La explosión a soldados vivos no rehace la tanda:**
  - el motivo pedido es cierto en todos los datos del nativo;
  - T5 ya lo declara para la fase siguiente;
  - el valor del daño sale de fuera de T5.
- **Las mutaciones que pasan por falta de datos van como notas:** `ATTC_JOINT`, la cola de 5, la sonda, el ojo sin
  foto, el alcance y el `fov` iguales. Ninguna esconde una llamada que el nativo tenga y el juego haga distinto.
