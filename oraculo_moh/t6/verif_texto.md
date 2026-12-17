Corrida entera sobre el árbol del repo en 093c5c7, limpio antes y después (`oraculo_moh\t6\verif\verif.sh`; logs
y `resumen.txt` en esa carpeta). Todo da 0:

| Paso | Resultado |
|---|---|
| `cargo fmt --all -- --check` | 0 |
| `cargo clippy --workspace --all-targets -- -D warnings` | 0 |
| `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` | 0 |
| `cargo test --release --workspace` con `OPENPATTERSON_DISC` | 576 pasan, 0 fallan, 1 ignorada |
| `replay todas` (disco y `grabaciones`) | 20 grabaciones, 0 distintas |
| `replay oraculo` | 30 frente al nativo: ninguna cambia respecto a su `.estado` |
| `t1_m13` con `vectores_t1` | 23 pasan |
| `t2_m02` con `vectores_t2` | 74 pasan |
| `t3_m01` con `vectores_t3` | 9 pasan |
| `t4_m04` con `vectores_t4` | 74 pasan |
| `t5_m03` con `vectores_t5` (con `enemy_set_range_vars` agachado) | 29 pasan |
| `t6_m05` con `vectores_t6` | 10 pasan |
| `t6_carga` con `vectores_t6c` | 17 pasan |
| nativo: `cargo fmt --check`, `clippy --all-targets -D warnings` y `test --release` | 0, 0 y 45 pasan |

- **Cifras de las pruebas de T6, en el log.**
  - Pruebas de vectores: `Entity_ShareTag` 11328, `Trigger_Contains` 79718, `Trigger_InCylinder` 66022,
    `Trigger_InBox` 13696, `Scene_UpdateAnimColors` 47480, `Objective_Add` 123, `Scene_Update` 28 y
    `FixedGun_Update` (cabeceo) 39.
  - Guiones: 3218 sucesos directos y 129 de la cola dentro de los cortes; en el estado, 4258 campos y 4600 valores.
  - La carga: las cifras de cada prueba de `t6_carga.log`.
- **Otras comprobaciones:**
  - `revision\herramientas\comprobar_funciones.py`: `RESULTADO: OK`.
  - Mis filas: 172 de T6 con `ejecucion` relleno. Las de T5 de la nota 6 son las únicas otras que cambian.
    `revisada_por` y `revision_excepcion` no cambian en ninguna fila (comparado con la copia de antes,
    `t6\funciones.antes_nota6.csv`).
  - `git status` limpio; ningún worktree `t6_*`.
- **Worktrees que no son míos, sin tocar:**
  - en `oraculo_moh\worktrees`: `t3_e5`, `t3_rehacer`, `t3_sin_dano`, `t3_sin_vista`, `t3_sin_zoom`, `t4_f1` a
    `t4_f4`, `t4b_e1`, `t4b_e2` y `t4c_e3`;
  - `build_head`, en el scratchpad de otra sesión.
