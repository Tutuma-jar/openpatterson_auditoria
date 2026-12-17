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
12. 8b360af `sim: El perro nace colocado y con la matriz de su entidad` (E1).
13. 2b6d4b4 `sim: Las órdenes del personaje, a la vista de las pruebas`. Añade `orden_del_personaje` y `Quien`,
    sin cambiar lo que hace el juego.
14. 813f7e3 `sim: Obj_FindByType no da el jugador muerto`.
15. 20ed6ef `oraculo: Pruebas de M04 del nacimiento y de las órdenes con el mundo`: `personaje_al_nacer`,
    `anim_cmd_get_quadrant`, `anim_cmd_find_scene_point` y `anim_cmd_send_msg_self`. Incluye el texto nuevo de la
    divergencia del ojo sin dibujar.
16. 84bde77 `replay: Trazas con el perro y el jugador muerto de M04`: los `.estado` de 1_3 y 4_3 y 4 trazas de
    regresión.

El mensaje de 8a86315 dice «el ángulo salía 1 o 2 distinto en 192 de 254 llamadas», y fueron 62 distintas y 192
iguales (errata que vio T4R). No reescribo el commit; las cifras buenas están en este informe y en el CSV.

