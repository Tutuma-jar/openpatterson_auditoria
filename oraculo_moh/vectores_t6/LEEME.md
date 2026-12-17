# Vectores de T6 (M05: guiones, mensajes, volúmenes, carga de la escena y objetos del escenario)

Los lee `tools/oraculo/tests/t6_m05.rs` con `ORACULO_VECTORES` apuntando aquí (y `OPENPATTERSON_DISC`); sin la
variable, las pruebas se saltan con un aviso. Una carpeta por grabación de `grabaciones/oraculo` (`1_1` … `9_4`,
`apuntar_1_1`, `apuntar_stick_1_1`, `apuntar_level2p_12_1`, `arma_fija_9_4`, `lanzar_stick_1_1`,
`level2p_12_1`, y `arma_cabeceo_9_4` solo con `FixedGun_Update.txt`) con un `.txt` por función, en el formato de
`tools/nativo/FORMATO.md`. Las pruebas de la carga (`tools/oraculo/tests/t6_carga.rs`) leen otra carpeta,
`oraculo_moh\vectores_t6c`.

## De dónde salen (cada corrida sobrescribe las funciones de su lista)

1. `oraculo_moh\t6\todas.sh`: las 172 funciones de T6 (`t6\lista.txt`) con `--vectores-max 60`, de las 28
   grabaciones. De aquí salen la cobertura (`t6\cobertura.py`, `t6\cobertura.txt`), las llamadas antes de la
   primera diferencia (`t6\antes_de_diferir.py`, `t6\antes_de_diferir.txt`) y las que caen antes del corte de las
   pruebas de los guiones (`t6\comparadas.py`, `t6\comparadas.txt`), con los registros de llamadas por paso de
   cada corrida (`t6\w_*\*.llamadas.txt`).
2. `oraculo_moh\t6b\todas.sh`: 30 funciones (`t6b\lista.txt`: `Script_Run`, los volúmenes, las etiquetas, los
   objetivos, los colores animados, la aparición de entidades, …) con `--vectores-max 200000
   --vectores-repetidas 1`: todas sus llamadas, también las repetidas.
3. Derivados del nativo, para las pruebas de los guiones: `entidades.txt` (`t6\entidades.py`: el índice de cada
   entidad y su dirección, para pasar los punteros a índices) y `estado_guiones.txt` (`t6\estado_guiones.py`: los
   campos del estado de los guiones de la traza del nativo, `@ paso` y `campo=valor`).
4. `arma_cabeceo_9_4\FixedGun_Update.txt`: de `grabaciones/oraculo/arma_cabeceo_9_4.opgrab` (hecha con
   `oraculo_moh\t6\cabeceo`) con la lista `t6\lista_cabeceo.txt` (solo `FixedGun_Update`: sus 269 llamadas).

`vectores_t6c` sale de `oraculo_moh\t6c\todas.sh`: las 17 funciones de la carga (`t6c\lista.txt`) con
`--vectores-max 5000 --vectores-mem 100000` (de cada llamada, todo lo que escribe en la memoria: lo que reubica).
El informe de esas pruebas está en `oraculo_moh\t6\informe_carga.md`.

El nativo es `oraculo_moh\target\i686-pc-windows-msvc\release\nativo_level.exe` del commit de cada corrida
(`ORACULO_TARGET`). Nada de esto va al repo: son datos del disco.
