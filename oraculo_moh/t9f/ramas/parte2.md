# Barrido de ramas, parte 2: `src/level2p/powerup.c` (41 funciones)

Solo lectura. Port en HEAD `a367122` (los `crates/` no tienen cambios; `tools/oraculo/tests/t9_recogibles.rs` tiene en el
árbol un cambio SIN COMMIT en `powerups_update` y `powerups_show_list`: se indica donde importa). Datos: las 68 carpetas
de `vectores_t9` (ya incluyen `toma_12_2_633` y `pausa_12_5_2075`; `carpetas()` salta las copias de `t9f\ven`) y las
trazas de `vectores_t9/*/*.traza.txt` y `t9e/pila/*/tramo.traza`.

Guiones (en esta carpeta): `ramas_lib.py` (lector de vectores), `cuenta2.py` (ramas por función con los filtros de cada
prueba; salida `cuenta2_salida.txt`, `cuenta2.json`; `cuenta2_Powerup_OnTouchDrop_*.json` es la segunda pasada con el
truco de las `tipo_*` corregido), `traza_eventos.py` (eventos en las trazas: `traza_eventos_salida.txt`),
`llamadas_coinciden.py` (coincidencias en `<g>.llamadas.txt`), `drop_detalle.py` (palabras del recogible que compara
`player_drop_powerup`), `mut2.py` (100 mutaciones), `verif_mut2.py` (cada OLD está una sola vez en HEAD: 100 OK).

«n/m» = llamadas comparadas que toman la rama / llamadas comparadas. «Nunca en el nativo» quiere decir: 0 en los
vectores (que llevan TODAS las llamadas distintas mientras no pasen de 300) y 0 en trazas/llamadas de todas las corridas.
Hechos generales que valen para varias funciones:
- `Powerup_ShowRefused`: 0 llamadas en las 52 `cobertura.txt` y en ningún `llamadas.txt`. Ningún rechazo de OnTouch
  (Grant NULL, dueño muerto) pasa nunca en el nativo.
- `Powerup_Grant` con tiempo positivo (los dos vivos): 0 en vectores y 0 en todas las trazas (evento GA). Todas las
  concesiones nativas (39 en trazas, 16 en vectores, incluida la de `toma_12_2_633`, que sale con −1200 porque el que
  murió sigue muerto) empiezan en pausa.
- Ningún jugador llega a 3 potenciadores (G3 = 0), ninguno renueva uno que ya tiene (GR = 0) y nunca tienen los dos
  FORCE a la vez (FF = 0).

---

## Powerup_Update (powerup.c:9) — OK
- Ramas C: timer == −1 → nada (trivial); B1 timer != −1 → descuenta; B2 llega a 0 → `Powerup_Taken` (B2a borra si
  respawn −1, B2b esconde).
- Prueba `t9_recogibles::powerup_update`: solo llamadas con `obj.ctl` tipado (`recogible_ctl`); compara timer, borrado
  y escondido (`comparar_paso`).
- Cuentas: 6834 comparadas; B1 11/6834 (todas `caduca_12_1_301`, 1795-1806); B2 1 (`caduca_12_1_301:1805`, B2a).
  B2b: 0, y nunca en el nativo: los 30 `Powerup_Taken` desde `Powerup_Update` de los vectores tienen respawn −1 (lo que
  se suelta); los de mapa (salud, munición) tienen vida −1 y no caducan.
- Delegado `Powerup_Taken`: comparado (lista vacía / timer / escondido).
- Mutaciones: bpu1, bpu2.

## Powerup_UpdateFalling (powerup.c:27) — OK
- Ramas: paso % 32 != 0 → solo `Powerup_Update` (trivial); B1 paso % 32 == 0 y hay suelo → se posa a 6, onUpdate =
  `Powerup_Update`; sin suelo → sigue cayendo; siempre `Powerup_Update` (delegado).
