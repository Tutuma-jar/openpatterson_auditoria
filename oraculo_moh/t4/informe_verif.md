## Verificación

Hecha en 5822934 limpio, con `OPENPATTERSON_DISC`, `CARGO_BUILD_JOBS=2` y, para el nativo, `OPENPATTERSON_DECOMP`.
Usé el script `oraculo_moh\t4\verif2.sh`, el de T3 más las pruebas T4. Los logs están en `oraculo_moh\t4\verif2\`.

```
cargo fmt --all -- --check                                               OK
cargo clippy --workspace --all-targets -- -D warnings                    OK
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings  OK
cargo test --release --workspace --no-fail-fast                          OK: 38 binarias, 511 pruebas, 0 fallos
pruebas T4 (ORACULO_VECTORES=oraculo_moh\vectores_t4)                  OK: 69 passed
pruebas T3 (vectores_t3)                                                 OK: 9 passed
pruebas T2 (vectores_t2)                                                 OK: 74 passed
pruebas T1 (vectores_t1)                                                 OK: 23 passed
replay todas                                                             20 grabaciones, 0 distintas
replay oraculo                                                           29 grabaciones frente al nativo: 0 iguales, 0 cambian respecto a su .estado
tools/nativo: cargo fmt --check                                          OK
tools/nativo: cargo clippy -- -D warnings                                OK
tools/nativo: cargo test --release (CARGO_TARGET_DIR=oraculo_moh\target) OK: 7+7+7+15+2+1+1+4 pasan
```

`herramientas\comprobar_funciones.py`: `RESULTADO: OK`.

- **Una primera verificación, en 657a2b4, falló** en `grabaciones_de_regresion` y en `replay todas` (18 de 20
  distintas). Faltaban las trazas de regresión con los soldados nuevos. Las regeneré (5822934) y repetí la
  verificación entera.
- **Los dos commits de refactor no cambian nada.** `replay oraculo` da 0 cambios respecto a los `.estado`
  escritos antes de ellos (c94d501).
- **«0 iguales» en el oráculo es lo de siempre.** El azar del port y el del nativo son distintos desde el paso 1
  (divergencia «Dos generadores aleatorios»).

