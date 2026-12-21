VEREDICTO: SE REHACE

# T9R (sexta revisión): T9 rehecha por quinta vez (M08 y M09, LEVEL2P)

**Hay 3 errores, E1 a E3.** Los tres errores de la quinta revisión (`T9R_5.md`) están corregidos de verdad:
- pps, ppn y pwe fallan con datos del nativo, y también 9 de mis 10 mutaciones nuevas de E1-E3. La décima vive porque
  su rama no sale en el nativo.
- DamageDown y Air tienen vectores comparados.

Además, todo esto está bien:
- la verificación completa a 08f82f8 pasa;
- los 8 commits de la muestra están sanos por sí solos;
- la explicación de `t9_partida` antes de ae603ac se sostiene;
- el arreglo del locutor (ae603ac) sigue al decomp, y su prueba falla con el código de antes.

Lo que falla es la tabla de mutaciones, que es lo que vale de esta ronda. He repetido las 78 que da por vivas con
**todas** las pruebas de T9 y las de `sim`:

- **E1: partes de funciones «igual» que corren, tienen datos y no se comparan (11 mutaciones).** De las 16 vivas que T9
  da por «corre, pero la prueba no compara lo que cambia», 11 tienen el dato en los vectores o en las trazas del
  nativo. Su fila sigue en «igual» o «arreglado», solo con una nota «Sin comparar».
  - Es la misma clase de error que E3 de la quinta revisión (una parte de `Powerups_Update`, con datos y sin comparar) y
    que E1 de la cuarta.
  - Las funciones: `Projectile_Create`, `PlayerBody_UpdateDead`, `Player_NewLife`, `Player_Respawn`,
    `Player_UpdateDead`, `ObjDef_InitFromTSP`, `PlayerAxisWithFlag`, `Player_Fire`, `Player_HolsterWeapon`,
    `Player_ThrowGrenade` y `Player_Update`.
- **E2: ramas dadas por «no corre» que sí corren (9 mutaciones de la tabla y 2 mías).** 9 vivas que T9 da por «la rama
  no corre en ningún dato del nativo» sí corren, y su dato está en `vectores_t9`. En el CSV ni siquiera llevan nota. Mis
  r6s3 y r6s4 (la salida de la mira en `Player_SelectWeapon`) viven igual, con el dato en `vectores_t9`.
  - En `Player_Update`: el retroceso, los potenciadores al final del paso, el empujón (de pie y agachado) y el zum.
  - El zum de `Player_UpdateAim`, PVAR_EMPTY de `Player_SelectWeapon`, los muertos que no chocan y el tope del empujón
    de `Player_OnTouch`, y la rama a > b de `inl_MinOf`.
- **E3: `Player_DrawScope` no es «sin ejecutar».** Corre 98 veces en `t9b\modos` (modos_12_2 y modos_12_3, con la mira
  telescópica). T9 dice haber cruzado las «sin ejecutar» con todas las coberturas, pero no miró `t9b`. El motivo que
  vale es P.

Revisado:
- `3decb88..08f82f8` (19 commits sobre a367122) y, encima, `014f3cd`, que solo toca `traspaso/t9r/commits.sh`;
- `T9.md` (la tabla de 324 mutaciones), `T9_1.md` a `T9_5.md`, `T9R_1.md` a `T9R_5.md` y `estado.md`;
- `funciones.csv` y `tandas.csv`.

## Cómo se ha hecho

- **Solo lectura.** No he tocado el checkout del repo ni he hecho commits en él. No he mirado nada de
  moh99_native_making. El decomp lo he leído en local.