- Pruebas `powerup_update_falling` (cae y altura; timer si tipada) y `powerup_update_falling_partida`.
- Cuentas: 5146 comparadas; buscan suelo 15; B1 se posa 13 (`caida_12_1_301:32`…); sin suelo 2
  (`caida_12_1_301:32`, `toma_12_2_633:640`).
- Delegado `Powerup_Update`: se compara el timer (4846 tipadas), pero siempre con timer −1: 0 llamadas que caen con vida
  que cuenta, y nunca en el nativo (evento F2 = 0 en todas las trazas: lo que se suelta siempre encuentra suelo al
  crearse). La rama que cuenta la cubre `powerup_update` (mismo `paso_recogibles`).
- Mutaciones: bpf1, bpf2, bpf3 (y bpu1 para el delegado).

## Powerup_UpdateHidden (powerup.c:43) — POBRE-RAMA
- Ramas: B1 descuenta (siempre); B2 llega a 0 → onUpdate `Powerup_Update`, se dibuja, timer = life, choca.
- Prueba `powerup_update_hidden` (tipadas; `comparar_paso`).
- Cuentas: B1 3912/3912; **B2 0/3912**.
- En el nativo pasa 139 veces (traza: onUpdate `Powerup_UpdateHidden` → `Powerup_Update`): p. ej. `mata2_12_3` pasos
  1650, 1838, 3784, 5727 (corrida con `PickupCtl` tipado); `pot_12_1` 1670, 1678, 1681…; `pot_12_1_301` 1640, 2099…;
  `azar_12_1` 2711, 3342. Se puede sacar con `--vectores-ctl --vectores-pasos 1650-1650` en `mata2_12_3`.
- Mutaciones: bph1, bph2 (bph2 hoy sobrevive).

## Powerup_ShowRefused — no está en la lista (ver «hechos generales»: nunca se llama).

## Powerup_Announce (powerup.c:69) — OK
- Ramas: B1 inList → x, y + (numPowerups − 1)·10; B2 sin inList → (0x8C, 0x12); B3 announceSnd ≥ 0 → voz; B4 kind < 3
  tono 0x10000; B5 tono 0x8000. Text_RemoveById: presentación.
- Prueba `powerup_announce`: el sitio del texto (si encuentra la entrada de `g_Texts` con el nombre) y la voz (siempre).
- Cuentas (179 comparadas): B1 16 (texto comparado 16); **B1 con numPowerups != 1 (la única que distingue el
  desplazamiento): 1** (`pausa_12_5_2075:2075`); B2 163 (143 con texto); B3 179; B4 162; B5 17.
- Delegados: `Text_AddFading` (comparado x, y), `Sound_Play` (comparado banco, muestra, tono).
- Mutaciones: ban1 (solo la caza `pausa_12_5_2075`), ban2, ban3, ban4, ban5.

## Powerup_Taken (powerup.c:101) — OK
- Ramas: B1 respawn −1 → `Obj_Delete`; B2 se esconde con timer = respawn, collideMask 0.
- Prueba `powerup_taken`. Cuentas: 209 comparadas; B1 48; B2 161.
- Mutaciones: bta1, bta2.

## Powerup_CanTake (powerup.c:113) — OK
- Ramas: B1 vuelve 1; B2 vuelve 0 (muerto/borrado/roto). Prueba `powerup_can_take` (`puede_coger`).
- Cuentas: 3682; B1 3064; B2 618. Mutaciones: bct1, bct2.

## Powerup_OnTouchHealth (powerup.c:118) — OK
- Ramas: CanTake falla (trivial); salud llena → 0 (rechazo); B1 suma y Taken; B2 tope 0x200000.
- Prueba `powerup_on_touch_health` (vuelta, salud; timer del Taken si respawn tipado; salta las sin clase).
- Cuentas: 2953; llena 2943; B1 10 (8 con respawn tipado); B2 7 tipadas (+1 sin tipar).
- Delegados: Taken comparado (timer, 8); `Powerup_Announce` no se compara aquí (sí en `powerup_announce`).
- Mutaciones: bhe1, bhe2, bhe3, btk1.

