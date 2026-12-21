# T9: las 62 vivas «la rama no corre en ningún dato del nativo» / «equivalente», contadas sobre todo LEVEL2P

## Con qué se ha contado

- **Carpetas:** todas las de `oraculo_moh` con `programa=level2p` (cabecera de la traza o cobertura `src/level2p/`), recorridas con `find -L` (así entran también las de `vectores_t9x`). Fuera quedan las de LEVEL (`t9b/muertes/{4_3,5_3,5_4,9_2}`, `vectores/o2_*`, target pausa/traza_c) y `moh99_native_making`. Lista: `dirs_all.txt`, `l2_dirs.txt`.
- **Trazas:** 298 archivos de traza LEVEL2P (`*.traza.txt` y `tramo.traza`), que son **85 distintos** (2,9 GB) una vez quitadas las copias (`trazas_unicas.json`). Recorridas enteras, siguiendo el estado de los dos jugadores y de los globales paso a paso (`traza_scan.py`, `traza_scan2.py`, `cadencia.py`, `aire.py`).
- **Vectores:** las 344 carpetas con `vectores/` (`vec_inv.json`), sin repetir las copias, con un extractor por función (`vec_scan.py`, `empuje.py`, `ajn4.py`).
- **Cobertura:** las coberturas, agrupadas por contenido, dan **61 corridas distintas** (`cobertura_vs_vec.py` → `grupos.json`). Para cada función se ha mirado qué corridas la llaman y no tienen vectores. Esas corridas se han cerrado con la traza o con `*.llamadas.txt`, que da las llamadas de cada paso.
- **Comprobaciones de fiabilidad:**
  - Las posiciones que recibe `Player_OnTouch` son las de fin de paso de la traza. Coinciden en 1047 de 1047 pasos con vectores (`empuje2.py`).
  - La fórmula del empujón de player.c:1963 reproduce el `move` del vector en 548 de 548 llamadas (`empuje.py`).
  - En las 61 corridas, `Player_PickSpawnPoint` = `Player_NewLife` − 2.

## Tabla

Juicio: **sí** = se sostiene (la condición no se da en ningún dato LEVEL2P, o la mutación es equivalente). **NO** = la condición se da, así que la razón de T9 es falsa. **sí (corre, equivalente)** = la rama sí corre, pero en todos los casos medidos da lo mismo: la razón «no corre» está mal escrita, aunque la mutación sobrevive con motivo.

