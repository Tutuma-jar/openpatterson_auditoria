## Qué probar jugando

1. **1_1, el primer soldado que aparece** (en la grabación, hacia el paso 33, poco más de un segundo de partida).
   - Al aparecer debe girarse hacia ti por el lado corto.
   - Antes del arreglo de la matriz, el port lo giraba al revés en su primer paso (rot.y con el signo
     cambiado).
2. **3_2, los soldados del principio.** Su primer gesto al aparecer (hacia dónde miran y el primer paso que
   dan) debe coincidir con el original. En el C, ese primer paso del programa se decide en el origen, antes de
   colocarlo.
3. **Soldados que andan y giran a la vez** (1_1, 2_4, 7_1, 7_2).
   - Al girar mientras andan, el paso de ese fotograma aún va en la dirección de antes.
   - Debe notarse como una curva un poco más abierta que antes.
   - No deben atravesar esquinas ni quedarse temblando junto a una pared.
4. **Soldados que te buscan con el ángulo** (1_3, 3_4, cualquier soldado que te ve de lado).
   - Deben girarse hacia ti sin quedarse a un grado de distancia ni dar un pequeño vaivén al encararte.
   - Es el arreglo de `Obj_AngleTo`.
5. **Soldados fuera de la vista** (5_1 y 7_1, soldados que aparecen detrás de una pared sin que los mires).
   - En el original, uno que aún no se ha dibujado nunca ve desde los pies. Aquí ve desde la cabeza: es la
     divergencia ampliada.
   - Basta con mirar que no te descubran en sitios absurdos.
6. **Disparos de los soldados** (cualquier nivel con soldados de fusil). Las balas salen de la boca del arma
   que llevan en la mano, no del pecho. `Attachment_VertWorldPos` es igual al nativo en sus 387 llamadas.
7. **Soldados que corren a cubrirse** (4_2, 4_3, 5_3 y 9_2, con puntos de escena). Deben ir al punto de
   cobertura más cercano de cara a ti. `Ai_FindScenePoint` es igual; lo que hacen después aún no se ha
   comparado.
8. **1_3, el perro** (aparece hacia el paso 224, unos 7 s de partida).
   - Al aparecer debe arrancar mirando y andando hacia donde mira su entidad, no hacia el norte del mundo.
   - No debe dar un primer paso torcido.
   - Es E1: el perro nace ya colocado y con la matriz de su entidad.
9. **Morir con soldados cerca** (1_3 o cualquier nivel; mejor uno en que el soldado esté de lado o detrás).
   - Con el jugador muerto, los soldados que preguntan por su cuadrante (`AnimCmd_GetQuadrant`) reciben 0 y 0,
     como en el original, en vez de seguir encarándose al cuerpo.
   - Mirar en la cámara de la muerte que no se queden girando hacia ti ni hagan un gesto de «detrás» que en el
     original no hacen.
10. **`arma_fija_9_4`, el primer soldado que se ve** (hacia el paso 90, unos 3 s). En el original a
    veces se gira y da un paso, y a veces espera: lo decide el azar, así que en el port puede hacer lo otro. No
    es un fallo.