## Powerup_OnTouchAmmo (powerup.c:145) — OK
- Ramas: CanTake (trivial); B1 ranura con el arma → `Player_AddAmmo`; sin ranura → Fatal (inalcanzable).
- Prueba `powerup_on_touch_ammo` (vuelta, munición de todas las ranuras). Cuentas: B1 151/151, la munición cambia en
  las 151.
- Delegados: AddAmmo comparado; Taken solo como «lo coge»; Announce no se compara aquí.
- Mutaciones: bam1, btk1.

## Powerup_OnTouchDrop (powerup.c:168) — POBRE-RAMA
- Ramas: CanTake (trivial); B1 CHEAT_DROPS → obj3 = dueño; B2 obj3 muerto → ShowRefused, 0; B3 AddAmmo ×4; B4
  Announce(obj3) (con truco, el dueño); Taken.
- Prueba `powerup_on_touch_drop` (`on_touch_potenciador`): vuelta, potenciadores, munición/cargador/ranura de los dos,
  a quién se anuncia, g_PushDir, semilla.
- Cuentas: 176; vivas 1 (`suelta_12_2:1660`, sin truco): B3 1 (3 ranuras cambian); **B1 0, B4 con truco 0, B2 0**.
- Nativo: cogido con truco en el paso 3528 de `pila_12_5` (`llamadas.txt` de `expira_12_5_2729`, `expira_12_5_3167` y
  `pausa_12_5_2075`: OnTouchDrop=2, Taken=1, Announce=1, cheatsOn=1) → `--vectores-pasos 3528-3528` sobre esa grabación
  (B4 solo discrimina si el que lo toca no es el dueño: en `suelta_12_2:1660` lo es).
  B2 nunca (ShowRefused 0).
- Mutaciones: bdr1, bdr2, bdr3, bdr4, btk1.

## Powerup_OnTouchFireRate / Achilles / Ricochet / DamageUp / Freeze / Slow / Force / Blink (powerup.c:199-497) — OK
- Ramas (iguales): CanTake (trivial); B1 Grant != NULL → Announce(inList) + Taken, 1; B2 Grant NULL → ShowRefused, 0
  (rechazo; nunca en el nativo).
- Prueba `on_touch_potenciador`: listas y parámetros de los dos jugadores, armas, a quién se anuncia, g_PushDir,
  semilla.
- B1 (vivas aceptadas / llamadas): FireRate 1/111 (`mata2_12_2:4658`); Achilles 1/2 (`mata2_12_5:1546`); Ricochet 1/15
  (`rebote_12_2:1661`); DamageUp 2/69 (`mata2_12_5:4594`, `recoger_12_3:4937`); Freeze 1/113 (`parado_12_2:1659`); Slow
  1/11 (`lento_12_2:1673`); Force 1/33 (`mata2_12_2:1660`); Blink 1/2 (`muere1_12_2:1597`). Todas en pausa (tiempo
  negativo): la rama viva de Grant no la ejercita ninguna (ver Powerup_Grant).
- Delegados: Grant comparado (listas, parámetros; Force: g_PushDir y semilla); Taken como «lo coge»; ShowList no
  (presentación).
- Mutaciones: bfr1, bac1, bri1, bdu1, bfz1, bsl1, bfo1, bbl1 (el Grant de su clase va al otro jugador); brf1 (B2);
  btk1.

## Powerup_OnTouchReverse (powerup.c:421) — EFECTO-NO-COMPARADO
- B1 1/44 (`mata2_12_5:2905`); B2 nunca.
- Delegado `Powerup_Grant` → `CtlLoadSchemeAltered(…, 1)`: `on_touch_potenciador` no mira los mandos y `powerup_grant`
  solo `mandos.is_some()`; los mandos normales en vez de al revés pasan (bgr12).