| id | función | condición para que la mutación cambie algo | conteo y dónde | juicio |
|---|---|---|---|---|
| agc1 | CtlLoadSchemeAltered | efecto 2 (POWER_RANDOM) con strafeAxis 3 | 2 llamadas con efecto 2: partb_recoger_12_2@1417 y pausa_12_5_2075@2075, ambas strafeAxis 2. Las otras 2 llamadas sin vectores (expira_12_2_1292@1237) son un REV (nombre «REV» en la traza): efecto 1 | sí |
| agc2 | CtlLoadSchemeAltered | efecto 2 con strafeAxis 0/1 | ídem: 0 | sí |
| bdp7 | DropPowerup (port) | menos de 4 armas en la partida (cola `repeat`) | g_SlotCount = 4 en todas las trazas. Solo hay 5 juegos de armas, todos de 4 | sí |
| bex3 | Powerups expire | FORCE que acaba mientras el otro tiene AIR y no FORCE | 2 finales de FORCE (mata2_12_2@2913 p0), con el otro sin ningún potenciador | sí |
| bgr3 | Powerup_Grant | renovar una clase que ya tiene | 20 de 20 llamadas con vectores, 0 renovaciones. En la traza, 0 renovaciones | sí |
| bia3 | Powerup_InitAmmo | munición de un arma que no está en la partida (life 0) | 0 en 427 llamadas con vectores. Las corridas sin vectores usan los mismos juegos de armas (escenario 0–5, armas 0) | sí |
| ahq2 | Match_ReadLimits (rama solo del port) | sin opción de límite (k ≥ 8) | límites (−1, 3600) en todas las trazas; la rama no existe en C | sí |
| aho1 | Match_ShowResults | gana el jugador 1 (bajas(0) > bajas(1)) | 45 finales de partida en las trazas: 13 gana el jugador 2, 32 empates, 0 gana el 1 (las 11 corridas sin vectores de MSR tienen traza y están contadas) | sí |
| akt3 | ObjDef_InitFromTSP | numNormals ≠ 0 | los 220 .TSP del disco (ISO leído entero, `tsp_disco.py`) tienen numNormals = 0, y `saturating_sub(1)` de 0 da 0: equivalente con cualquier dato del juego | sí (universal) |
| agh1 | Obj_Hurt | causante con DAMAGE_UP | 0 de 249 llamadas con vectores. En las 5 corridas sin vectores (dig_12_1/2/4/5, pila_12_5s7: 73 pasos con Obj_Hurt), ningún jugador lleva DAMAGE_UP/DOWN en esos pasos. Los 2 heridos con potenciador propio (herida_12_2_943 @943 y @1066) los causa el jugador 2, que no lo lleva | sí |
| agh2 | Obj_Hurt | causante con DAMAGE_DOWN | ídem: 0 | sí |
| agh3 | Obj_Hurt | invulnFrames > 0 | 0 en las trazas y en los vectores | sí |
| agh6 | Obj_Hurt | causante con algún potenciador de daño | ídem que agh1: 0 | sí |
| brf1 | OnTouch potenciador (Grant NULL) | Grant devuelve NULL → ShowRefused | Powerup_ShowRefused con 0 llamadas en todas las coberturas | sí |
| bdr1 | Powerup_OnTouchDrop | truco y dueño ≠ el que lo toca | 178 llamadas, todas con vectores: 176 las corta CanTake (quien lo toca está muerto) y 2 se cogen con dueño = el que lo toca (suelta_12_2@1660, suelta_12_5_3528@3528) | sí |
| bdr2 | Powerup_OnTouchDrop | dueño muerto pasada CanTake | ShowRefused 0 en todas las coberturas | sí |
| bdr4 | Powerup_OnTouchDrop | ídem bdr1 (dueño ≠ el que lo toca) | 0 | sí |
| bsw6 | Powerup_OnTouchSwapAmmo | dueño ≠ el que lo toca, con truco | se coge 1 vez, en cambio_12_2@1608, con dueño = el que lo toca. Las 38 de dig_12_4 sin vectores (1651–1688) las toca el jugador 2 muerto (el 1 está a unos 4000): CanTake=1 cada paso, pero no hay Taken ni ShowRefused | sí |
| bsw1 | Powerup_OnTouchSwapAmmo | ídem | 0 | sí |
| bsw2 | Powerup_OnTouchSwapAmmo | «me» muerto pasada CanTake | ShowRefused 0 en todas | sí |
| bsw5 | Powerup_OnTouchSwapAmmo | ammo[slot] = −1 tras el cambio | `ctl.ammo[i] = -1` no sale nunca en las trazas | sí |
| ahp3 | Pickup_Create | munición de un arma ausente | ídem bia3: 0 | sí |
| ahk2 | PlayerBody_StartDeath | lanzado con distancia ≥ 1000 (d = 0) | 54 lanzados en las trazas (37 con vectores), ninguno con impulso horizontal 0 | sí |
| ahk3 | PlayerBody_StartDeath | lanzado con AIR | 0 de 54 | sí |
| ahb5 | PlayerBody_UpdateDead | en el aire con BODY_ENDED y `sel[0].anim` = 0x27 | `body.sel[0].anim` no vale nunca 0x27/0x28 en ninguna traza (los lanzados contra pared tienen sel.anim 0x20/0x21) | sí |
| aks1 | PlayerScale | PL_SCOPE_MASK con giro v ≠ 0 | SCOPE_MASK solo en modos_12_2/3 (sale 9 veces en las trazas). 53 llamadas con vectores con la máscara, todas con v = 0 | sí |
| akx3 | Player_CenterCrosshair | desvío > 0 (borde derecho) | 86 de 86 llamadas con vectores, 0 con borde derecho | sí |
| akc1 | Player_Control | SLOW con el jugador vivo | 0 (pila lento p0: SLOW en 1673, pero ya muerto) | sí |
| akc2 | Player_Control | FREEZE con el jugador vivo | 0 | sí |
| ajn1 | Player_Fire | disparo con FIRE_RATE (espera larga) | 2510 pasos con FIRE_RATE, 0 disparos (no baja el cargador) en las 85 trazas | sí |
| ajn2 | Player_Fire | ídem (espera corta) | 0 | sí |
| ajn4 | Player_Fire | fuego ≠ 0 con cargador 0 | 0 de 116 llamadas con vectores con cargador 0 (todas sin fuego). En 41 corridas sin vectores de Player_Fire no se puede ver, porque en C la llamada vuelve sin cambiar nada | sí, con reserva (cerrarlo necesita extraer Player_Fire de esas corridas) |
| aje1 | Player_GetCtlMode | apuntando con la silenciada (9) | solo hay 5 juegos de armas, (12,1,4,10) (12,5,11,3) (4,11,2,3) (8,5,6,10) (8,6,2,3), y ninguno lleva la 9 | sí |
| aje2 | Player_GetCtlMode | apuntando con el saludo (7) | ninguno lleva la 7 | sí |
| m3e | Player_Init | ZOOM_AIM | `ZOOM_AIM: bool = false` es constante (jugador.rs:131): la rama está apagada en el port para cualquier dato (y p1/p2ZoomAim = 0 en todas las trazas) | sí (universal) |
| ajb3 | Player_NextSlot | ninguna ranura con munición ≠ −1 | 0 pasos en las 85 trazas (no hay ni una munición −1). Con vectores, 357 llamadas, ninguna −1 | sí |
| ajk1 | Player_OnTouch | empujón por eje > 0x320000 (d < ~219 en eje) | **en pot_12_4 pasos 6665–6667** (empujón x = 0x368547, d = 198), con Player_OnTouch=2 en `llamadas.txt` en esos pasos. 184 pasos candidatos en total (radar_12_3@4508–, rec_12_4, mata2_12_5@2141, aunque en algunos no hay toque). Con vectores (548 choques), máximo 0x2736f3, d mínima 232 | **NO** |
| ajk4 | mundo.rs choques | un jugador muerto y otro vivo a distancia de toque | 777 pasos a ≤ 300 y 400 a ≤ 200: mata2_12_2@1663 (d = 188), pila_12_4@3571, pila_12_5s7@2851, pila_12_5/expira_12_5_2729@2115… | **NO** |
| agk1 | Player_PickSpawnPoint | ningún punto lejos (far == 0) | 75 reapariciones en las trazas, todas con far ≥ 1 aun contando solo los puntos de salida vistos (cota inferior) | sí |
| ahr2 | Player_Restart | alt == −1 | first/alt = (0,0) siempre | sí |
| ahr3 | Player_Restart | first == −1 | ídem | sí |
| ahr5 | Player_Restart | arma WEAPON_NO_CLIP en el juego | la única NO_CLIP es el saludo (7), y no está en ningún juego | sí |
| m3c | Player_Restart | ídem | ídem | sí |
| ajo1 | Player_SelectWeapon | cambiar de arma con la mira y zoom ≥ 800 | la rama corre 4 veces (modos_12_2/3 @123 y @379), siempre con zoom 408: 408>>2 y 408>>1 quedan en 400 | sí (corre, equivalente solo con estos datos) |
| ajo2 | Player_SelectWeapon | siempre (PVAR_EMPTY al revés) | 487 llamadas con vectores: 367 con cargador 0 y 120 con ≠ 0 (p. ej. pot_12_5@0, @254; también en `vectores_t9/*/Player_SelectWeapon.txt`) | **NO** |
| ahc1 | Player_SetCrouching | montado (hParent ≠ 0) | 252 llamadas, hParent = 0 siempre (también en las trazas) | sí |
| ajm1 | Player_ThrowGrenade | lanzar la alemana (larga) | throwDelay solo vale 0 u 8 en todas las trazas (la alemana daría 0xF/0x12). Con vectores, 16 lanzamientos, todos con el arma 3 | sí |
| ajm2 | Player_ThrowGrenade | ídem (corta) | 0 | sí |
| ajc1 | Player_Update | pos.y > 5000 | pos.y máxima 0xd210000 < 0x13880000 | sí |
| ajc12 | Player_Update | recoil ≠ 0 | **30129 pasos**: pot_12_1 p1@593–594 (recoil 0x8001)… | **NO** |
| ajc14 | Player_Update | numPowerups > 0 | **24208 pasos**: mata2_12_2@1660 p0, pila_12_5… | **NO** |
| ajc3 | Player_Update | salto con AIR | AIR con el jugador vivo en 1568 pasos (pila_12_4@6688–, pila_12_5s7 p1@2849–), sin un solo cambio de vel.y ni de onGround: 0 saltos | sí |
| ajc6 | Player_Update | knock.x ≠ 0 de pie | **2003 pasos**: pot_12_1@5632, pot_12_1_301@1257, pot_12_3_303@740 | **NO** |
| ajc7 | Player_Update | knock activo agachado | **134 pasos**: pot_12_1 p1@2250, pot_12_1_301@2430, pot_12_2@2291 | **NO** |
| ajc8 | Player_Update | acción con BLINK (→ PickSpawnPoint) | en las 61 corridas, PickSpawnPoint = NewLife − 2: ninguna llamada desde Player_Update (player.c:1136). Con vectores, las 39 vienen de NewLife | sí |
| ajc9 | Player_Update | entrar en la mira (PL_SCOPE) | **98 pasos**: modos_12_2@57…, modos_12_3@60… | **NO** |
| aku5 | Player_UpdateAim | zoom > 0x190 sin zum suave | **98 pasos** (los mismos de modos_12_2/3) | **NO** |
| ajd1 | Player_UseWeapon | lanzar granada (PVAR_FIRE a ThrowGrenade) | **70 lanzamientos** en las trazas (pot_12_1@2153, pot_12_1_301@808, pot_12_3_303@1050, pot_12_4_304@2210). Con vectores, 16 (azar_12_2@3192, partb_pot_12_1@2153…) | **NO** |
| ajd2 | Player_UseWeapon | usar el saludo | el 7 no está en ningún juego | sí |
| ahe1 | ResetLevelStats (con 2 jugadores) | estadísticas ≠ 0 al reiniciar | corre 898 veces, pero los g_Level* no valen nunca ≠ 0 en ninguna traza (ni con miles de disparos) | sí (corre, equivalente en los datos) |
| agv1 | SoundQueue_Push | cola que pasa de 7 | máximo 6 empujes por corrida (cola 0→6), así que en C nunca da la vuelta. En el port `cola` solo se usa con `&7`, y `&15` da lo mismo con cualquier dato | sí (universal en el port) |
| ahm1 | inl_MinOf (empujón) | ídem ajk1 | ídem ajk1: pot_12_4@6665–6667 | **NO** |

