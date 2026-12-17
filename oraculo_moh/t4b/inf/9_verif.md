## Verificación

Hecha en 84bde77 limpio, con `OPENPATTERSON_DISC`, `CARGO_BUILD_JOBS=2` y, para el nativo, `OPENPATTERSON_DECOMP`.
Usé el script `oraculo_moh\t4b\verif.sh` (el de la primera entrega). Los logs están en `oraculo_moh\t4b\verif\`.

```
cargo fmt --all -- --check                                               OK
cargo clippy --workspace --all-targets -- -D warnings                    OK
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings  OK
cargo test --release --workspace --no-fail-fast                          OK: 38 binarias, 515 pruebas, 0 fallos
pruebas T4 (ORACULO_VECTORES=oraculo_moh\vectores_t4)                  OK: 73 passed
pruebas T3 (vectores_t3)                                                 OK: 9 passed
pruebas T2 (vectores_t2)                                                 OK: 74 passed
pruebas T1 (vectores_t1)                                                 OK: 23 passed
replay todas                                                             20 grabaciones, 0 distintas
replay oraculo                                                           29 grabaciones frente al nativo: 0 iguales, 0 cambian respecto a su .estado
tools/nativo: cargo fmt --check                                          OK
tools/nativo: cargo clippy -- -D warnings                                OK
tools/nativo: cargo test --release (CARGO_TARGET_DIR=oraculo_moh\target) OK: 7+7+7+15+2+1+1+4 pasan
```

- `herramientas\comprobar_funciones.py`: `RESULTADO: OK`.
- **En el CSV** solo cambian las 7 filas T4 que toca esta entrega: `Obj_ApplyAnimMotion`, `Ai_Step`,
  `Ai_FindScenePoint`, `AnimCmd_GetQuadrant`, `AnimCmd_FindScenePoint`, `AnimCmd_SendMsgSelf` y `Ai_GoToPoint` (la
  errata). Cambian sus columnas propias, y `revisada_por` y `revision_excepcion` quedan vacías. Lo comprobé frente
  a la copia de antes (`oraculo_moh\t4b\funciones.antes_t4b.csv`).
- **Pruebas:** T4 tiene 4 pruebas más que en la primera entrega (69 → 73) y el workspace también (511 → 515).
- **«0 iguales» en el oráculo es lo de siempre.** El azar del port y el del nativo son distintos desde el paso 1.