- **Worktrees** `--detach` en `oraculo_moh\worktrees\`, todos quitados al acabar:
  - `T9R6`: la verificación completa y la prueba del locutor con el código de antes;
  - `T9R6_mut` y `T9R6_mut2`: las mutaciones, en dos cadenas, una por worktree;
  - `T9R6_c`: los commits uno a uno.
- **Builds** en `target_revision`, `target_revision_mut`, `target_revision_mut2`, `target_revision_c` y
  `target_revision_nativo`, cada worktree con el suyo.
- **Guiones y registros** en `C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9r6\`:
  - `verif.sh`, `verif\` y `verif.out`;
  - `mut.py` (carga las 324 de `t9f` y las mías), `vivas_todas.txt`, `fallan.txt`, `muestra_fallan_a.txt`, `mut\` y
    `mut2\` (`resumen.txt` y `<id>.log`);
  - `commits.sh`, `commits\` (`estado.txt` y `<commit>\*.log`);
  - `antes_ae603ac.log`: la prueba del locutor con el `partida.rs` de 09b6094;
  - `sin_ejecutar.py` y `sin_ejecutar.txt`: las «sin ejecutar» frente a las 288 coberturas de `oraculo_moh`;
  - `muestra.py` y `muestra.txt`: la muestra del 10 %;
  - `agente1\` y `agente2\`: los dos subagentes, con sus guiones e informes (abajo);
  - `csv_t9r6.py`, `funciones_antes_t9r6.csv` y `tandas_antes_t9r6.csv`: el cambio de los CSV y sus copias de antes.
- **Dos subagentes, nunca más de dos a la vez.** Los dos eran de solo lectura y no compilaban.
  - El 1 midió las 16 «sin comparar»: si corren, si hay dato y si hay divergencia.
  - El 2 midió las 62 vivas restantes («no corre» y equivalentes) en todas las carpetas LEVEL2P: 85 trazas distintas y
    los vectores de 344 carpetas.
  - He comprobado yo en los datos lo que llevó a error: los 11 de E1 por muestreo y los 9 de E2 uno a uno (abajo). Las
    mutaciones las he corrido yo.

## Errores

### E1. Partes de funciones «igual» que corren en el nativo, con datos, y que ninguna prueba compara

**Qué dice T9.md.** Hay 16 vivas «la rama corre pero la prueba no compara lo que cambia». Sus 13 filas siguen con su
resultado y llevan la nota «Sin comparar», porque «piden comparar estado que los vectores no traen […] o el camino de
la partida pasado el acuerdo».

**El criterio.** Es el de la cuarta y la quinta revisión: es error cuando una parte de lo que hace una función dada por
«igual» corre en el nativo, hay datos del nativo (ya sacados, o que se sacan con el arnés de hoy, por ejemplo una
ventana `--vectores-pasos`) y no se comparan. E3 de la quinta revisión era exactamente eso: lo que deshace
`Powerup_Expire` dentro de `Powerups_Update`, una parte de una función «igual».
- Una nota en el CSV no cambia la fidelidad: la parte sigue sin comparar.
- Una divergencia declarada, o un dato que el nativo no deja ver sin cambiar el arnés, sí valen como observación.

**Lo que he medido.** Primero, repetí las 16 con todas las pruebas: viven 14. age1 y agj2 mueren en
`t9_level2p::partida_dos_jugadores`, que T9 no corrió para ellas, así que `LoadExtraObjDefs` y el dueño del proyectil
están bien. Las otras 14, con la medida del subagente 1 (agj2 la dejo en la tabla, con su resultado):

| id | fila | qué cambia | ¿corre? | el dato del nativo | juicio |
|---|---|---|---|---|---|
| agj1 | Projectile_Create | el retroceso de WEAPON_PULL_BACK (bazooka) | 4 cohetes (`azar_12_3`@1432, `azar_12_4`, `azar_12_5`@2577) | `*vuelve.pos` de `Projectile_Create` | error (débil: depende de la boca del arma) |
| agj2 | Projectile_Create | el dueño del proyectil | en cada disparo | `*vuelve.flags2`, bit 0x1000/0x2000: lo he contado, 1015 y 1505 de las 2520 llamadas | bien: **muere** en `partida_dos_jugadores` al repetirla con todas las pruebas |
| ahb7 | PlayerBody_UpdateDead | cuál de las dos caídas suena (`inl_Rand(2)`) | en cada caída (`muere1_12_2`@1647, `recoger_12_2`@1418…) | `g_Voices[].snd` 25 o 26 en la traza; la semilla, con una ventana | **error**: `divergencias.md:123-129` cubre el tono, no la elección |
| ahn2 | Player_NewLife | el punto de salida por el camino de la partida | 44 vueltas | `despues *obj.pos` (`mata2_12_5`@1618) | **error** |
| ahu3 | Player_UpdateDead | que el otro pierda PL_CAN_TAUNT al pedir la vida nueva | 10 de 17 peticiones | `mem obj[00050004].ctl.flags: 143130624 -> 8912896` (`mata2_12_5` paso 1618, `Player_UpdateDead.txt`): lo he visto | **error** |
| ahw1 | Player_Respawn | el reinicio de los potenciadores por el camino de la partida | 3 de 39 con efecto | `powerups[0].time: -1200 -> 1200` (`mata2_12_2`@1713) | **error** |
| akt1 | ObjDef_InitFromTSP | el orden de los hijos de los nodos | en cada carga | los hijos reubicados en `mem ram:…` de la llamada, sin cortar | **error** |
| akt2 | ObjDef_InitFromTSP | una cara menos por hoja | en cada carga | no: el nativo no escribe `numFaces` | observación (la mata `crates/assets/tests/disco.rs`, sin el nativo) |
| akw1 | PlayerAxisWith | el signo del stick de andar como cabeceo | 1 llamada (`level2p_12_1`@308) | sí | observación: la curva del stick es divergencia declarada (`divergencias.md:221-226`) |
| akw3 | PlayerAxisWithFlag | el stick de andar como cabeceo sin apuntar | la decisión contraria: 26 llamadas con el stick a tope sin apuntar y `*v = 0` | `*v` de esas llamadas | error (leve) |
| ajn6 | Player_Fire | el modo 8 no dispara a la mira (`alt`, `noCollide`) | 869 disparos en el modo 8 | `arg alt=1` y `*vuelve.ctl.noCollide` en cada `Projectile_Create` | **error** |
| akh2 | Player_HolsterWeapon | el sonido de enfundar | 144 de 145 | `mem g.g_Voices[1].snd: 3 -> 20`, banco, volumen y tono (`azar_12_1`): lo he visto | **error** |
| ajm4 | Player_ThrowGrenade | la granada bajo el suelo sube 16 y no 32 | 2 de 15 granadas (`azar_12_1`@2413, `azar_12_2`@3199) | `mem obj[…].pos.y` y `*obj.floorY` | **error** |
| ajm5 | Player_ThrowGrenade | la vuelta al punto de atrás | **no corre** (0 de 15 con `pos == prevPos`) | — | observación (la razón de T9 está mal: no corre) |
| ajc11 | Player_Update | `throwCharge` sube de 2 en 2 | 836 llamadas cargando | el argumento `throwCharge` de pasos seguidos (`azar_12_1`, 2364-2367: 1, 2, 3, 4) | **error** |

**Por qué viven.** Las pruebas no corren el código del port que se muta:
- `player_respawn` y `player_new_life` llaman ellas mismas a `reaparecer`, `reiniciar_potenciadores` y `elegir_salida`,
  en vez de ir por `partida_jugadores`;
- `projectile_create` no crea nada en el port: compara la llamada con constantes;
- `player_holster_weapon` prueba `Armas::guardar`, y el sonido lo pone `mundo.rs`;
- `player_throw_grenade` solo cuenta que salga la granada (`colocar_granada` es privada);
- `player_fire` y `player_throw_grenade` no miran el proyectil ni el paso siguiente.

«Pasado el acuerdo» no vale como razón. Son llamadas sueltas, con su estado en el vector, como las demás que T9 compara
sin jugar la partida.

**Qué hay que hacer:**
1. Para cada una de las 11, comparar con su dato (lo que mataría cada una está en `t9r6\agente1\informe.md`):
   - ajn6 y agj1: crear el proyectil del port en el paso del disparo y comparar `alt` o `noCollide`, y la posición;
   - ahn2, ahw1 y ahu3: pasar por el camino real de la vuelta (`partida_jugadores`, o una entrada pública que lo use) y
     comparar la posición, los potenciadores y el PL_CAN_TAUNT del otro;
   - akh2: el sonido de enfundar frente a `g_Voices`;
   - ajm4: `colocar_granada` frente a `pos.y`;
   - ajc11: `Armas::antes` en pasos seguidos;
   - akt1: los hijos frente a la `mem` de la llamada;
   - ahb7: el sonido de la caída con la semilla de una ventana;
   - akw3: las 26 llamadas con el stick de andar sin apuntar.
2. Que cada una falle. Si alguna resulta imposible, pasar la parte a excepción con un motivo medido, no dejarla en
   «igual» con una nota.
3. Quitar la nota «Sin comparar» de `LoadExtraObjDefs`: age1 muere con `t9_level2p`. agj2 también muere: la nota de
   `Projectile_Create` queda solo por agj1.

### E2. Nueve ramas dadas por «no corre en ningún dato del nativo» que sí corren

**Qué dice T9.md.** 58 vivas son «la rama no corre en ningún dato del nativo», y sus filas siguen «igual» sin nota.

**Lo que he medido.** El subagente 2 contó cada condición en todas las carpetas LEVEL2P. 51 se sostienen y 11 no. De
esas 11:
- ajd1 la he matado yo: muere en `t9_level2p::partida_dos_jugadores`, que T9 no corrió para ella;
- ajk1 la mata una prueba unitaria de `sim`, pero no una con datos del nativo.

Quedan 9 vivas con todas las pruebas de T9, cuya rama sale en `vectores_t9`:

| id | fila | qué cambia | dónde corre (dato del nativo) | lo he comprobado |
|---|---|---|---|---|
| ajc12 | Player_Update | el retroceso baja 0x7FF0 | `recoil ≠ 0` en 30129 pasos (p. ej. `pot_12_1`, jugador 1, paso 593). T9 decía «recoil siempre 0» | sí: 3451 líneas con `recoil` distinto de 0 en `pot_12_1.traza.txt` (`recoil=32769`) |
| ajc14 | Player_Update | `Powerups_Update` al final del paso no corre | `numPowerups > 0` en 24208 pasos (`mata2_12_2`@1660…) | sí, en la traza |
| ajc6 | Player_Update | el empujón no suma `knock.x` | 2003 pasos con `knock.x ≠ 0` de pie (`pot_12_1`@5632) | sí: `knock.x=-346752` en `pot_12_1` |
| ajc7 | Player_Update | agachado no corta el empujón | 134 pasos (`pot_12_1`, jugador 1, paso 2250) | por el subagente |
| ajc9 | Player_Update | el zum del francotirador | PL_SCOPE en 98 pasos (`modos_12_2`@57, `modos_12_3`@60); `*obj.ctl.zoom` en cada vector del paso. T9: «zoom no comparado» | sí |
| aku5 | Player_UpdateAim | con mucho zum la mira sigue marcando | los mismos 98 pasos | por el subagente |
| ajo2 | Player_SelectWeapon | PVAR_EMPTY al revés | en cada cambio de arma: `despues *obj.vars[16]` cambia en 336 de 547 llamadas de `vectores_t9` (263 a 1 y 73 a 0). T9: «vars no comparadas» | sí |
| ajk4 | Player_OnTouch | los muertos siguen chocando | muerto y vivo a 200 o menos en 400 pasos (`mata2_12_2`@1663, d = 188) | por el subagente |
| ahm1 | inl_MinOf | el empujón sin tope (a > b) | empujón 0x368547 > 0x320000 en `pot_12_4`, pasos 6665-6667, con `Player_OnTouch` en `llamadas.txt`. Sin vectores de `Player_OnTouch` en esos pasos: habría que sacar una ventana | por el subagente |

Tres de ellas llevaban ya la razón de T9 escrita como «zoom no comparado» o «vars no comparadas». Aun así, T9.md las
cuenta entre las que «no corren». ajk1, que comparte rama con ahm1, solo la mata `sim`, así que queda con ahm1.

Es el mismo fallo que E1 (corre, hay datos y no se compara), con un agravante: la tabla da un porqué falso. Las filas
afectadas son `Player_Update`, `Player_UpdateAim`, `Player_SelectWeapon`, `Player_OnTouch` e `inl_MinOf`.

**`Player_SelectWeapon` en particular (y mis r6s3 y r6s4).** Su prueba (`t9_level2p::player_select_weapon`) solo compara el daño del culatazo
y la altura. No compara el arma, `fireDelay`, `aimZoom`, PVAR_EMPTY, PVAR_NEXT_WEAPON, `switching` ni la salida de la
mira, y todo eso está en las 547 llamadas. Mis mutaciones:
- r6s1 (no borra `switching`) y r6s2 (PVAR_NEXT_WEAPON a 1) mueren en `partida_dos_jugadores`;
- r6s3 (no sale de la mira) y r6s4 (el zum no baja) **viven con todas las pruebas**, y la rama corre: en
  `vectores_t9\modos_12_2\vectores\Player_SelectWeapon.txt`, la llamada 4 (paso 123) deja
  `mem jugador.ctl.flags: 8913248 -> 8913152` y `mem jugador.ctl.zoom: 408 -> 400`. Con r6s3 las banderas quedan; con
  r6s4 el zum queda en 408. Son 4 llamadas así (`modos_12_2` y `modos_12_3`, pasos 123 y 379). Van en E2.

**Qué hay que hacer:**
1. Comparar esas ramas con sus datos (las trazas de las corridas enteras o ventanas nuevas), y que fallen ajc12, ajc14,
   ajc6, ajc7, ajc9, aku5, ajo2, ajk4, ahm1, r6s3 y r6s4.
2. En `player_select_weapon`, comparar el estado que deja la llamada (`despues` de `vars[16]`, `zoom`, `flags`, `weapon`,
   `fireDelay` y `switching`).
3. **Correr cada mutación con todas las pruebas de T9 y las de `sim`, no con las que se cree que la verán.** Así habrían
   salido muertas age1, ajd1 y agj2, y vivas las de arriba, con su porqué medido y no supuesto.

### E3. Player_DrawScope no es «sin ejecutar»

**Los datos** (`t9r6\sin_ejecutar.txt`). He cruzado las 33 filas «sin ejecutar» de T9 con las 288 coberturas de
`oraculo_moh`, en todas las carpetas salvo worktrees y targets. Solo cuentan las 282 de LEVEL2P: las de `t9b\muertes` y
`vectores\o2_*` son de LEVEL, con «dónde» = `src/level/`, y no valen. También he mirado los nombres `asm_`.
- 32 siguen sin llamadas.
- `Player_DrawScope` (src/level2p/player.c:1387) tiene 52 llamadas en `t9b\modos\modos_12_2` (primera en el paso 57) y
  46 en `modos_12_3` (paso 60). Son los pasos con la mira telescópica.

**El motivo.** La excepción dice «sin ejecutar: ninguna llamada en las 34 corridas…». No es cierto, y T9 dice haber
cruzado con «76 coberturas», sin `t9b`.

**Qué hay que hacer.** La función dibuja triángulos, rectángulos y líneas: pasarla a P, como las demás de dibujo de T9,
con la diferencia del port apuntada («no dibuja los dos rectángulos ni la cruz central de media pantalla»). Y cruzar
cada vez las «sin ejecutar» con todas las coberturas LEVEL2P de `oraculo_moh`, no solo con las de `vectores_t9`.

## Comprobaciones pedidas

### E1-E3 de la quinta revisión, con mutaciones mías

Cada una corre enteras las cuatro pruebas de T9 y las de `sim` (perfil `pruebas`, `vectores_t9`):

| id | cambio | resultado |
|---|---|---|
| pps, ppn (de la 5.ª) | `Powerups_Pause` pone 0 / no hace nada | **fallan** `powerups_pause` y `player_start_death` (t9_partida) |
| r6pd | `Powerups_Pause` deja `-t-1` | **falla** (`powerups_pause`, `player_start_death`) |
| r6pr | `Player_StartDeath` pausa al que muere y no al rival | **falla** (`player_start_death`) |
| pwe (de la 5.ª) | `Powerups_Update` no llama a `Powerup_Expire` | **falla** `powerups_update` (t9_recogibles) |
| r6xa | al acabarse RANDOM no vuelven los mandos | **falla** (`powerup_expire`, `powerups_update`) |
| r6xr | al acabarse REVERSE no vuelven los mandos | **falla** (ídem) |
| r6xs | solo deshace con `flag` | **falla** (`powerups_update`) |
| r6xo | FORCE se apaga aunque el otro lo tenga | vive: el único FORCE que se acaba (`mata2_12_2`@2913) tiene al otro sin nada, como bex3; observación |
| r6dm | DAMAGE_DOWN va al dueño | **falla** |
| r6dd | DAMAGE_DOWN dura 0x4B1 | **falla** |
| r6da | AIR dura 0x4AF | **falla** |
| r6dp | DAMAGE_DOWN con el parámetro + 1 | **falla** |

Las salidas: `powerups_pause`, «49 llamadas, 1 potenciadores pausados»; `powerups_update`, «7948 llamadas (60 con
potenciadores, 35 con alguno que corre, 3 en que uno llega a 0, 1 con flag…, 14 con dos o más, 2 en que vuelven los
mandos)». **Corregidos.**

### La tabla de mutaciones de T9.md

**Las 78 vivas, repetidas todas** con las cuatro pruebas de T9 y las de `sim` (`mut\` y `mut2\`):

| resultado | cuántas | cuáles |
|---|---|---|
| mueren con datos del nativo | 3 | age1, ajd1 y agj2 (`partida_dos_jugadores`): la tabla las daba por vivas porque no corrió `t9_level2p` |
| solo las mata una prueba unitaria de `sim` | 10 | ajn4, ajb3, ajk1, ajk4, ahr3, ajo2, ajc1, ajc11, ajc14, ahm1 |
| viven con todo | 65 | |

Ninguna dio «no compila» ni «no aplicada» en la repetición (agw2, la «no aplicada» de T9, no está entre las 78).

**Los porqués, juzgados uno a uno:**
- **«No corre» (58) y equivalentes (4).** 51 se sostienen y 9 son E2. Matices:
  - ajo1 y ahe1 corren, pero dan lo mismo con los datos (zum 408 que queda en 400 por los dos caminos; estadísticas
    siempre a 0);
  - akt3, m3e y agv1 son equivalentes con cualquier dato (numNormals 0 en los 220 .TSP; `ZOOM_AIM` constante; la cola
    con `& 7`);
  - ajn4 tiene 0 de 116 llamadas con vectores, y no se puede ver en las demás corridas (la mata `sim`);
  - ajm5 no corre (estaba entre las «sin comparar»).
- **«Corre pero no se compara» (16):** 11 son E1; age1 y agj2 mueren; akt2, akw1 y ajm5 son observaciones.
- **«Equivalentes o de ramas apagadas» (4):** se sostienen.

**Las que fallan:** muestra de 30 de las 245 (`random.Random(20261219).sample`, lista en `muestra_fallan_a.txt`):
bdr3 ajl7 bus5 bex1 bif1 bam1 akw2 ajk3 ban4 ahk4 bia1 bgr10 hgj ahp2 aht1 ajo4 aks3 m3i akq2 aku6 bdp1 bfr1 ahb3 ajl2 pwd
ahr1 bre2 btk1 akc3 aje4. **Las 30 fallan** otra vez, cada una en la prueba con datos del nativo que dice T9.md
(`mut\resumen.txt`).

**¿Vale «igual» para las 13 filas «Sin comparar»?** No, salvo `LoadExtraObjDefs`:
- son E1 las que tienen dato: `Projectile_Create`, `PlayerBody_UpdateDead`, `Player_NewLife`, `Player_Respawn`,
  `Player_UpdateDead`, `ObjDef_InitFromTSP` (akt1), `PlayerAxisWithFlag`, `Player_Fire`, `Player_HolsterWeapon`,
  `Player_ThrowGrenade` (ajm4) y `Player_Update`;
- `PlayerAxisWith` queda bien: akw1 es divergencia declarada.

La decisión, razonada: la cuarta y la quinta revisión llamaron error a no comparar lo que hace una función «igual»
cuando el nativo tiene el dato, y la quinta lo hizo con una parte (E3, el efecto de `Powerup_Expire`), no con la función
entera. Aceptar aquí la nota sería cambiar el criterio a mitad de tanda. La única excepción razonable es la de siempre:
una rama sin datos en el nativo, o una divergencia declarada. Eso es lo que separo como observación.

**Ramas no triviales que la tabla no cubre.** He cruzado las funciones «igual» con la tabla y he mirado las que tenían
pocas mutaciones:
- `Player_SelectWeapon`: su prueba compara dos campos. Mis r6s1 y r6s2 mueren; r6s3 y r6s4 viven y van en E2.
- `Player_AimCamera`: la prueba fija la distancia a 200 y el port usa una constante. Las 4322 llamadas tienen esa
  distancia (lookGoal fijo), así que el `min` y los `abs` no cambian nada. Observación.
- `Powerup_Taken` (bta1 y bta2), `Compartment_LoadNow` (akl1), `Match_WeaponSet` (agw1) y `SetPushDir` (agp1) están
  cubiertas por sus mutaciones.

### Las «sin ejecutar», con todas las coberturas

Ver E3. Además:
- las cuatro que esta ronda pasa a «igual» (`Powerup_OnTouchDamageDown`, `Powerup_InitDamageDown`,
  `Powerup_OnTouchAir` y `Powerup_InitAir`) tienen sus llamadas y sus pruebas;
- `Powerup_OnTouchAir` da «2 llamadas (1 lo cogen)» en `aire_12_5_2849`.

### t9_partida en los 15 commits anteriores a ae603ac

**Se sostiene.** En mi muestra (6 de esos 15):
- con `vectores_t9` falla una sola prueba, `sound_queue_update`, con «sound_queue_update: 14 de 216». Es el `minimo` de
  la prueba de antes (compara la llamada del paso 0 y pide la mitad de las que hay), frente a las 216 repetidas de
  `locutor_12_2_25`;
- con `t9f\vectores_t9_sin_locutor` (las 80 carpetas, menos esa) pasa 26 de 26.

La carpeta tiene la hora 16:20, entre 09b6094 (16:13) y ae603ac (16:25).

**Es aceptable.** Los datos no van con los commits. Cada commit pasa con los datos de su momento, y la prueba no falla
por el port sino por su guarda de cobertura. Observación: los commits de esta ronda se hicieron por lotes (varios en el
mismo segundo, 15:19:14-15, 15:33:05-14, 16:02:24-25), así que «sano por sí solo» se comprobó después y no mientras se
trabajaba. No cambia nada.

**El arreglo del locutor** (ae603ac) frente a sound.c:155-158 y 532 y main_loop.c:183 y 238. La cadena (un paso al
redondear por arriba, uno para apagarla, uno porque la cola va antes) sigue al decomp. Con el `partida.rs` de 09b6094 y
la prueba nueva, `sound_queue_update` falla en el paso 51, con (1, 1, 51) frente a (1, 0, 25) (`antes_ae603ac.log`). m3i
(`FIN_DE_VOZ = 2`) falla en la muestra.

### La muestra del 10 %

Semilla **20261219**, con `random.Random(20261219).sample` sobre las filas T9 ordenadas por `id`, después de quitar las
75 funciones de las muestras de T9R_1 a T9R_5 (`t9r6\muestra.py`). El primer sorteo va a las «igual» y «arreglado»; el
segundo, a las excepciones.

**Las «igual» y «arreglado» (12 de 112).** Revisadas con el decomp, el port, la salida de la prueba y las mutaciones.

| función | prueba (salida) | veredicto |
|---|---|---|
| Powerup_OnTouchHealth (powerup.c:118) | 2953 llamadas: 10 la cogen, 8 llegan al tope, 2943 con la salud llena | bien: bhe1, bhe2 y bhe3 fallan |
| Powerup_InitBlink (:623) | `powerup_init_potenciadores`, 49 llamadas | bien: bibl1 falla (0x708) |
| Powerup_InitSlow (:593) | ídem | bien: bisl1 y bip1 fallan |
| PlayerApplyOptions (player.c:818) | 16 llamadas, solo en los pasos 0-1 | bien, pero pobre: aja1 y aja2 fallan; DROP_COMBO, `optionsWait` y agachado no salen |
| Player_AimCamera (player.c:1643) | 4322 llamadas, 22 cabeceos distintos | bien: ajf1 falla; distancia fija (arriba) |
| Player_UpdateDead (player.c:184) | 1192 llamadas, 17 vueltas, 0 distintas | **mal en parte**: ahu3 (E1) |
| Player_ThrowGrenade (player.c:2235) | 2515 llamadas, 15 granadas | **mal en parte**: ajm4 (E1) |
| Powerup_OnTouchAchilles (:219) | 2 llamadas, 1 la coge | bien, pero pobre: bac1 falla |
| Powerup_InitAchilles (:544) | `powerup_init_potenciadores` | bien: biac1 falla |
| Powerup_InitWeaponAmmo (:628) | 460 llamadas, 183 municiones | bien: biw1 falla |
| Player_StartDeath (player.c:265) | 49 muertes, 1 con la pausa de uno del rival | bien: ahd1-ahd3, bpa2 y r6pr fallan |
| PlayerAxisWithFlag (player.c:3016) | 10091 llamadas, 186 distintas de 0 (26 con stick, sin comparar) | **mal en parte**: akw3 (E1, leve) |

**Las excepciones (12 de 117).** Las he leído en el decomp y en las coberturas.

| función | motivo | veredicto |
|---|---|---|
| Compartment_Draw (tsp.c:163) | P | aceptada |
| FinishCompartmentLoad (tsp.c:442) | sin ejecutar | aceptada: 0 llamadas en las 282 coberturas LEVEL2P |
| Pose_Blend (pose.c:45) | como Pose_SlerpQuarter | aceptada: el cuaternión opuesto es el mismo giro; agq1-agq4 fallan también en `pose_blend` |
| **Player_DrawScope** (player.c:1387) | sin ejecutar | **rechazada** (E3): 98 llamadas en `t9b\modos` |
| SolidProp_Create (prop.c:14) | sin ejecutar | aceptada: las 5 llamadas de `vectores\o2_2_1` son de LEVEL |
| ResetLevelStats (main_loop.c:243) | solo en vacío (nueva) | aceptada: en LEVEL2P nada suma esas estadísticas, y 0 de 14 cambian memoria |
| inl_LenXZ (player.c:2614) | sin equivalente | aceptada: la geometría del arma, bajo «El cuerpo del jugador no gira hacia la mira» |
| Level_InitSystems (main_loop.c:93) | sin prueba por llamada | aceptada |
| InitLevel (main_loop.c:553) | sin prueba por llamada | aceptada |
| Player_Taunt (player.c:3516) | sin ejecutar | aceptada: 0 llamadas |
| PauseSprites_Link (main_loop.c:989) | sin equivalente | aceptada: lo único que toca `.active` lo pone a 0 (main_loop.c:984) |
| inl_CopyMatrix (player.c:18) | sin equivalente | aceptada |

Además, la otra «solo en vacío» nueva: `Decals_Reset` (main_loop.c:368), que corre una vez, en la carga (main_loop.c:449),
sin marcas todavía. Aceptada.

## Verificación completa a 08f82f8 (`t9r6\verif\`, `t9r6\verif.sh`, que llama a `tools/oraculo/verificar.sh`)

```
fmt 0 · clippy 0 · clippy wasm32 0
pruebas del espacio sin el oráculo (perfil pruebas): 0 (app --lib, 33 pasan, incluida)
oráculo (lib, bins y grabaciones): 0
t1_m13 (vectores_t1) 0 · t2_m02 (vectores_t2) 0 · t3_m01 (vectores_t3) 0 · t4_m04 (vectores_t4) 0
t5_m03 (vectores_t5) 0 · t6_m05 (vectores_t6) 0 · t6_carga (vectores_t6c) 0 · t7_m06 (vectores_t7) 0
t8_m07 (vectores_t8) 0 · (vectores_t8e) 0
t9_level2p 18 · t9_jugador 21 · t9_recogibles 37 · t9_partida 26 (vectores_t9): todas pasan, ninguna «saltada»
replay todas 0 · replay oraculo 0
comprobar_funciones.py: RESULTADO: OK
tools/nativo: fmt 0 · clippy 0 · test 0
git status del worktree: limpio
app --lib aparte: STATUS_HEAP_CORRUPTION (0xc0000374) tras pasar todas, una vez; el binario repetido 10 veces seguido: 10 de 10
```

El `app --lib` aparte corrió con las mutaciones compilando a la vez. Es el fallo intermitente ya apuntado en T9_3.md,
T9R_4.md, T9R_5.md y T9.md, y no es de T9: ningún commit de la ronda toca `app`. En la pasada del espacio y en los 8
commits de la muestra pasó.

## Los commits uno a uno (`t9r6\commits.sh`, `t9r6\commits\estado.txt`)

Muestra de 8 de los 19: 3decb88, 166dbf1, 0e3a9d6, 261f4cc, 4a34c5d, 09b6094, ae603ac y abda022. Cada uno, en
`T9R6_c` (`target_revision_c`, perfil `pruebas`):
- fmt, clippy y clippy wasm32;
- las pruebas del espacio sin el oráculo ni `app`, y `app --lib` aparte, al final;
- el oráculo (lib, bins y grabaciones), `t6_m05` y las cuatro t9 con `vectores_t9`;
- antes de ae603ac, `t9_partida` también sin la carpeta del locutor;
- `replay todas`, `replay oraculo` y `git status`.

**Todo da 0**, salvo `t9_partida` con `vectores_t9` en los 6 anteriores a ae603ac («14 de 216», arriba), que da 0 sin la
carpeta. El worktree queda limpio tras cada uno. **Los 8 están sanos por sí solos.**

## Observaciones (no son errores)

- **La tabla de T9.md tiene resultados y porqués que no son los medidos.**
  - age1, ajd1 y agj2 están por vivas y mueren con datos;
  - las mutaciones se corrieron solo con las pruebas que se esperaba que las vieran;
  - ajm5 no «corre sin comparar»: no corre;
  - ajo1 y ahe1 corren (dan lo mismo con los datos);
  - 23 de las vivas no tienen el porqué medido en `t9f\razones*.txt` (es el de antes de correrlas: «arma 9 nunca»,
    «recoil siempre 0»…).
- **Lo que solo matan las pruebas unitarias de `sim`:** ajn4, ajb3, ajk1, ahr3 y ajc1 (además de ajk4, ajo2, ajc11, ajc14
  y ahm1, que van en E1 y E2). Las cinco primeras no salen en el nativo, así que vale.
- **`FIN_DE_VOZ = 3`** es una constante. El port redondea a pasos de 30 Hz por abajo, y el nativo a VSync. Con una
  muestra cuyo final cae cerca del borde de un paso, la cola podría seguir un paso antes o después. T9.md lo dice. Solo
  se ha comprobado con las tres voces del comienzo; los anuncios de potenciadores y los resultados van por la misma
  cola sin comparar paso a paso.
- **r6xo, bex3 y bgr3:** las ramas de FORCE con los dos y de renovar un potenciador no salen en el nativo.
- **akt2** la mata la prueba de disco de `assets` (en la pasada del espacio), no el oráculo.
- **Pobres, pero bien:** `PlayerApplyOptions` (solo los pasos 0-1) y `Powerup_OnTouchAchilles` (una cogida).
- **Mi error de procedimiento, ya corregido:** dos cadenas de mutaciones coincidieron unos minutos en `T9R6_mut2`. Paré
  las dos, dejé el worktree limpio (`git checkout -- .`) y repetí, una sola cadena por worktree, todo lo que pudo verse
  afectado: ajc7, ajc8, ajc9, aku5, ahu3, el resto de esa lista y mis r6s. Lo que cuento es la repetición
  (`mut2\resumen.txt`, tras la línea «repetición»).

## Decisiones tomadas sin preguntar

- **Veredicto: SE REHACE.** E1 y E2 son la clase de error de E3 de la quinta revisión: una parte de una función «igual»
  que corre en el nativo, con datos, y que ninguna prueba ve. E3 es una excepción con un motivo falso. Las tres tienen
  datos del nativo ya sacados o a mano: no se pide nada imposible.
- **El criterio, igual que en las revisiones anteriores:**
  - es error cuando hay datos del nativo y no se comparan, o cuando el motivo de una excepción es falso;
  - es observación cuando la rama no sale en el nativo, cuando compararla exige tolerar una divergencia declarada (akw1)
    o cuando el nativo no deja ver el dato sin cambiar el arnés (akt2).
- **agj1 y akw3 van en E1, apuntadas como débil y leve.** Hay dato y no se compara. Si al hacerlo la boca del arma no
  coincide, que se apunte como divergencia.
- **Las mutaciones vivas, con todas las pruebas.** Es lo único que dice si una mutación vive de verdad.
- **Muestras:** 12 «igual» (el 10 % de 112, hacia arriba) y 12 excepciones (de 117), con la semilla 20261219 y sin las 75
  funciones de las muestras anteriores; 30 de las 245 que fallan, con la misma semilla.
- **`revisada_por`** queda vacía en las 223 filas T9, porque la tanda se rehace.
- **`revision_excepcion`** (`t9r6\csv_t9r6.py`):
  - en las excepciones aceptadas, «aceptada (T9R 6.ª, como T9R 5.ª…)», con el motivo de antes;
  - en las «sin ejecutar» que siguen sin llamadas, «sigue sin llamadas en las 282 coberturas LEVEL2P»;
  - en `ResetLevelStats` y `Decals_Reset`, las nuevas «solo en vacío», aceptadas con lo leído;
  - en las 12 de la muestra, lo leído;
  - en `Player_DrawScope`, «rechazada (T9R 6.ª, E3)»;
  - en las 4 que dejan de ser excepción (DamageDown y Air), se vacía.
- **`tandas.csv`:** en T9, `veredicto = SE REHACE`.
- **El informe anterior** pasa a `T9R_5.md`. No he tocado `estado.md`.

## Para el REHAZ (orden sugerido)

1. **E3:** `Player_DrawScope` a P. Volver a cruzar las «sin ejecutar» con todas las coberturas LEVEL2P de `oraculo_moh`.
2. **E2:** `player_select_weapon` con el estado que deja la llamada, y las ramas de `Player_Update`, `Player_UpdateAim`,
   `Player_OnTouch` e `inl_MinOf` con sus datos (ventanas donde haga falta: `pot_12_1`, `pot_12_4`@6665, `modos_12_2`,
   `mata2_12_2`@1663).
3. **E1:** las 11, cada una con su dato (`t9r6\agente1\informe.md` dice qué mataría cada una). El cambio de fondo:
   - que las pruebas corran el código del port por el camino del juego: la vuelta por `partida_jugadores`, el proyectil
     creado por el port, el sonido de enfundar de `mundo.rs`, `colocar_granada`;
   - que no rehagan ellas el pegamento.
4. Repetir **todas** las mutaciones con todas las pruebas de T9 y las de `sim`, y medir el porqué de cada viva con los
   datos.
5. La verificación completa y cada commit por separado.

## Qué probar jugando (LEVEL2P, dos jugadores)

Lo de T9.md vale. Además:
- **Disparar el bazooka y la ametralladora contra el otro y matarlo:** la baja es del que disparó, y el cohete sale de
  la boca. Sin prueba con datos de la posición (agj1).
- **Morir y volver:** se aparece en un punto de salida lejos del otro, y el otro ya no puede burlarse. Sin prueba por
  el camino del juego (ahn2, ahu3).
- **Mirar con el francotirador y cambiar de arma:** se sale de la mira y el zum vuelve a la normalidad. Sin prueba (ajc9,
  ajo1, r6s3, r6s4).
- **Recibir un golpe agachado y de pie:** el empujón (ajc6, ajc7).
- **Cambiar a un arma sin balas en el cargador:** la animación de cargador vacío (ajo2).
