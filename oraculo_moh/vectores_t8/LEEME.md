# vectores_t8

Datos del nativo para `tools/oraculo/tests/t8_m07.rs` (con `ORACULO_VECTORES` apuntando aquí). Una carpeta por
grabación de `grabaciones/oraculo` (29) y cuatro más de muertes agachado (`agachado_*`, abajo).

- `<función>.txt`: vectores de `oraculo nativo … --vectores` (lista en `t8/lista_a.txt` y `t8/lista_b.txt`; guiones
  `t8/todas_a.sh` y `t8/todas_b.sh`), sacados con el nativo de la base 7adf8a5 (sin cambios en `tools/nativo`). Los de
  muchas llamadas guardan solo las primeras de cada corrida.
- `camara.txt`: el objeto cámara (`onUpdate = Camera_Update`) al final de cada paso, de la traza del nativo
  (`t8/camara.py`).
- `jugador.txt`: el cabeceo, las banderas, el arma, la altura (`obj.height`), la posición, la guiñada y el estado del jugador al final de cada paso
  (`t8/jugador.py`). Los pasos que faltan en la traza faltan aquí.
- `Camera_PoseModel.txt`: en las 13 carpetas con muertes (nivel_1_3, 4_1, 4_3, 5_1, 5_3, 5_4, 7_1, 7_2, 9_2 y las
  cuatro `agachado_*`), entero (hasta 30000 llamadas; `t8b/correr_pose.sh`, `t8b/lista_pose.txt`), para seguir la pose
  de cada dibujo.
- `agachado_*`: grabaciones de `t8b/` hechas desde las de `grabaciones/oraculo` con `t8b/agachar` (mantiene AGACHARSE en
  el jugador 0 desde un paso): `agachado_1_3` (desde nivel_1_3, paso 1300; muere agachado en el 1527),
  `agachado_b_1_3` (paso 1400; muere en el 1493), `agachado_5_3` (desde el paso 0; muere agachado en el 469 y de pie,
  por una explosión, en el 1457) y `agachado_9_2` (paso 200; muere agachado en el 301 y otra vez en el 1052). Vectores
  (`t8b/correr.sh`, listas de `t8/`), `camara.txt` y `jugador.txt` como las demás (`t8b/camara.py`, `t8b/jugador.py`).

Con otra carpeta en `ORACULO_VECTORES` (sin `camara.txt`) las pruebas de T8 no encuentran nada y no exigen mínimos.
