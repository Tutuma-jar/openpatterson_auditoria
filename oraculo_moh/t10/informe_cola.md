
## Commits (en `main`, en orden, sin push)

1. `c76b137` nativo: Saca los vectores aunque el programa no tenga ObjDef ni RenderObj
2. `ee65cd5` nativo: Copia el cuerpo de cada VAB a la RAM de sonido como SsVabTransBody
3. `2be7787` nativo: Arranca la shell como al volver de un nivel y vuelca su progreso
4. `2fa3ea6` oraculo: Compara el progreso de la shell y la arranca tras un nivel
5. `8036f68` oraculo: Compara con el nativo las cuentas sueltas de la shell (T10)

Cada commit pasa por sí solo (worktree aparte, modelo `traspaso/t9r/commits.sh`; guion en
`oraculo_moh\t10\commits.sh`, registros en `oraculo_moh\t10\commits\`): `cargo fmt --check`, `clippy -D warnings`
(perfil `pruebas`), las pruebas de `oraculo` (lib, bins, `grabaciones`), `t10_shell` donde existe, `replay oraculo`
(0 cambian respecto a su `.estado`) y, en `tools/nativo`, `fmt --check`, `clippy -D warnings` y `build --release`: todo
0 en los 5, sin dejar cambios en el árbol.

## Verificación (HEAD `8036f68`, árbol limpio)

`tools/oraculo/verificar.sh` (perfil `pruebas`, solo, sin otras compilaciones a la vez), registros en
`oraculo_moh\t10\verif\`; todas las órdenes salen con 0:

| orden | resultado |
|---|---|
| `cargo fmt --all -- --check` | 0 |
| `cargo clippy --workspace --all-targets -- -D warnings` | 0 |
| `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings` | 0 |
| pruebas del espacio (`test.log`) | 326 pasan, 0 fallan |
| `oraculo` lib, bins y `grabaciones` | 21 pasan, 0 fallan |
| t1_m13 / t2_m02 / t3_m01 / t4_m04 / t5_m03 | 23 / 74 / 9 / 74 / 29 pasan, 0 fallan |
| t6_m05 / t6_carga / t7_m06 / t8_m07 (t8) / t8_m07 (t8e) | 10 / 17 / 29 / 18 / 18 pasan, 0 fallan |
| t9_level2p / t9_jugador / t9_partida / t9_recogibles | 18 / 21 / 34 / 37 pasan, 0 fallan |
| **t10_shell** (`vectores_t10`) | **7 pasan, 0 fallan** |
| `replay todas` | 20 grabaciones, 0 distintas |
| `replay oraculo` | 44 grabaciones frente al nativo: 12 iguales, 0 cambian respecto a su `.estado` |
| `comprobar_funciones.py` | RESULTADO: OK |

`tools/nativo` (`CARGO_TARGET_DIR=oraculo_moh\target`, `OPENPATTERSON_DECOMP`, `OPENPATTERSON_DISC`):
`cargo fmt --check` 0, `cargo clippy -- -D warnings` 0, `cargo test --release` 45 pasan, 0 fallan (9 binarios).

En `funciones.csv` solo cambian las 463 filas T10 (columnas `ejecucion`, `resultado`, `prueba`, `commit`,
`excepcion`); `revisada_por` y `revision_excepcion` sin tocar.

## Decisiones tomadas sin preguntar

- **Arreglar el nativo y no el port** en la voz del título: el C (`title_menu.c:204`, `sound.c:189-210`) da la razón
  al port; el fallo era del modelo de libsnd.
- **El progreso entra en el volcado de la shell campo a campo, y los arrays grandes como FNV-1a** (`totales`,
  `misiones`, `opciones`): basta para ver si difieren y mantiene la línea corta; el orden de los bytes está en
  `FORMATO.md` y en `oraculo::shell::progreso_port`.
- **Las grabaciones `.nativo` de la shell van filtradas y sin repetir** (un fotograma igual al anterior no se escribe;
  cabecera `# repetidas: …`; el último siempre): pasan de ~1,4 MB a 6-38 KB.
- **La clave `con_nombre` de `--vuelta`** (`g_PlayerNamed`) solo la usa el nativo: sin ella el nativo pide el nombre
  antes de guardar (`m_pname`, pantalla que falta en el port, declarada) y `shell_vuelta_guardar` no compararía
  guardar. El port la ignora (siempre «noname»). `guardado` (`g_SaveDone`) se rechaza en el port porque no lo tiene.
- **Las V de progreso se dan por `igual` por la traza** y no con un vector por función: sus efectos son exactamente
  los campos de progreso del volcado, comparados en las 11 corridas de vuelta; un vector repetiría lo mismo.
- **`StrCmpNoCase`**: el port no tiene una función única; la prueba compara, en cada llamadora del nativo, que la
  comparación que usa el port (`eq_ignore_ascii_case` en `Rsc::find`, `==` en las búsquedas de pantallas y
  elementos) decide lo mismo en las 60000 llamadas.
- **`File_MakePath`**: se compara que la ruta del nativo y el nombre del port llegan al mismo archivo del disco
  (mismo LBA), no el texto (el port no lleva el prefijo `cdrom:\` ni `;1`).
- **Cobertura «primera en el paso N»**: el paso del nativo (`--pasos`), como en T9.

## Riesgos y dudas abiertas

- **Lo que se ve de la shell no está comparado** (P y las `*_Show*`): un fallo de posición, color o texto pasaría.
  Haría falta un comparador P de la shell (primitivas de `Menu_DrawItems` frente a `dibujo.rs`).
- **Los vídeos**: el nativo no decodifica STR, así que la lectura, la sincronía con el audio XA y la salida con
  botón (`Movie_PollSkip`) no tienen comparación.
- **La tarjeta**: sin modelo de tarjeta en el nativo, guardar y cargar solo se comparan hasta el aviso de que no
  hay tarjeta.
- **El cambio del modelo de libsnd afecta a todo programa que use `shell_sdk.rs`**: solo `nativo_shell`. Las voces
  ahora acaban; las grabaciones de la shell se regeneraron con él (`shell_1_1.nativo` incluida) y siguen iguales.

## Lo que la siguiente fase necesita saber

- **Datos** (fuera del repo): `oraculo_moh\vectores_t10\` (56 MB, `LEEME.md`, `vectores.sh`, marca `t10.txt`); las
  corridas de trabajo y sus coberturas en `oraculo_moh\t10\<s11b|t1|t2|t3|v1…v11>\` (`entrada.txt`, `vuelta.txt`,
  `cobertura.txt`, `volcado`, `comparacion`); `correr.sh` (nativo + oráculo de una carpeta), `gen.py` (generador de
  entradas: números = fotogramas quietos, letras U D L R X T S = 4 fotogramas pulsado + 40 quietos),
  `clasificar.py` (rellena las filas T10 del CSV), `tabla.py` (la tabla de este informe), `commits.sh`.
- **Órdenes**: `nativo_shell --pasos N --entrada X.entrada [--vuelta X.vuelta] --volcado v.txt [--cobertura c.tsv]
  [--vectores lista.txt --vectores-dir D --vectores-max 4000]`; `oraculo filtrar-shell v.txt X.nativo`;
  `oraculo shell <cue> X.nativo [X.vuelta]` (imprime cada fotograma distinto); `replay oraculo <cue>`.
  `ORACULO_VECTORES=<oraculo_moh>\vectores_t10 cargo test --profile pruebas -p oraculo --test t10_shell`.
- **Formatos**: `tools/nativo/FORMATO.md` «Volcado» (campos de la shell, cuándo se escribe la línea, claves de
  `--vuelta`); `grabaciones/oraculo/README.md` («La shell»: qué cubre cada `shell_*` y cómo regenerarla).
- **Para T10R**: las 3 grabaciones con diferencias (`shell_opciones`, `shell_guerra`, `shell_vuelta_guardar`) lo
  son por divergencias declaradas; su `.estado` dice el primer fotograma y campo. Para repetir que el arreglo del
  nativo es necesario: con `ee65cd5` revertido, `shell_titulo` vuelve a diferir (el informe de la misión).
