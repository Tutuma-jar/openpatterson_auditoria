## Cómo se demostró que fallan antes

### Esta entrega: quitando cada arreglo en HEAD

El script `oraculo_moh\t4b\antes.sh` crea un worktree en HEAD por arreglo (`oraculo_moh\worktrees\t4b_e1` y
`t4b_e2`) y le quita ese arreglo con `t4b\quitar.py`:
- e1 devuelve el perro de `al_nacer` a como estaba (en el origen, con la identidad);
- e2 quita la condición de vivo de `por_tipo`.

Allí corre `personaje_al_nacer`, `anim_cmd_get_quadrant` y `replay todas`. Los logs están en
`oraculo_moh\t4b\antes\`:

```
e1 (sin el perro de 8b360af): personaje_al_nacer FAILED, 46 comparadas; la distinta:
     1_3 llamada 16 (paso 224): Perro: nativo pos [47579136, 81199104, 397017088] rot [0, 40960000, 0]
     m [[2353, 0, 3352], [0, 4096, 0], [-3352, 0, 2353]]; port pos [0, 0, 0] rot [0, 0, 0] m identidad
     anim_cmd_get_quadrant ok (26)
     replay todas: 2 distintas (escalera_1_3_0 desde el paso 47, piloto_1_3 desde el 753)
e2 (sin el vivo de 813f7e3): anim_cmd_get_quadrant FAILED, 25 comparadas; la distinta:
     1_3 llamada 12 (paso 1520): vars[2], vars[3]: port 3, 108855296; nativo 0, 0
     personaje_al_nacer ok (47)
     replay todas: 3 distintas (piloto_1_1 desde el 3172, piloto_1_3 desde el 4356, piloto_5_1 desde el 2489)
HEAD (84bde77): las dos pasan (47 y 26 comparadas)
```

- **Las trazas que cambian** se explican así, una por arreglo, como dice el commit 84bde77.
- **Lo que no prueban.** `anim_cmd_find_scene_point` y `anim_cmd_send_msg_self` no tienen arreglo. Son
  comparaciones nuevas que dan «igual».
- **Un tropiezo.** La primera corrida de HEAD en `antes.sh` compartía `CARGO_TARGET_DIR` con los worktrees y
  reutilizó lo compilado de e2, así que falló como él. Repetida en el repo con su `target`, pasa. Es el
  `head.log` que queda.

### La primera entrega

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

En HEAD pasan las cuatro. T4R lo repitió quitando cada arreglo por separado en 5822934 (`T4R.md`).