- Mutaciones: brv1, bgr12, btk1.

## Powerup_OnTouchRandom (powerup.c:441) — EFECTO-NO-COMPARADO
- B1 2/65 (`pausa_12_5_2075:2075`, `recoger_12_2:1417`); B2 nunca.
- Delegado `CtlLoadSchemeAltered(…, 2)`: se compara solo lo que gasta de `rand` (semilla); qué mandos guarda el port no
  (bgr15 sobrevive: gasta el rand y deja REVES).
- Mutaciones: brn1, bgr13, bgr15, btk1.

## Powerup_OnTouchSwapAmmo (powerup.c:321) — POBRE-RAMA
- Ramas: CanTake (trivial); B1 truco → me = dueño; B2 me muerto → ShowRefused; B3 cargador mayor; B4 reserva mayor; B5
  me sin munición en la mano (−1) → Holster; B6 el otro → Holster; si no, UpdateAmmoText (presentación); Announce(me),
  Taken.
- Cuentas: 45; viva 1 (`cambio_12_2:1608`, con truco): B1 1 pero el que lo toca es el dueño (hPlayer == player), así
  que el cambio a dueño no se nota (bsw1, bsw6 sobreviven): **B1 discriminante 0**; B3 1, B4 1; **B5 0, B6 0, B2 0**.
- Nativo: B5/B6 nunca (ningún `Player_HolsterWeapon` en un paso con `Powerup_OnTouchSwapAmmo`; el único aceptado de todas
  las corridas es el de `cambio_12_2:1608`, así que tampoco hay uno con dueño != el que lo toca); B2 nunca.
- Delegados: Holster se compararía (`cambiando`), pero no pasa; Announce(me) comparado.
- Mutaciones: bsw1, bsw2, bsw3, bsw4, bsw5, bsw6, btk1.

## Powerup_InitHealth (powerup.c:500) — OK
- Ramas: B1 life = −1 y u.health = 0x200000 >> (8 − param) (una sola rama).
- Prueba `t9_level2p::powerup_init_health` (u.health). Cuentas: 205/205.
- life = −1: no lo compara esta prueba; sí `pickup_create` (350 creaciones con `ctl.timer` −1 tipado).
- Mutaciones: bih1, bih2 (bih2 la caza `pickup_create`, no esta prueba).

## Powerup_InitAmmo (powerup.c:510) — POBRE-RAMA
- Ramas: B1 el arma está → u.ammo, life −1; B2 no está → life 0, respawn −1 (no se crea).
- Prueba `powerup_init_ammo` (si se crea; u.ammo con la clase; la life −1 del port no se compara aquí).
- Cuentas: B1 410/410; **B2 0/410**, y nunca en el nativo (las 443 llamadas nativas son 410 distintas, todas B1, también
  en `modos_12_1…5`, que prueban los cinco juegos de armas).
- Mutaciones: bia1, bia2, bia3 (B2), bia4 (life −1 de la munición: la caza `pickup_create`).

## Powerup_InitFireRate / Achilles / Ricochet / DamageUp / SwapAmmo / Freeze / Slow / Reverse / Random / Force / Blink (powerup.c:534-625) — OK
- Una rama cada una (time = 0x4B0/0x708/0x258 y, FireRate/DamageUp/Slow/Force, param); SwapAmmo está vacía.
- Prueba `powerup_init_potenciadores` (duración y parámetro de la clase; SwapAmmo: sin mem y `duracion() == 0`).
- Cuentas: FireRate 4, Achilles 4, Ricochet 2, DamageUp 5, SwapAmmo 3 (vacías), Freeze 5, Slow 2, Reverse 3, Random 6,
  Force 4, Blink 1.
- Mutaciones: bif1, biac1, biri1, bidu1, bisw1, bifz1, bisl1, birv1, birn1, bifo1, bibl1; bip1 (param).

