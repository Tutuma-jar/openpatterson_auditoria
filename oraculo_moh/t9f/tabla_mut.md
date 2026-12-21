| función | id | cambio | resultado | por qué |
|---|---|---|---|---|
| 63ee0eb | e0m | el desvío solo en el modo 1 | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Announce B1 | ban1 | con inList, 11 por potenciador en vez de 10 | FALLA (ae603ac) | falla `powerup_announce` |
| Announce B1/B2 | ban2 | inList al reves | FALLA (ae603ac) | falla `powerup_announce` |
| Announce B3 | ban3 | sin voz aunque announceSnd >= 0 | FALLA (ae603ac) | falla `powerup_announce` |
| Announce B4 | ban4 | tono de las clases 0-2 0x10001 | FALLA (ae603ac) | falla `powerup_announce` |
| Announce B5 | ban5 | tono de los potenciadores 0x8001 | FALLA (ae603ac) | falla `powerup_announce` |
| CanTake B1 | bct2 | el vivo no puede coger | FALLA (ae603ac) | falla `powerup_can_take` |
| CanTake B2 | bct1 | el muerto tambien puede coger | FALLA (ae603ac) | falla `powerup_can_take`, `powerup_on_touch_achilles`, `powerup_on_touch_air` |
| Compartment_LoadNow | akl1 | el archivo del compartimento siguiente | FALLA (ae603ac) | falla `compartment_load_now`, `decals_reset`, `inl_ladder_check` |
| CtlAxisSetStick | agc6 | el esquema 1 con el cabeceo y el giro cambiados de stick; esperado mata (efectos 0 y 1) | FALLA (f088c7e) | falla `ctl_axis_set_stick` |
| CtlLoadSchemeAltered efecto 1 | agc3 | el cabeceo sin invertir (flip false); esperado mata (mata2_12_5 paso 2905) | FALLA (f088c7e) | falla `ctl_axis_set_stick`, `ctl_digital_set_buttons` |
| CtlLoadSchemeAltered efecto 2 | agc1 | lateral con el eje 3 da L1/R1 en vez de arriba/abajo | PASA (ae603ac) | strafeAxis 3 en 0 de 2 barajados |
| CtlLoadSchemeAltered efecto 2 | agc2 | lateral con los ejes 0/1 da izquierda/derecha en vez de L1/R1 | PASA (ae603ac) | strafeAxis 0/1 en 0 de 2 |
| CtlLoadSchemeAltered efecto 2 | agc4 | la cruceta de los ejes verticales/horizontales al revés; esperado mata | FALLA (f088c7e) | falla `ctl_digital_set_buttons` |
| CtlLoadSchemeAltered efecto 2 | agc5 | el cabeceo puede repetir el eje lateral; esperado mata si alguna semilla repite (sticks y semilla de después) | FALLA (f088c7e) | falla `ctl_axis_set_stick`, `ctl_digital_set_buttons`, `ctl_load_scheme_altered` |
| DropPowerup | bdp8 | hPlayer del recogible es el que muere | FALLA (ae603ac) | falla `player_drop_powerup` |
| DropPowerup B1 | bdp1 | rand() & 0x0F en vez de & 0x1F | FALLA (ae603ac) | falla `player_drop_powerup` |
| DropPowerup B2 | bdp2 | sin truco suelta otra clase | FALLA (ae603ac) | falla `player_drop_powerup`, `player_start_death` |
| DropPowerup B3 | bdp3 | el dueno no alterna | FALLA (ae603ac) | falla `player_drop_powerup`, `player_start_death` |
| DropPowerup B4 | bdp4 | el primer dueno es el que muere | FALLA (ae603ac) | falla `player_drop_powerup`, `player_start_death` |
| DropPowerup B5 | bdp5 | el modelo del otro dueno | FALLA (ae603ac) | falla `player_drop_powerup` |
| DropPowerup B6 | bdp6 | la municion del DropCtl + 1 (ammo + clip) | FALLA (ae603ac) | falla `player_drop_powerup` |
| DropPowerup B7/B8 | bdp7 | las ranuras vacias con 1 de municion | PASA (ae603ac) | la cola (0, 0) de la munición del DropCtl solo se usa para las ranuras de más allá de las armas de la partida (B8), y los cinco juegos de armas tienen 4 ranuras (ammoMax[0..3] puesto en Player_Restart de modos_12_1..5), así que nunca se llega; tampoco la atrapa HEAD, que no cambia `player_drop_powerup` |
| E1 | pwd | Powerups_Update descuenta 2 | FALLA (f088c7e) | falla `powerups_update` |
| E1 | pwr | Powerups_Update con remove | FALLA (f088c7e) | falla `partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco` |
| E1 | pwt | Powerups_Update sin flag | FALLA (f088c7e) | falla `powerups_update` |
| E1 propia | pwe | Powerups_Update no llama a Powerup_Expire | FALLA (f088c7e) | falla `powerups_update` |
| E1 propia | pwk | el que pasa al hueco no se mira en la misma vuelta (sin i--) | FALLA (f088c7e) | falla `partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco` |
| E1 propia | pwp | con flag también descuenta y quita los pausados | FALLA (f088c7e) | falla `player_reset`, `player_respawn` |
| E1 propia | pwz | se acaba al llegar a 1 | FALLA (f088c7e) | falla `powerups_update` |
| E2 | hgj | danar_jugador pasa g.pos y no g.previo | FALLA (f088c7e) | falla `player_on_damage_herida` |
| E2 | hgm | entre jugadores, previo = pos de ahora del atacante | FALLA (f088c7e) | falla `player_on_damage_herida` |
| E2 propia | hge | con explosión, danar_jugador no llama a sumar_herida | FALLA (f088c7e) | falla `player_on_damage_herida` |
| E2 propia | hgv | entre jugadores, previo = dónde estaba la víctima al empezar el paso | FALLA (f088c7e) | falla `player_on_damage_herida` |
| E4 de T9R3 | e1c | girando sin el modo 1 | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Expire B1 | bex1 | REVERSE/RANDOM no devuelven los mandos | FALLA (ae603ac) | falla `powerup_expire`, `powerups_update` |
| Expire B2 | bex2 | FORCE solo deja g_PushDir a 1 | FALLA (ae603ac) | falla `powerup_expire` |
| Expire B3 | bex3 | FORCE no mira si el otro tiene FORCE | PASA (ae603ac) | solo hay una caducidad de FORCE (mata2_12_2@2913), y en ella el otro jugador no tiene nada (powerFlags 0, numPowerups 0 en jugadores.txt): mirar FORCE o AIR da falso igual y g_PushDir pasa a 0; HEAD no cambia t9_recogibles, así que tampoco la atrapa |
| Grant B1 | bgr1 | los buenos van al rival | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_achilles`, `powerup_on_touch_air` |
| Grant B1/B2 | bgr16 | el dueno es el que lo toca y no hPlayer | FALLA (ae603ac) | falla `powerup_on_touch_damage_up`, `powerup_on_touch_random`, `powerup_on_touch_reverse` |
| Grant B2 | bgr2 | los malos van al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_damage_down`, `powerup_on_touch_force` |
| Grant B3 | bgr3 | el de una clase que ya tiene va a una ranura nueva | PASA (ae603ac) | nadie renueva un potenciador que ya tiene: en las 17 llamadas a Powerup_Grant la clase no estaba en la lista (numPowerups queda en 1 en 16 y en 2 en pausa_12_5_2075@2075, donde había BLINK y entra RANDOM); HEAD no cambia t9_recogibles, así que tampoco la atrapa |
| Grant B4 | bgr4 | el nuevo entra el primero en vez de al final | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_random` |
| Grant B5 | bgr5 | NULL ya con 2 ocupadas | FALLA (ae603ac) | falla `partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro` |
| Grant B6 | bgr6 | con uno muerto no empieza en pausa | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_achilles`, `powerup_on_touch_air` |
| Grant B6' | bgr7 | con los dos vivos empieza en pausa | FALLA (ae603ac) | falla `partida::tests::con_el_rival_muerto_se_pausan`, `partida::tests::los_potenciadores_van_al_dueno_o_al_rival_y_caben_cuatro` |
| Grant DAMAGE_DOWN | bgr10 | damageDownShift + 1 | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_damage_down` |
| Grant DAMAGE_UP | bgr9 | damageUpShift + 1 | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_damage_up` |
| Grant FIRE_RATE | bgr8 | fireShift + 1 | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_fire_rate` |
| Grant FORCE | bgr14 | SetPushDir((rand() & 3) + 3) | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_force` |
| Grant RANDOM | bgr13 | mandos al reves sin rand | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_random` |
| Grant RANDOM | bgr15 | gasta el rand de los mandos al azar pero deja los mandos al reves | FALLA (ae603ac) | falla `powerup_grant` |
| Grant REVERSE | bgr12 | CtlLoadSchemeAltered(1) deja los mandos normales | FALLA (ae603ac) | falla `powerup_grant` |
| Grant SLOW | bgr11 | slowShift + 1 | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_slow` |
| InitAchilles | biac1 | dura 0x4B1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitAmmo B1 | bia1 | el arma de u.ammo es la siguiente | FALLA (ae603ac) | falla `recogibles_de_la_escena` |
| InitAmmo B1 | bia2 | u.ammo.count + 1 | FALLA (ae603ac) | falla `powerup_init_ammo`, `powerup_on_touch_ammo` |
| InitAmmo B1 life=-1 | bia4 | la municion caduca (vida 900) | FALLA (ae603ac) | falla `pickup_create` |
| InitAmmo B2 | bia3 | la municion de un arma que no esta tambien se crea | PASA (ae603ac) | la rama B2 de Powerup_InitAmmo (munición de un arma que no está en la partida) no pasa nunca: 0 de 410 llamadas comparadas (443 nativas, también en modos_12_1..5 con los cinco juegos de armas); el log da «0 sin el arma en la partida» |
| InitBlink | bibl1 | dura 0x4B0 en vez de 0x708 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitDamageUp | bidu1 | dura 0x4B1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitFireRate | bif1 | dura 0x4B1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitForce | bifo1 | dura 0x4B1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitFreeze | bifz1 | dura 0x4B0 en vez de 0x258 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitHealth B1 | bih1 | 0x200000 >> (9 - param) | FALLA (ae603ac) | falla `powerup_init_health` |
| InitHealth life=-1 | bih2 | la salud caduca (vida 900) | FALLA (ae603ac) | falla `pickup_create` |
| InitRandom | birn1 | dura 0x4B0 en vez de 0x258 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitReverse | birv1 | dura 0x4B0 en vez de 0x258 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitRicochet | biri1 | dura 0x4B0 en vez de 0x708 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitSlow | bisl1 | dura 0x4B1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitSwapAmmo | bisw1 | el cambio de municion dura 1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| InitWeaponAmmo B1 | biw1 | g_Weapons[w].ammo + 1 | FALLA (ae603ac) | falla `partida_dos_jugadores`, `player_restart` |
| Init{FireRate,DamageUp,Slow,Force} | bip1 | u.fx.param + 1 | FALLA (ae603ac) | falla `powerup_init_potenciadores` |
| LoadExtraObjDefs | age1 | las animaciones de las ObjDef añadidas sin correr el índice | PASA (ae603ac) | las pruebas no miran las animaciones de las ObjDef añadidas: load_extra_obj_defs compara la ruta y cuántas ObjDef hay (g_NumExtraObjDefs), y el índice de animación no lo lleva ningún vector |
| LoadExtraObjDefs | m3f | el .BSD con una ObjDef menos | FALLA (ae603ac) | falla `load_extra_obj_defs`, `player_start_death`, `player_update_dead` |
| Match_CharacterName | agw2 | los dos jugadores con el nombre del personaje 0 | NO APLICADA (ae603ac) | la prueba indexa la tabla ella misma; app no entra en ninguna prueba |
| Match_CharacterName | m3a | el personaje del otro jugador (nombre_personaje) | FALLA (ae603ac) | falla `match_character_name` |
| Match_ReadLimits | ahq1 | el limite de tiempo de la opcion siguiente (g_TimeLimits[g_MultLimit]) | FALLA (f088c7e) | falla `match_read_limits` |
| Match_ReadLimits | ahq2 | sin opcion (rama del port), 3600 pasos en vez de sin limite | PASA (ae603ac) | rama solo del port (sin opción de límite): el nativo siempre lee la opción, ningún vector la recorre |
| Match_ShowResults | aho1 | gana el jugador 1, el locutor dice las voces al reves | PASA (abda022) | las 3 partidas con ganador las gana el jugador 2: la rama de ganar el 1 no sale (aho2, la del 2, falla a abda022) |
| Match_ShowResults | aho2 | gana el jugador 2, el locutor dice las voces al reves | FALLA (abda022) | falla `match_show_results` |
| Match_WeaponSet | agw1 | el juego de armas siempre el 0 al cargar; esperado: match_weapon_set vive (compara la grabación con la vuelta), load_extra_obj_defs mata (modos_12_2..4) | FALLA (f088c7e) | falla `player_throw_grenade`, `player_use_weapon` |
| Muestra | ppn | Powerups_Pause no hace nada | FALLA (f088c7e) | falla `player_start_death`, `powerups_pause` |
| Muestra | pps | Powerups_Pause pone el tiempo a 0 en vez de negarlo | FALLA (f088c7e) | falla `player_start_death`, `powerups_pause` |
| ObjDef_InitFromTSP | akt1 | los hijos de los nodos interiores en orden inverso | PASA (ae603ac) | `obj_def_init_from_tsp` solo compara la vuelta, numVerts y numNormals de las 144 llamadas; el árbol de nodos (los hijos de los interiores y su orden) no lo mira ninguna prueba |
| ObjDef_InitFromTSP | akt2 | una hoja con una cara menos (child[0] de la hoja a sus caras) | PASA (ae603ac) | `obj_def_init_from_tsp` solo compara la vuelta, numVerts y numNormals de las 144 llamadas; las caras de cada hoja (child[0]) no se comparan |
| ObjDef_InitFromTSP | akt3 | una normal menos (numNormals) | PASA (ae603ac) | mutación equivalente con los datos: numNormals vale 0 en las 144 llamadas nativas (y en los 220 .TSP del disco), y 0.saturating_sub(1) sigue siendo 0 |
| Obj_ApproxDistXZ | agd1 | resta la mitad del mayor; esperado mata | FALLA (f088c7e) | falla `obj_approx_dist_xz` |
| Obj_ApproxDistXZ | agd2 | dx sin valor absoluto; esperado mata (dx<0 en 5342) | FALLA (f088c7e) | falla `obj_approx_dist_xz` |
| Obj_Hurt | agh1 | sin POWER_DAMAGE_UP | PASA (ae603ac) | 0 de 256 llamadas con causante con DAMAGE_UP |
| Obj_Hurt | agh2 | POWER_DAMAGE_DOWN un bit de más | PASA (ae603ac) | 0 de 256 |
| Obj_Hurt | agh3 | invulnFrames > 1 en vez de > 0 | PASA (ae603ac) | invulnFrames > 0 en 0 de 256 |
| Obj_Hurt | agh4 | la salud no se queda en 0 al morir; esperado mata (49 muertes) | FALLA (f088c7e) | falla `obj_hurt` |
| Obj_Hurt | agh5 | matarse a sí mismo suma una baja en vez de quitarla (danar_jugador) | FALLA (abda022) | falla `player_on_damage_herida` |
| Obj_Hurt | agh6 | el daño del autor sin sus potenciadores (dano_del_autor) | PASA (ae603ac) | obj_hurt llama a dano_con_potenciadores directamente y no hay potenciadores de daño |
| Obj_UpdateBounds | agb1 | el centro de la esfera por debajo de los pies; esperado mata (player_set_crouching/standing comparan boundLocal.vy con el centro de limites) | FALLA (f088c7e) | falla `partida_dos_jugadores`, `player_set_standing` |
| OnTouch potenciador B2 (Grant NULL) | brf1 | se da por cogido | PASA (ae603ac) | el rechazo por Grant NULL no pasa nunca: Powerup_ShowRefused tiene 0 llamadas en todos los llamadas.txt, y las 42 de Powerup_Grant dan un potenciador; los rechazos que ve la prueba son con el que lo toca muerto (CanTake), antes de esta rama |
| OnTouch* | btk1 | no llaman a Powerup_Taken (el recogible se queda a la vista) | FALLA (ae603ac) | falla `powerup_on_touch_achilles`, `powerup_on_touch_air`, `powerup_on_touch_ammo` |
| OnTouchAchilles B1 | bac1 | ACHILLES va al rival del dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_achilles` |
| OnTouchAmmo B1 | bam1 | da 1 de municion de mas | FALLA (ae603ac) | falla `powerup_on_touch_ammo` |
| OnTouchBlink B1 | bbl1 | BLINK va al rival del dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_blink` |
| OnTouchDamageUp B1 | bdu1 | DAMAGE_UP va al rival del dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_damage_up` |
| OnTouchDrop B1 | bdr1 | el truco no cambia a quien se anuncia ni de quien se mira la muerte | PASA (ae603ac) | el truco solo cambia algo si el dueño no es el que lo toca: en las 2 llamadas aceptadas de Powerup_OnTouchDrop (suelta_12_2@1660, suelta_12_5_3528@3528) ctl.hPlayer = other.handle = 0x50004, así que a == i |
| OnTouchDrop B2 | bdr2 | con el dueno muerto tambien se coge | PASA (ae603ac) | el dueño muerto no pasa nunca: Powerup_ShowRefused 0 llamadas en todas las corridas; de las 178 llamadas, 176 fallan antes por el que lo toca muerto y las 2 aceptadas tienen dueño = el que lo toca, vivo |
| OnTouchDrop B3 | bdr3 | Player_AddAmmo da 1 de mas por arma | FALLA (ae603ac) | falla `powerup_on_touch_drop` |
| OnTouchDrop B4 | bdr4 | se anuncia al que lo toca aunque haya truco | PASA (ae603ac) | anunciar al dueño o al que lo toca solo se distingue si no son el mismo: en las 2 llamadas aceptadas de OnTouchDrop ctl.hPlayer = other.handle (0x50004); el log da «0 anunciados al otro» |
| OnTouchFireRate B1 | bfr1 | FIRE_RATE va al rival del dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_fire_rate` |
| OnTouchForce B1 | bfo1 | FORCE va al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_force` |
| OnTouchFreeze B1 | bfz1 | FREEZE va al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_freeze` |
| OnTouchHealth B1 | bhe1 | suma 1.0 de salud menos | FALLA (ae603ac) | falla `powerup_on_touch_health` |
| OnTouchHealth B2 | bhe2 | tope 1.0 por encima de la salud llena | FALLA (ae603ac) | falla `powerup_on_touch_health` |
| OnTouchHealth rechazo | bhe3 | con la salud llena tambien la coge | FALLA (ae603ac) | falla `powerup_on_touch_health` |
| OnTouchRandom B1 | brn1 | RANDOM va al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_random` |
| OnTouchReverse B1 | brv1 | REVERSE va al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_reverse` |
| OnTouchRicochet B1 | bri1 | RICOCHET va al rival del dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_ricochet` |
| OnTouchSlow B1 | bsl1 | SLOW va al dueno | FALLA (ae603ac) | falla `powerup_grant`, `powerup_on_touch_slow` |
| OnTouchSwapAmmo | bsw6 | se anuncia al que lo toca en vez de a me | PASA (ae603ac) | en la única llamada aceptada de Powerup_OnTouchSwapAmmo (cambio_12_2@1608, con truco) ctl.hPlayer = player.handle = 0x50004: me y el que lo toca son el mismo, anunciar a uno u otro da igual |
| OnTouchSwapAmmo B1 | bsw1 | el truco no hace al dueno el que se queda con lo mayor | PASA (ae603ac) | con truco me = dueño, pero en la única llamada aceptada de OnTouchSwapAmmo (cambio_12_2@1608) el dueño es el que lo toca (hPlayer = player.handle), así que quitar el truco no cambia nada |
| OnTouchSwapAmmo B2 | bsw2 | con me muerto tambien se coge | PASA (ae603ac) | me muerto no pasa nunca: Powerup_ShowRefused 0 llamadas; de las 45 llamadas de OnTouchSwapAmmo, 44 fallan antes por el que lo toca muerto y la aceptada tiene me vivo |
| OnTouchSwapAmmo B3 | bsw3 | se queda con el cargador menor | FALLA (ae603ac) | falla `powerup_on_touch_swap_ammo` |
| OnTouchSwapAmmo B4 | bsw4 | se queda con la reserva menor | FALLA (ae603ac) | falla `powerup_on_touch_swap_ammo` |
| OnTouchSwapAmmo B5/B6 | bsw5 | no guarda el arma al quedarse sin municion (-1) | PASA (ae603ac) | nadie queda con −1 en la ranura de la mano: en la única llamada aceptada (cambio_12_2@1608) las municiones tras el cambio son 49/0, 40, 0, 1 y no hay Player_HolsterWeapon; comparar con −2 o −1 da lo mismo |
| Pause B1 | bpa1 | no pausa los que corren | FALLA (ae603ac) | falla `player_start_death`, `powerups_pause` |
| Pause delegada de Player_StartDeath | bpa2 | empezar_muerte no pausa al rival | FALLA (ae603ac) | falla `player_start_death` |
| Pickup_Create | ahp1 | con suelo debajo se posa a 5 del suelo y no a 6 | FALLA (f088c7e) | falla `pickup_create` |
| Pickup_Create | ahp2 | sin ENTITYDEF_RESPAWNS reaparece a los 0 pasos (respawn -1) | FALLA (f088c7e) | falla `pickup_create` |
| Pickup_Create | ahp3 | la municion de un arma que no esta en la partida se crea (life 0 -> NULL) | PASA (ae603ac) | en las 5 partidas todas las municiones que se crean son de armas que hay en la partida (Pickup_Create nunca devuelve NULL por eso) |
| Pickup_CreateForEntity | ahg1 | var5 == 100 no cuenta como de todos los juegos de armas | FALLA (f088c7e) | falla `powerup_init_weapon_ammo` |
| Pickup_CreateForEntity | ahg2 | el juego de armas sin el +1 | FALLA (f088c7e) | falla `pickup_create_for_entity`, `powerup_update_falling_partida`, `spawn_entity_pickup` |
| Pickup_FindKind | ahf1 | el indice de la clase uno menos | FALLA (f088c7e) | falla `pickup_find_kind`, `recogibles_de_la_escena` |
| PlayerApplyOptions | aja1 | crossRangeY de la pantalla partida 0xF -> 0x10 (rama sin ZOOM AIM) | FALLA (ae603ac) | falla `player_apply_options` |
| PlayerApplyOptions | aja2 | rama ZOOM AIM encendida (ZOOM_AIM = true) | FALLA (ae603ac) | falla `player_apply_options`, `player_axis` |
| PlayerAxis | aka1 | el control digital acelera al doble | FALLA (ae603ac) | falla `player_axis`, `player_axis_with`, `player_axis_with_flag` |
| PlayerAxis | aka2 | con el digital a 0 no se lee el stick (CtlAxisValue) | FALLA (ae603ac) | falla `jugador::tests::anda_a_32_y_luego_a_35`, `mundo::tests::huella_dorada` |
| PlayerAxisWith | akw1 | el stick de andar como cabeceo va al revés (CtlAxisValueWith) | PASA (ae603ac) | el stick de andar como cabeceo solo actúa con stick analógico: 1 llamada con stick y *v≠0 (level2p_12_1@308) que `player_axis_with` salta (divergencia declarada del stick), y `partida_dos_jugadores` solo juega grabaciones sin stick |
| PlayerAxisWith/WithFlag | akw2 | el cabeceo digital acelera al doble | FALLA (ae603ac) | falla `player_axis_with`, `player_axis_with_flag` |
| PlayerAxisWithFlag | akw3 | el stick de andar como cabeceo sin apuntar en vez de apuntando | PASA (ae603ac) | la rama solo corre con stick analógico (\|andar\|<127): `player_axis_with_flag` salta las llamadas con stick (26 con *v≠0) y `partida_dos_jugadores` solo juega grabaciones digitales, así que el cabeceo con el stick de andar no se compara nunca |
| PlayerBody_StartDeath | ahk1 | derribado solo con out.vy > 1 | FALLA (ae603ac) | falla `player_start_death` |
| PlayerBody_StartDeath | ahk2 | el impulso del lanzado con tope 999 | PASA (ae603ac) | ningún lanzado llega a 999 de distancia en los datos: el tope de 1000 no se toca |
| PlayerBody_StartDeath | ahk3 | con POWER_AIR la velocidad vertical a la mitad y no a la cuarta parte | PASA (ae603ac) | nadie muere con POWER_AIR en los datos (aire_12_5_2849 es la toma, no una muerte) |
| PlayerBody_StartDeath | ahk4 | muerte de pie, 20..29 da BANIM_DIE_1 en vez de DIE_3 | FALLA (ae603ac) | falla `player_start_death`, `player_update_dead` |
| PlayerBody_StartDeath | ahk5 | lanzado hacia delante y hacia atras cambiados | FALLA (ae603ac) | falla `player_start_death`, `player_update_dead` |
| PlayerBody_UpdateDead | ahb1 | el lanzado hacia delante cae derribado hacia atras | FALLA (f088c7e) | falla `player_update_dead`, `sound_queue_update` |
| PlayerBody_UpdateDead | ahb2 | el lanzado hacia atras cae derribado hacia delante | FALLA (ae603ac) | falla `player_update_dead` |
| PlayerBody_UpdateDead | ahb3 | BANIM_DIE_1 suena un fotograma mas tarde (0x31) | FALLA (ae603ac) | falla `player_update_dead` |
| PlayerBody_UpdateDead | ahb4 | el lanzado que choca con una pared no pasa a la animacion de pared | FALLA (f088c7e) | falla `player_update_dead`, `sound_queue_update` |
| PlayerBody_UpdateDead | ahb5 | BODY_ENDED con la pose 0x27 no pasa a BANIM_BLOWN_BACK_WALL_END | PASA (ae603ac) | la pose 0x27 (lanzado contra la pared) no sale en ningún cuerpo de los datos |
| PlayerBody_UpdateDead | ahb6 | la raiz de cada fotograma suma la mitad en x (root.x << 11) | FALLA (ae603ac) | falla `player_update_dead` |
| PlayerBody_UpdateDead | ahb7 | el sonido de la caida sin inl_Rand(2) | PASA (ae603ac) | player_update_dead no compara los sonidos del cuerpo (la caída), y el azar del port no es el del nativo: cuál de las dos caídas suena queda sin comparar |
| PlayerPitch | akp1 | el cabeceo resta el eje entero en vez de su mitad | FALLA (ae603ac) | falla `player_pitch` |
| PlayerPitch | akp2 | el tope de arriba una unidad menos | FALLA (ae603ac) | falla `player_pitch` |
| PlayerPitchCenter | akq1 | cerca, 5/8 en vez de 3/4 | FALLA (ae603ac) | falla `player_pitch_center` |
| PlayerPitchCenter | akq2 | lejos, 3/4 en vez de 7/8 | FALLA (ae603ac) | falla `player_pitch_center` |
| PlayerScale | aks1 | con PL_SCOPE_MASK el giro a 1/4 en vez de 1/8 | PASA (ae603ac) | PL_SCOPE_MASK con giro no pasa: 53 de 10863 llamadas de PlayerScale llevan SCOPE_MASK y en las 53 v = 0 (>>3 o >>2 de 0 da 0); en jugadores.txt 98 pasos con la mira telescópica, 0 con ctl.yaw cambiando |
| PlayerScale/ScaleAim | aks2 | PL_ON_ENEMY con PL_ENEMY_FAR a 1/8 en vez de 1/4 | FALLA (ae603ac) | falla `player_scale`, `player_scale_aim` |
| PlayerScale/ScaleAim | aks3 | PL_ON_ENEMY cerca sin frenar | FALLA (ae603ac) | falla `player_scale`, `player_scale_aim` |
| PlayerScaleAim | aks4 | el giro a 9/16 (FAST AIM) en vez de 3/8 (PL_SLOW_AIM) | FALLA (ae603ac) | falla `player_scale_aim` |
| Player_AddKills | akk1 | en la espera la baja deja killsBlockUntil en tick+1 | FALLA (ae603ac) | falla `partida::tests::las_bajas_y_el_limite` |
| Player_AddKills | akk2 | una baja positiva no da PL_CAN_TAUNT | FALLA (ae603ac) | falla `player_add_kills` |
| Player_AddKills | akk3 | por debajo de 0 la espera es de 151 | FALLA (ae603ac) | falla `player_add_kills` |
| Player_AddKills | akk4 | el límite de bajas se alcanza con una más (> en vez de >=) | FALLA (ae603ac) | falla `partida::tests::las_bajas_y_el_limite` |
| Player_AddKills | akk5 | suma bajas con la partida acabada | FALLA (ae603ac) | falla `player_add_kills` |
| Player_AimCamera | ajf1 | d 100 en vez de 200 (solo cuenta con cabeceo != 0) | FALLA (ae603ac) | falla `player_aim_camera` |
| Player_CenterCrosshair | akx1 | aimYaw a 3/8 en vez de 3/4 | FALLA (ae603ac) | falla `player_center_crosshair` |
| Player_CenterCrosshair | akx2 | aimPitch a 3/8 en vez de 3/4 | FALLA (ae603ac) | falla `player_center_crosshair` |
| Player_CenterCrosshair | akx3 | crossX en el borde derecho una unidad más | PASA (ae603ac) | el borde derecho no se alcanza: en las 86 llamadas de Player_CenterCrosshair (crossRangeX 64) crossX después va de 208 a 256, ninguna llega a rx+0x100 = 320 |
| Player_Control | akc1 | POWER_SLOW no frena el andar (sin lento) | PASA (ae603ac) | POWER_SLOW no está en ningún paso comparado: powerFlags = 0 (y numPowerups = 0) en los 50726 pasos de jugador de `partida_dos_jugadores` (lento_12_2 lo tiene desde el 1673 pero su acuerdo es 121) |
| Player_Control | akc2 | POWER_FREEZE no para al jugador | PASA (ae603ac) | POWER_FREEZE no está en ningún paso comparado: powerFlags = 0 en los 50726 pasos de jugador de `partida_dos_jugadores` (parado_12_2 lo tiene desde el 1659 pero su acuerdo es 121) |
| Player_Control | akc3 | al dejar de apuntar no vuelve a aimAnchor | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Control | akc4 | apuntando, asomarse con v en vez de v*2 | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Control modos 0/1 | akc5 | con la mira en el borde la vista gira la mitad | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Control modos 0/1 | akc6 | con la mira en el borde de arriba/abajo el cabeceo va al revés | FALLA (8ab5e77) | falla `partida_dos_jugadores` |
| Player_Control modos 0/1 | akc9 | al cambiar de modo no se borra el desvío de la mira | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Control modos >=2 | akc7 | el giro sin PlayerScale | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Control modos >=2 con L3 | akc8 | el cabeceo no vuelve al centro (PlayerPitchCenter) | FALLA (8ab5e77) | falla `partida_dos_jugadores` |
| Player_Fire | ajn1 | cadencia con espera larga >> (k+1) | PASA (ae603ac) | 0 disparos con cadencia |
| Player_Fire | ajn2 | cadencia con espera corta positiva autoFire 2 | PASA (ae603ac) | el potenciador de cadencia no está en ningún disparo: powerFlags con POWER_FIRE_RATE en 0 de 4290 llamadas a Player_Fire (mata2_12_2 lo tiene desde el 4658 sin disparar) |
| Player_Fire | ajn3 | tope del retroceso de los subfusiles 0x20000 | FALLA (ae603ac) | falla `player_use_weapon` |
| Player_Fire | ajn4 | dispara con el cargador a 0 | PASA (ae603ac) | 0 llamadas |
| Player_Fire | ajn5 | no pone PVAR_EMPTY al vaciar el cargador | FALLA (ae603ac) | falla `player_use_weapon` |
| Player_Fire | ajn6 | el modo 8 (AUTOMATICA) no dispara a la mira (alt 0) | PASA (ae603ac) | solo cambia a dónde apunta la bala (alt), y `player_fire` compara clip, autoFire, fireWait y recoilAdd, no la dirección; en `partida_dos_jugadores` ningún disparo da (la salud no baja en ninguno de los 50726 pasos comparados) |
| Player_GetCtlMode | aje1 | silenciada apuntando no es APUNTAR_TIRO | PASA (ae603ac) | arma 9 nunca |
| Player_GetCtlMode | aje2 | saludo apuntando no es APUNTAR_LANZAR | PASA (ae603ac) | arma 7 nunca |
| Player_GetCtlMode | aje3 | francotirador apuntando da APUNTAR_COHETE | FALLA (ae603ac) | falla `player_get_ctl_mode` |
| Player_GetCtlMode | aje4 | automáticas sin apuntar dan TIRO | FALLA (ae603ac) | falla `player_get_ctl_mode` |
| Player_HolsterWeapon | akh1 | no pone switching | FALLA (ae603ac) | falla `player_holster_weapon` |
| Player_HolsterWeapon | akh2 | no suena el arma al guardarla (holsterSnd) | PASA (ae603ac) | `player_holster_weapon` compara PL_HOLSTERING, switching y chan[0].animIdx de las 145 llamadas, no el sonido que queda en g_Voices; el port lo hace en `mundo.rs`, fuera de `guardar` |
| Player_Init | aji1 | salud de la partida una unidad menos | FALLA (ae603ac) | falla `partida_dos_jugadores`, `player_init` |
| Player_Init | aji2 | crossY de la partida distinto | FALLA (ae603ac) | falla `player_init` |
| Player_Init | m3d | crossX dos más a la derecha | FALLA (ae603ac) | falla `player_init` |
| Player_Init | m3e | crossRangeY de la partida a dos, 0x2C | PASA (ae603ac) | la rama de ZOOM_AIM, apagada en el port y en el disco (aja2, que la enciende, falla): el valor que cambia no se usa nunca |
| Player_NewLife | ahn1 | la vida nueva con una unidad de salud menos (obj->health = maxHealth) | FALLA (f088c7e) | falla `player_new_life`, `player_respawn` |
| Player_NewLife | ahn2 | con respawn, no se elige punto de salida en el mapa de partida (Player_PickSpawnPoint) | PASA (ae603ac) | player_new_life llama a reaparecer con la salida del nativo; la elección por el camino de la partida (partida_jugadores) solo corre en partida_dos_jugadores, que acaba antes de la primera muerte |
| Player_NextSlot | ajb1 | no salta las ranuras sin arma (ammo -1) | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_NextSlot | ajb2 | no da la vuelta (se queda en la última) | FALLA (ae603ac) | falla `partida_dos_jugadores`, `player_next_slot` |
| Player_NextSlot | ajb3 | sin ninguna, 0 en vez de -1 | PASA (ae603ac) | 0 llamadas |
| Player_OnDamage | ajl1 | sus propias balas le dan | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_OnDamage | ajl2 | lastHitBy con el tipo + 1 | FALLA (ae603ac) | falla `player_on_damage` |
| Player_OnDamage | ajl3 | knock x90 en vez de x96 | FALLA (08f82f8) | falla `player_on_damage_herida` |
| Player_OnDamage | ajl4 | knockFrames 9 (constante) | FALLA (ae603ac) | falla `player_on_damage` |
| Player_OnDamage | ajl5 | PL_HURT_HARD con el doble de herida | FALLA (ae603ac) | falla `player_on_damage_herida` |
| Player_OnDamage | ajl6 | la explosión divide por 2 cada 256 y no cada 128 | FALLA (ae603ac) | falla `player_on_damage_explosion` |
| Player_OnDamage | ajl7 | la pieza del otro jugador queda gastada y no normal | FALLA (08f82f8) | falla `player_on_damage_herida` |
| Player_OnDamage | ajl8 | el empujón no dura (knockFrames 0) | FALLA (08f82f8) | falla `player_on_damage_herida` |
| Player_OnTouch | ajk1 | tope del empujón 51 en vez de 50 | PASA (ae603ac) | el tope nunca se alcanza |
| Player_OnTouch | ajk2 | separa hasta 600 en vez de 300 | FALLA (ae603ac) | falla `player_on_touch` |
| Player_OnTouch | ajk3 | con dx/dz <= 0 el empujón con el signo de dx > 0 | FALLA (ae603ac) | falla `player_on_touch` |
| Player_OnTouch | ajk4 | los muertos siguen chocando (OBJ_DEAD) | PASA (ae603ac) | `player_on_touch` calcula ella misma la condición OBJ_DEAD y «es el 2» y solo llama al port para `separar`, así que la rama de choques de `mundo.rs` no corre; en `partida_dos_jugadores` nadie muere en los 50726 pasos comparados |
| Player_PickSpawnPoint | agk1 | sin la rama far==0 (ninguno lejos: el primero) | PASA (ae603ac) | far>0 en las 44 llamadas |
| Player_PickSpawnPoint | agk2 | lejos de uno de los dos jugadores basta; esperado mata si alguna llamada tiene un punto lejos de uno y cerca del otro | FALLA (f088c7e) | falla `player_new_life`, `player_pick_spawn_point`, `player_respawn` |
| Player_PickSpawnPoint | agk3 | sin posarlo en el suelo; esperado mata (39 de 44 cambian la altura) | FALLA (f088c7e) | falla `player_new_life`, `player_pick_spawn_point`, `player_respawn` |
| Player_Reset | ajg1 | no reanuda los potenciadores pausados del rival | FALLA (ae603ac) | falla `player_reset` |
| Player_Reset | ajg2 | no reanuda los suyos pausados | FALLA (ae603ac) | falla `player_reset`, `player_respawn` |
| Player_Reset | ajg3 | Powerups_Update sin flag (no acaba los que corren) | FALLA (ae603ac) | falla `player_reset` |
| Player_Reset | ajg4 | no esconde el marcador | FALLA (ae603ac) | falla `player_reset` |
| Player_Respawn | ahw1 | la vuelta de la partida no reinicia los potenciadores (Player_Reset en Player_NewLife) | PASA (ae603ac) | como ahn2: la vuelta por partida_jugadores no corre en ningún paso comparado, y nadie lleva potenciadores al volver en partida_dos_jugadores (0 pasos con potenciadores) |
| Player_Restart | ahr1 | el cargador de cada ranura empieza en 1 (ctl->clip[i] = 0) | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_Restart | ahr2 | alt == -1, la primera de ultimo recurso queda con 1 bala y no con 0 | PASA (ae603ac) | en las 44 vueltas nunca falta el arma de último recurso (alt != -1) |
| Player_Restart | ahr3 | first == -1, la ranura 0 queda con 5 y no con 0 | PASA (ae603ac) | en las 44 vueltas siempre hay una primera arma con munición (first != -1) |
| Player_Restart | ahr4 | CHEAT_AMMO al reves (municion llena sin el truco) | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_Restart | ahr5 | WEAPON_NO_CLIP, el maximo de un arma sin cargador no se pone a 0 | PASA (ae603ac) | ninguna dotación de LEVEL2P lleva un arma sin cargador (WEAPON_NO_CLIP): tras las 94 vueltas de Player_Restart ninguna ranura queda con ammoMax 0 (999 o 99 en todas), así que la rama no cambia nada |
| Player_Restart | m3b | el cargador a 1 en vez de vacío | FALLA (ae603ac) | falla `partida_dos_jugadores`, `player_restart` |
| Player_Restart | m3c | ammoMax 1 para las armas sin cargador | PASA (ae603ac) | como ahr5: ninguna dotación lleva un arma sin cargador, así que lo que se ponga en su ammoMax no sale en ninguna vuelta |
| Player_SelectWeapon | ajo1 | al salir de la mira, zum a la mitad | PASA (ae603ac) | zoom no comparado |
| Player_SelectWeapon | ajo2 | PVAR_EMPTY al revés | PASA (ae603ac) | vars no comparadas |
| Player_SelectWeapon | ajo3 | agachado toma la altura del modelo | FALLA (ae603ac) | falla `player_select_weapon` |
| Player_SelectWeapon | ajo4 | daño del culatazo + 1 | FALLA (ae603ac) | falla `player_restart`, `player_select_weapon` |
| Player_SelectWeapon | ajo5 | no quita PL_AIMING | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_SetCrouching | ahc1 | montado en algo (hParent) tambien cambia la altura | PASA (ae603ac) | nadie va montado en nada (hParent) en LEVEL2P: no hay vehículos ni plataformas |
| Player_SetCrouching | ahc2 | los ejes a la mitad y no a la cuarta parte (SET_SHR 2) | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_SetCrouching | ahc3 | sin padre, el centro de la esfera no baja a los pies | FALLA (f088c7e) | falla `player_set_crouching` |
| Player_SetStanding | ahs1 | la meta del ojo de pie una unidad mas abajo (eyeHeightGoal -0xF0) | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_SetStanding | ahs2 | los ejes de andar y de lado no vuelven a su escala (CtlAxisSetScale SET_RESET) | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_SetStanding | ahs3 | no se quita PL_CROUCHED | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| Player_SetStanding | m3g | sigue agachado (PL_CROUCHED) | FALLA (ae603ac) | falla `partida_dos_jugadores`, `player_set_standing` |
| Player_StartDeath | ahd1 | no pausa los potenciadores del rival (Powerups_Pause(other)) | FALLA (f088c7e) | falla `player_start_death`, `sound_queue_update` |
| Player_StartDeath | ahd2 | no suelta su recogible (Player_DropPowerup) | FALLA (ae603ac) | falla `player_start_death` |
| Player_StartDeath | ahd3 | el grito sin inl_Rand(2) | FALLA (f088c7e) | falla `player_start_death` |
| Player_ThrowGrenade | ajm1 | alemana larga throwDelay 0x10 | PASA (ae603ac) | 0 lanzamientos con la alemana |
| Player_ThrowGrenade | ajm2 | alemana corta throwDelay 0x13 | PASA (ae603ac) | nadie lanza la granada alemana: throwDelay después vale 8 en todas las llamadas de Player_ThrowGrenade que lo cambian (13), ninguna con 0x12 o 0xF (modos_12_2/12_5 la llevan sin lanzarla) |
| Player_ThrowGrenade | ajm3 | siempre lanzamiento corto | FALLA (ae603ac) | falla `player_throw_grenade` |
| Player_ThrowGrenade | ajm4 | granada bajo el suelo sube 16 y no 32 | PASA (ae603ac) | la colocación de la granada (`colocar_granada`) no se compara: `player_throw_grenade` solo cuenta que salga una (Some), y `partida_dos_jugadores` compara a los jugadores, no la granada |
| Player_ThrowGrenade | ajm5 | no vuelve al punto de atrás si hay un objeto en el tramo | PASA (ae603ac) | la vuelta al punto de atrás está en `colocar_granada`, que no se compara: `player_throw_grenade` solo cuenta que salga la granada, y `partida_dos_jugadores` no mira la granada ni nadie pierde salud en sus pasos |
| Player_ThrowGrenade | ajm6 | la granada sale un paso tarde | FALLA (ae603ac) | falla `player_throw_grenade` |
| Player_Update | ajc1 | caída mortal por debajo de 5000 desactivada | PASA (ae603ac) | nadie cae por debajo del mundo: pos.y > 5000 en 0 de los 50726 pasos de jugador comparados por `partida_dos_jugadores` |
| Player_Update | ajc10 | la granada sin ninguna no pasa a la siguiente ranura | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Update | ajc11 | la carga de la granada sube de 2 en 2 | PASA (ae603ac) | la subida de throwCharge en `Armas::antes` solo la corre `partida_dos_jugadores`, que no compara throwCharge ni la granada; `player_throw_grenade` y `player_use_weapon` cargan throwCharge de la llamada y no lo comparan después |
| Player_Update | ajc12 | retroceso baja 0x7FF0 | PASA (ae603ac) | recoil siempre 0 |
| Player_Update | ajc13 | sin recarga automática con el cargador vacío | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Update | ajc14 | Powerups_Update del final no corre | PASA (ae603ac) | nadie tiene potenciadores en los pasos comparados: numPowerups y powerFlags = 0 en los 50726 pasos de `partida_dos_jugadores` (que además no los compara); `powerups_update` llama a `contar_potenciadores` directamente |
| Player_Update | ajc15 | hurtAccum a la cuarta parte por paso | FALLA (ae603ac) | falla `player_on_damage_herida` |
| Player_Update | ajc2 | salto a la mitad | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Update | ajc3 | salto con POWER_AIR a la mitad y no a la cuarta parte | PASA (ae603ac) | ningún salto con POWER_AIR en los pasos comparados (aire_12_5_2849 recorre la toma, no un salto) |
| Player_Update | ajc4 | al agacharse, otra meta del ojo | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Update | ajc5 | el ojo se acerca de 22 en 22 | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_Update | ajc6 | el empujón no suma knock.x | PASA (ae603ac) | el empujón vale 0 en todos los pasos comparados: la salud no baja en ninguno de los 50726 pasos de jugador de `partida_dos_jugadores`, así que no hay knock que sumar |
| Player_Update | ajc7 | agachado no corta el empujón | PASA (ae603ac) | 0 pasos |
| Player_Update | ajc8 | la acción con POWER_BLINK no transporta | PASA (ae603ac) | 0 pasos |
| Player_Update | ajc9 | zum del francotirador distinto | PASA (ae603ac) | zoom no comparado |
| Player_UpdateAim | aku1 | PL_ON_ENEMY con lo que no marca la mira en vez del jugador | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateAim | aku2 | PL_ENEMY_FAR al revés (cerca en vez de lejos) | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateAim | aku3 | el objeto más cercano no acorta el blanco (best != dlen) | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateAim | aku4 | blanco cerca/lejos al revés (aimFrom ojo o boca) | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateAim | aku5 | con mucho zum (>=0x191) la mira sigue marcando enemigos | PASA (ae603ac) | marcar enemigos con mucho zum solo cambia el giro (PlayerScale con ON_ENEMY): en los 98 pasos comparados con la mira telescópica (modos_12_2) ctl.yaw no cambia nunca |
| Player_UpdateAim | aku7 | el rayo de la mira no choca con el escenario (World_TraceLine) | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateAim PL_ANIM_NO_AIM modos 0/1 | aku6 | spin.y sin el cambio del desvío de la mira | FALLA (ae603ac) | falla `partida_dos_jugadores` |
| Player_UpdateDead | ahu1 | vuelve antes con un boton aunque el cuerpo no haya acabado (BODY_ENDED) | FALLA (f088c7e) | falla `player_update_dead`, `sound_queue_update` |
| Player_UpdateDead | ahu2 | la espera de respawnTime un paso mas larga | FALLA (f088c7e) | falla `player_update_dead`, `sound_queue_update` |
| Player_UpdateDead | ahu3 | al pedir la vida nueva el otro no pierde PL_CAN_TAUNT | PASA (ae603ac) | PL_CAN_TAUNT del otro solo cambia en partida_jugadores, que corre en partida_dos_jugadores antes de la primera baja (0 pasos con PL_CAN_TAUNT en 50726: lo he medido y descartado) |
| Player_UseWeapon | ajd1 | a Player_ThrowGrenade sin PVAR_FIRE | PASA (ae603ac) | 0 llamadas con granada |
| Player_UseWeapon | ajd2 | saludo con la condición al revés | PASA (ae603ac) | saludo nunca |
| Player_UseWeapon | ajd3 | a Player_Fire sin PVAR_FIRE | FALLA (ae603ac) | falla `player_use_weapon` |
| Player_UseWeapon | ajd4 | no borra PVAR_FIRE | FALLA (ae603ac) | falla `player_use_weapon` |
| Pose_SlerpQuarter | agq1 | casi iguales copia b en vez de a con un cuarto; esperado mata (1612 cuaterniones) | FALLA (f088c7e) | falla `pose_blend`, `pose_slerp_quarter` |
| Pose_SlerpQuarter | agq2 | lineal con coseno negativo sin cambiar el signo de b; esperado mata (360) | FALLA (f088c7e) | falla `pose_blend`, `pose_slerp_quarter` |
| Pose_SlerpQuarter | agq3 | umbral lineal 100 en vez de 140; esperado mata si algún coseno cae entre 0xF74 y 0xF9C | FALLA (f088c7e) | falla `pose_blend`, `pose_slerp_quarter` |
| Pose_SlerpQuarter | agq4 | slerp con coseno negativo sin negar kb; esperado mata (536) | FALLA (f088c7e) | falla `pose_blend`, `pose_slerp_quarter` |
| Powerup_Announce | m3h | el texto baja 0xB por cada otro de la lista | FALLA (ae603ac) | falla `powerup_announce` |
| Powerup_Update B1 | bpu1 | la vida descuenta 2 por paso | FALLA (ae603ac) | falla `powerup_update` |
| Powerup_Update B2 | bpu2 | Powerup_Taken al llegar a 1 en vez de a 0 | FALLA (ae603ac) | falla `powerup_update` |
| Powerups_Update B1 | bus1 | descuenta 2 | FALLA (ae603ac) | falla `powerups_update` |
| Powerups_Update B2 | bus4 | el hueco se cierra corriendo la lista (no el ultimo al hueco) | FALLA (ae603ac) | falla `partida::tests::al_acabarse_uno_el_ultimo_ocupa_su_hueco` |
| Powerups_Update B2 | bus5 | no llama a Powerup_Expire | FALLA (ae603ac) | falla `powerups_update` |
| Powerups_Update B2a | bus2 | no quita el que llega a 0 | FALLA (ae603ac) | falla `powerups_update` |
| Powerups_Update B2b | bus3 | flag no quita los que corren | FALLA (ae603ac) | falla `powerups_update` |
| Projectile_Create | agj1 | WEAPON_PULL_BACK retrocede la mitad en vez de tres cuartos | PASA (ae603ac) | projectile_create compara daño, vida y rapidez; el retroceso WEAPON_PULL_BACK se ve en la posición del arma, que no sale en los vectores |
| Projectile_Create | agj2 | todo proyectil es del jugador 0 (OBJ2_PLAYER1/2 heredado) | PASA (ae603ac) | de quién es el proyectil solo se ve cuando mata (Obj_Hurt), y player_on_damage_herida construye su proyectil con el dueño del nativo; Projectile_Create del port no se compara por ese camino |
| Radar_Draw | akr1 | los segmentos perdidos (1,1,2) en vez de (1,1,1) | FALLA (ae603ac) | falla `radar_draw` |
| Radar_Draw | akr2 | degradado de la primera mitad con g+2 | FALLA (ae603ac) | falla `radar_draw` |
| Radar_Draw | akr3 | degradado de la segunda mitad con g-4 | FALLA (ae603ac) | falla `radar_draw` |
| ResetLevelStats | ahe1 | no se ponen a cero las estadisticas con dos jugadores | PASA (ae603ac) | ResetLevelStats pasa a «solo en vacío»: con dos jugadores las estadísticas no las lee nadie y ningún vector las saca |
| Resume B1 | bre1 | no reanuda los pausados | FALLA (ae603ac) | falla `powerups_resume` |
| Resume delegada de Player_Reset | bre2 | no reanuda los del rival | FALLA (ae603ac) | falla `player_reset` |
| SetPushDir | agp1 | el empujón de Powerup_Grant 1 a 4 en vez de 2 a 5; esperado: set_push_dir vive (solo las de InitLevel, 0 sobre 0); powerup_grant quizá | FALLA (f088c7e) | falla `powerup_grant`, `powerup_on_touch_force` |
| ShowList B1 | bsh1 | gris 0x21 | FALLA (ae603ac) | falla `powerups_show_list` |
| ShowList B2 | bsh2 | los que se acaban no se apagan (f=0) | FALLA (ae603ac) | falla `powerups_show_list` |
| ShowList B3 | bsh3 | claro 0xC7 | FALLA (ae603ac) | falla `powerups_show_list` |
| SoundQueue_Push | agv1 | la cola da la vuelta en 16 en vez de 8 | PASA (ae603ac) | cola máxima 6: no puede dar la vuelta en ninguna corrida |
| SoundQueue_Push | agv2 | la voz en la entrada siguiente; esperado mata | FALLA (f088c7e) | falla `sound_queue_push` |
| SoundQueue_Update | agu1 | toca un paso tarde (<= en vez de <) | FALLA (ae603ac) | falla `sound_queue_update` |
| SoundQueue_Update | agu2 | retardo de la primera voz uno más; esperado mata (paso 0) | FALLA (f088c7e) | falla `sound_queue_update` |
| SoundQueue_Update | m3i | la cola ve acabada la voz un paso antes | FALLA (ae603ac) | falla `sound_queue_update` |
| SpawnEntityPickup | agn1 | los recogibles de cualquier juego de armas (var5 100) dejan de salir; esperado mata si hay entidades con var5 100 | FALLA (f088c7e) | falla `powerup_init_weapon_ammo` |
| SpawnEntityPickup | agn2 | el recogible sin los ángulos de su entidad; esperado mata | FALLA (f088c7e) | falla `spawn_entity_pickup` |
| Taken B1 | bta1 | sin reaparicion tampoco se borra (se esconde 1) | FALLA (ae603ac) | falla `powerup_taken`, `powerup_update` |
| Taken B2 | bta2 | escondido un paso mas que respawn | FALLA (ae603ac) | falla `powerup_on_touch_health`, `powerup_taken` |
| UpdateFalling | bpf1 | busca suelo en los pasos de resto 1 (no en los multiplos de 32) | FALLA (ae603ac) | falla `powerup_update_falling`, `powerup_update_falling_partida` |
| UpdateFalling B1 | bpf2 | se posa a 5 sobre el suelo en vez de a 6 | FALLA (ae603ac) | falla `powerup_update_falling`, `powerup_update_falling_partida` |
| UpdateFalling B1 | bpf3 | al posarse sigue cayendo (onUpdate no pasa a Powerup_Update) | FALLA (ae603ac) | falla `powerup_update_falling`, `powerup_update_falling_partida` |
| UpdateHidden B1 | bph1 | la reaparicion descuenta 2 | FALLA (ae603ac) | falla `powerup_update_hidden` |
| UpdateHidden B2 | bph2 | al volver, timer = 1 en vez de life | FALLA (ae603ac) | falla `powerup_update_hidden` |
| inl_ApproxLen2 | aha1 | siempre la mitad de z (rama m = x) | FALLA (f088c7e) | falla `inl_approx_len2`, `player_on_touch` |
| inl_ApproxLen2 | aha2 | x sin valor absoluto | FALLA (f088c7e) | falla `inl_approx_len2`, `player_on_touch` |
| inl_DistV | ahv1 | no se intercambia con z (solo se ordenan los dos primeros) | FALLA (f088c7e) | falla `inl_dist_v` |
| inl_DistV | ahv2 | x<y no se intercambia (solo se ordenan los dos ultimos) | FALLA (f088c7e) | falla `inl_dist_v` |
| inl_LadderCheck | agl1 | sin la condición de altura (pos.y >= top); esperado mata (42 llamadas dentro del radio y por encima del tope) | FALLA (f088c7e) | falla `inl_ladder_check` |
| inl_LadderCheck | agl2 | radio al revés (<); esperado mata (264 dentro) | FALLA (f088c7e) | falla `inl_ladder_check` |
| inl_MinOf | ahm1 | el empuje de Player_OnTouch sin tope (a > b) | PASA (ae603ac) | en todos los Player_OnTouch el empuje queda por debajo del tope (a ≤ b): la rama a > b de inl_MinOf no sale |
| inl_ResetPlayer | ajh1 | el cabeceo no vuelve a 0 al reaparecer | FALLA (ae603ac) | falla `inl_reset_player`, `player_reset` |
| inl_Rival | akv1 | el rival es él mismo | FALLA (ae603ac) | falla `inl_rival` |
| inl_SetupPlayer | ajj1 | eyeHeightGoal inicial distinto | FALLA (ae603ac) | falla `inl_setup_player` |
| inl_ToSV | aht1 | y >> 15 en vez de >> 16 | FALLA (f088c7e) | falla `inl_to_sv` |
| propia | e0g | en el modo 0 sin el giro de la vista | FALLA (f088c7e) | falla `partida_dos_jugadores` |
| propia | e0p | en el modo 0 el desvío del cabeceo y no el de la guiñada | FALLA (f088c7e) | falla `partida_dos_jugadores` |

324 mutaciones: 245 FALLA, 1 NO APLICADA, 78 PASA
