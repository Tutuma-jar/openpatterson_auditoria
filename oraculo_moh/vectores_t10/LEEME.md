# vectores_t10

Datos del nativo para `tools/oraculo/tests/t10_shell.rs` (tanda T10, la shell). Una carpeta por corrida de
`nativo_shell` (las de `grabaciones/oraculo/shell_*` del repo, con el nombre de trabajo de `t10/`): su
`entrada.txt`, su `vuelta.txt` si arranca como al volver de un nivel y `vectores/<función>.txt` (las funciones de
`t10/lista_v.txt`, hasta 4000 llamadas distintas de cada una). `t10.txt` marca la carpeta como la de T10.

Se hacen con `vectores.sh` (copia de `t10/vectores.sh`) tras compilar el nativo
(`cargo build --release` en `tools/nativo`, `CARGO_TARGET_DIR=oraculo_moh/target`).

Corridas: s11b = shell_1_1, t1 = shell_opciones, t2 = shell_guerra, t3 = shell_titulo, v1 = shell_vuelta_continuar,
v2 = repetir, v3 = pregunta, v4 = incompleto, v5 = abandono, v6 = 1_3, v7 = 8_2, v8 = medalla, v9 = campana,
v10 = registro, v11 = guardar.