## Powerup_InitWeaponAmmo (powerup.c:628) — OK
- Ramas: life 0/respawn −1 siempre; B1 arma en ranuras → `g_Weapons[w].ammo = kind->ammo`; si no, nada.
- Prueba `powerup_init_weapon_ammo` (mem `g_Weapons[].ammo` frente a `esc.armas`). Cuentas: 460; B1 con cambio de
  `g_Weapons` comparado 183 (las otras 277 no cambian el valor o no tienen el arma: no comparan nada).
- Mutación: biw1.

## Player_DropPowerup (powerup.c:650) — EFECTO-NO-COMPARADO
- Ramas: B1 truco → `rand() & 0x1F` y la tabla; B2 sin truco → PICKUP_DROP; B3 g_pDropOwner alterna; B4 primero = rival;
  B5 modelo según dueño (truco); B6 DROP: ammo + clip > 0 → `qc->ammo[i]`, `slots[i] = i`; B7 si no, 0; B8 ranuras ≥
  g_SlotCount a 0.
- Prueba `t9_partida::player_drop_powerup`: semilla, si crea, pos y, si el `PickupCtl` se ve, index, model, hPlayer,
  timer.
- Cuentas (49): B1 43 (semilla 39; index 16 con ctl visible); B2 6 (index comparado 4: `azar_12_1:2507`,
  `azar_12_2:3292`, `azar_12_4:1651`, `azar_12_5:2579`); B3 17 (hPlayer comparado 9); B4 32 (hPlayer 11); B5 modelo
  comparado 16 (truco y ctl visible).
- **B6/B7/B8: la munición y las ranuras del `DropCtl` no se comparan** (el port las guarda en `Recogible::suelta`). En
  el nativo están en la mem de la llamada (9-12 palabras del ctl escritas en `azar_12_1:2507`, `azar_12_4:1651`,
  `azar_12_5:2579`…). `powerup_on_touch_drop` lee el `DropCtl` del nativo, no el del port.
- Mutaciones: bdp1…bdp5, bdp8; bdp6, bdp7 (hoy sobreviven).

## Powerups_ShowList (powerup.c:775) — OK
- Ramas por entrada: B1 time < 0 gris; B2 time ≤ 200 apagándose; B3 claro.
- Prueba `powerups_show_list` (app::lista_potenciadores frente a los textos). Cuentas (39): B1 16, B2 6, B3 11 entradas.
- Mutaciones: bsh1, bsh2, bsh3 (en `crates/app/src/hud.rs`).

## Powerup_Grant (powerup.c:833) — POBRE-RAMA (y EFECTO-NO-COMPARADO en REVERSE/RANDOM)
- Ramas: B1 bueno → dueño; B2 malo → rival; B3 ya lo tiene → renueva; B4 nuevo → numPowerups++; B5 i ≥ 4 → NULL; switch
  por clase (parámetros, CtlLoadSchemeAltered, SetPushDir); B6 alguno muerto → tiempo negativo; B6' los dos vivos →
  positivo; ShowList.
- Prueba `powerup_grant`: a quién, listas y parámetros de los dos, g_PushDir, semilla; mandos solo `is_some`.
- Cuentas (16): B1 9; B2 7; dueño = hPlayer distinto del que lo toca en 3 (`mata2_12_5:4594`, `mata2_12_5:2905`,
  `pausa_12_5_2075:2075`: bgr16); B4 16 (con lista no vacía 1: `pausa_12_5_2075:2075`); B6 16; parámetros: fireShift 1,
  damageUpShift 2, damageDownShift 1 (`toma_12_2_633:633`), slowShift 1; FORCE g_PushDir 1; REVERSE 1; RANDOM 2.
  **B3 0, B5 0, B6' 0**: las tres nunca en el nativo (trazas: GR = 0, G3 = 0, GA = 0).
- Delegados: CtlLoadSchemeAltered no comparado (REVERSE: bgr12; RANDOM: bgr15); SetPushDir y rand sí; ShowList no
  (presentación).
- Mutaciones: bgr1…bgr16.

