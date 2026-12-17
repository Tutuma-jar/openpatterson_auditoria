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

## Cómo se demostró que fallan antes

El script `oraculo_moh\t4\antes.sh` crea un worktree por arreglo en `oraculo_moh\worktrees\t4_f1..t4_f4`. Cada
uno está en el commit anterior a su arreglo, con el `t4_m04.rs` final copiado. Allí corre `obj_angle_to` y las
tres pruebas `soldado_*`. Salida en `oraculo_moh\t4\antes.log`:

```
f1 (base 142ff46, antes de 8a86315): obj_angle_to FAILED (192 comparadas, el resto distinto);
                                     las tres soldado_* FAILED
f2 (base 8a86315, antes de 4172efd): obj_angle_to ok; las tres soldado_* FAILED
                                     (1_1 rot.y desde el paso 34; 3_2 pos.z desde el 1; 3_2 rot.y desde el 1)
f3 (base 4172efd, antes de 595c152): ..._antes_de_colocarlo ok; ..._matriz_del_paso_anterior FAILED
                                     (3_2 pos.z paso 1); ..._en_el_origen FAILED
f4 (base 595c152, antes de 628a349): las tres primeras ok; soldado_da_su_primer_paso_en_el_origen FAILED
                                     (3_2 rot.y paso 1: nativo −122617856, port 121634816)
```

En HEAD pasan las cuatro.

## Commits, en orden

1. 5624fb3 `nativo: Vectores de las funciones de animación (M04)`. El nativo vuelca lo que tocan los
   programas fuera del `Obj` (`render.`, `ai.`, `chan[j].anim.`, triggers, `def.`) y abrevia las listas
   largas de `mem`. `FORMATO.md` lo documenta y `vectores.rs` lo lee.
2. 142ff46 `sim: Lo que miran las pruebas de M04`. Hace públicos `Sig`, `orden`, `Cuerpo::tamano`,
   `centro_de`, `Postura`, `postura` y `mezcla`, sin cambiar lo que hacen.
3. 8a86315 `sim: Obj_AngleTo resta en 16.16 antes de pasar a unidades`.
4. 4172efd `sim: El soldado nace con la matriz sin girar`.
5. 595c152 `sim: El avance del fotograma gira con la matriz del paso anterior`.
6. 628a349 `sim: El primer paso del programa del soldado, en el origen`.
7. 15bdada `oraculo: Pruebas de M04 con vectores del nativo`.
8. c94d501 `replay: Trazas del oráculo con los soldados de M04` (los 14 `.estado` que cambian).
9. da3a053 `sim: Ver, buscar un punto y colocar el cañón, a la vista de las pruebas`. Saca a funciones
   públicas `desde_el_ojo`, `buscar_punto` y `vertice_en_el_mundo`, sin cambiar lo que hacen.
10. 657a2b4 `oraculo: Pruebas de M04 de ver, puntos de la escena y acoples`. Incluye la divergencia ampliada.
11. 5822934 `replay: Trazas de regresión con los soldados de M04`. 18 de las 20 trazas de `grabaciones/` cambian
    por los soldados. En el paso en que se separan, el jugador es igual en las 18.

