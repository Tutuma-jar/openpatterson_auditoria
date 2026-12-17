Corrida entera sobre el árbol del repo en 093c5c7, limpio antes y después (`oraculo_moh\t6\verif2\verif.sh`, el
mismo guion de la primera vuelta; logs y `resumen.txt` en esa carpeta):

| Paso | Resultado |
|---|---|
| `cargo fmt --all -- --check` | 0 |
| `cargo clippy --workspace --all-targets -- -D warnings` | 0 |
| `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` | 0 |
| `cargo test --release --workspace` con `OPENPATTERSON_DISC` | 576 pasan, 0 fallan, 1 ignorada |
| `replay todas` (disco y `grabaciones`) | 20 grabaciones, 0 distintas |
| `replay oraculo` | 30 frente al nativo: ninguna cambia respecto a su `.estado` |
| `t1_m13`, `t2_m02`, `t3_m01` | 23, 74 y 9 pasan |
| `t4_m04` con `vectores_t4` | en la corrida, 1 fallo por falta de memoria; repetida sola, 74 pasan |
| `t5_m03`, `t6_m05`, `t6_carga` | 29, 10 y 17 pasan |
| nativo: `cargo fmt --check`, `clippy --all-targets -D warnings` y `test --release` | 0, 0 y 45 pasan |

- **El fallo de `t4_m04` en la corrida no fue una comparación.** `anim_cmd_set_trigger_alt` no pudo leer
  `vectores_t4\9_4\AnimCmd_SetTriggerAlt.txt`: `out of memory`, con otras sesiones usando la máquina.
- **Repetida sola** con el disco y los vectores (`verif2\t4_m04_repetida.log`), da 74 pasan en 184 s. Una primera
  repetición sin `OPENPATTERSON_DISC` se saltó todas las pruebas en 0,01 s; esa no cuenta, y la rehice con el
  disco.
- **`comprobar_funciones.py`:** `RESULTADO: OK`.
- **Estado final:** `git status` limpio y ningún worktree `t6_*`. El `t6_rehaz` de la mutación de `LoadScene` se
  quitó.
- **Worktrees que no son míos, sin tocar:** los mismos de la primera vuelta.