## Powerup_Expire (powerup.c:957) — POBRE-RAMA
- Ramas: powerFlags &= ~bit (el port no tiene banderas: no modelado); B1 REVERSE/RANDOM → esquema del jugador; B2 FORCE
  sin FORCE en el otro → SetPushDir(0); B3 FORCE con FORCE en el otro → nada.
- Prueba `powerup_expire` (mandos a None, g_PushDir). Cuentas (10): B1 4; B2 1 (`mata2_12_2:2913`); **B3 0**, nunca en
  el nativo (FF = 0).
- Mutaciones: bex1, bex2, bex3.

## Powerups_Pause (powerup.c:1008) — OK (por una llamada)
- Ramas: B1 numPowerups > 0 y time > 0 → negativo; any → ShowList (presentación).
- Prueba `t9_partida::powerups_pause` (`DelJugador::pausar`). Cuentas (49): B1 **1** (`pausa_12_5_2075:2075`, FIRE…
  BLK 1038 → −1038); las otras 48 con la lista vacía. En las trazas la única pausa con algo que corre es la del paso
  2075 de `pila_12_5` (evento P).
- Delegación desde `Player_StartDeath` (`empezar_muerte` → `pausar` del rival): `player_start_death` no compara las
  listas (bpa2).
- Mutaciones: bpa1, bpa2.

## Powerups_Resume (powerup.c:1030) — OK
- Ramas: B1 time < 0 → positivo; flip → ShowList. Prueba `powerups_resume`. Cuentas (417): B1 11 (`mata2_12_2:1713`…).
- Delegación desde `Player_Reset` al rival (`reiniciar_potenciadores`): `player_reset` solo compara la lista del que
  vuelve (bre2).
- Mutaciones: bre1, bre2.

## Powerups_Update (powerup.c:1052) — EFECTO-NO-COMPARADO (en HEAD)
- Ramas: B1 time ≥ 0 → descuenta; B2a llega a 0 / B2b flag → Expire y el último al hueco; B3 time == 200 → ShowList
  (presentación, no modelada).
- Prueba `powerups_update`. Cuentas (7917): con lista 49; B1 35; B2a 3 (`expira_12_2_1891:1891` REVERSE,
  `expira_12_5_2729:2729` RANDOM con dos, `expira_12_5_3167:3167` BLINK); B2b 1 (`expira_12_2_1292:1291`).
- «El último al hueco» con dos no se distingue de correr la lista (bus4 solo lo caza la prueba unitaria `sim`).
- Delegado Powerup_Expire: en HEAD no se compara (ya sabido; bus5). El cambio sin commit de `t9_recogibles.rs` sí
  compara mandos y g_PushDir después (cazaría bus5 con las de REVERSE/RANDOM).
- Mutaciones: bus1…bus5.

---

## Resumen

- OK: 31 — Powerup_Update, UpdateFalling, Announce, Taken, CanTake, OnTouchHealth, OnTouchAmmo, OnTouchFireRate,
  OnTouchAchilles, OnTouchRicochet, OnTouchDamageUp, OnTouchFreeze, OnTouchSlow, OnTouchForce, OnTouchBlink,
  InitHealth, las 11 Init de potenciadores, InitWeaponAmmo, ShowList, Pause, Resume.
- POBRE-RAMA: 6 — UpdateHidden, OnTouchDrop, OnTouchSwapAmmo, InitAmmo, Grant, Expire.
- EFECTO-NO-COMPARADO: 4 — OnTouchReverse, OnTouchRandom, Player_DropPowerup, Powerups_Update.

Mutaciones que se espera que sobrevivan hoy: bph2, bdr1, bdr2, bdr4, bsw2, bsw5, brf1, bia3, bdp6, bdp7, bgr3, bgr5,
bgr7, bgr12, bgr15, bex3, bsw1, bsw6, bpa2, bre2, bus4 (salvo `sim`), bus5 (en HEAD).