## Las que NO se sostienen (11)

1. **ajc12** (Player_Update, retroceso): recoil ≠ 0 en 30129 pasos (pot_12_1 p1@593). El dato ya está en las trazas de `vectores_t9` (pot_12_1).
2. **ajc14** (Player_Update, Powerups_Update del final): numPowerups > 0 en 24208 pasos (mata2_12_2@1660). Ya está en `vectores_t9` (traza de mata2_12_2).
3. **ajc6** (Player_Update, knock.x de pie): 2003 pasos (pot_12_1@5632). Ya está en `vectores_t9`.
4. **ajc7** (Player_Update, agachado corta el empujón): 134 pasos (pot_12_1@2250 p1). Ya está en `vectores_t9`.
5. **ajc9** (Player_Update, zum del francotirador): PL_SCOPE en 98 pasos (modos_12_2@57). Ya está en `vectores_t9/modos_12_2`.
6. **aku5** (Player_UpdateAim, zoom > 0x190 sin suave): 98 pasos (modos_12_2/3). Ya está en `vectores_t9/modos_12_2`.
7. **ajd1** (Player_UseWeapon → ThrowGrenade con PVAR_FIRE): 70 lanzamientos en las trazas, 16 con vectores de ThrowGrenade. En la traza de `vectores_t9/pot_12_1`@2153; los vectores están en t9b/partb y t9f.
8. **ajo2** (Player_SelectWeapon, PVAR_EMPTY): corre en cada cambio de arma, 487 llamadas con vectores (367 con cargador 0). Ya está en `vectores_t9/*/vectores/Player_SelectWeapon.txt`.
9. **ajk4** (choques con muertos): muerto y vivo a ≤ 200 en 400 pasos (mata2_12_2@1663). Ya está en la traza de `vectores_t9/mata2_12_2`. Supuesto: en LEVEL2P no hay cámara de la muerte (`esc.camara` None), como dice el comentario de mundo.rs:491.
10. **ajk1** (tope del empujón 50): empujón 0x368547 > 0x320000 en pot_12_4@6665–6667, con Player_OnTouch llamado en esos pasos. La traza está en `vectores_t9/pot_12_4`, pero no hay vectores de Player_OnTouch de esa corrida: confirmarlo con vector necesita extraerlos (pasos 6665–6667).
11. **ahm1** (inl_MinOf del empujón sin tope): la misma condición y el mismo sitio que ajk1.

Las que se sostienen solo con matiz: **ajo1** y **ahe1** (la rama corre, pero da lo mismo con los datos que hay), **agv1**, **akt3** y **m3e** (equivalentes para cualquier dato) y **ajn4** (cerrada solo donde hay vectores de Player_Fire).

**Se sostienen 51 de 62.**
