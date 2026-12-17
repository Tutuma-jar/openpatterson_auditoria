# T4 — M04: animación, matrices, poses y texturas animadas (informe)

Sesión T4 de la auditoría de openpatterson_rust frente al nativo del decomp (`tools/nativo`). Base: 336bf24
(cierre de T3). Son las 128 funciones de `anim.c`, `anim_cmd.c`, `matrix.c`, `pose.c` y `tex_anim.c`: 61 V,
54 T y 13 P. Commits 5624fb3 a 5822934, todos locales y sin push.

## Resumen

- **Hay 68 funciones con comparación real contra datos del nativo:**
  - 65 dan «igual» y 3 «arreglado»: `Obj_AngleTo`, `Obj_ApplyAnimMotion` y `Ai_Step`, que reúnen los cuatro
    arreglos.
  - Las otras 60 llevan excepción con su motivo comprobado y contado.
  - Ninguna «igual» queda sin comparar: cada una cita su prueba con el número de llamadas comparadas, o la
    traza de `replay oraculo` con las llamadas del nativo anteriores a la primera diferencia.
- **Cuatro arreglos en el soldado**, cada uno con una prueba de datos del nativo que falla antes del arreglo
  (demostrado en `oraculo_moh\worktrees\t4_f1..t4_f4`):
  1. `Obj_AngleTo` resta en 16.16 antes de pasar a unidades (8a86315). Antes, 62 de sus 254 llamadas daban
     otro ángulo.
  2. El soldado nace con la matriz sin girar (4172efd). `Entity_SpawnPosed` hace `Obj_UpdateMatrix` antes de
     `Obj_PlaceAtEntity`.
  3. El avance del fotograma gira con la matriz del paso anterior (595c152). `Obj_ApplyAnimMotion` usa
     `obj->m`, que se pone al final de cada paso.
  4. El primer paso del programa del soldado se da en el origen (628a349). En el C corre dentro de
     `Entity_SpawnPosed`, antes de colocarlo.
- **Efecto de los arreglos en `replay oraculo`.** La primera diferencia de los soldados se retrasa:
  - en 1_1 pasa del paso 34 al 168;
  - en 2_4, del 1 al 24;
  - en 7_3, del 1 al 146;
  - en 7_1 y 7_2, del 14 y el 13 al 36;
  - en 4_1, del 20 al 42.

  Ninguna grabación la adelanta (c94d501). Las 18 trazas de regresión que cambian con los soldados se
  regeneraron (5822934).
- **Pruebas de M04 con vectores del nativo:** `tools/oraculo/tests/t4_m04.rs`, 69 pruebas. Los vectores salen
  del nativo de 22 niveles. El nativo vuelca ahora también lo que tocan los programas fuera del `Obj`: el
  `RenderObj`, la IA, los programas y la tabla del modelo (5624fb3, `tools/nativo/FORMATO.md`).
- **Una divergencia ampliada:** el ojo de un soldado aún sin dibujar (`docs/divergencias.md`, «La simulación
  coloca con la pose sin mezclar»). La prueba `ai_can_see` demuestra que esa divergencia es la única causa de
  sus 10 llamadas distintas de 1260.

