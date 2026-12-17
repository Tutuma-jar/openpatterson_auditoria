# vectores_t9: los datos del nativo de LEVEL2P para T9

Corridas de `nativo_level2p` (el nativo propio, `tools/nativo`) que lee `tools/oraculo/tests/t9_level2p.rs` con
`ORACULO_VECTORES` apuntando aquí. La marca `t9.txt` dice que la carpeta es esta.

Cada carpeta es una grabación del port (`<g>/<g>.opgrab`) y lo que el nativo dejó al correrla
(`oraculo nativo <imagen> <g>.opgrab <carpeta> --vectores LISTA …`):

- `level2p_12_1`, `apuntar_level2p_12_1`: las dos grabaciones de LEVEL2P de `grabaciones/oraculo`.
- `azar_12_1` … `azar_12_7`: los dos jugadores con mandos al azar, una por escenario (lista `t9/lista_a.txt`).
- `pot_12_*`: partidas con el truco de soltar potenciadores (`--trucos 0x1`, `CHEAT_DROPS`) para que se cojan
  (lista `t9/lista_c.txt`).
- `dig_12_1` … `dig_12_6`: partidas en las que los dos jugadores se buscan y se disparan, hechas con el nativo en el
  bucle (`t9/piloto_lucha.py`). Llevan `jugadores.txt` (los dos jugadores al final de cada paso, de la traza del
  nativo: `t9/jugadores.py`) y `acuerdo.txt`: el paso hasta el que el port tiene que dar lo mismo y por qué para ahí.

`vectores/<Función>.txt` son las llamadas de cada función de la lista, con sus argumentos, lo que apuntan antes y
después y la memoria que cambia; `<g>.llamadas.txt`, cuántas veces se llamó cada función en cada paso (el recuento de
`ejecucion` de funciones.csv sale de ahí: `t9/recuento.py`).

Nada de esto va al repo: son datos del disco y del nativo.
