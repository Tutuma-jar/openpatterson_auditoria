| función | método | resultado | prueba | commit |
| --- | --- | --- | --- | --- |
| `Debris_Draw` (debris.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Debris_UpdateParts` (debris.c) | V | igual | debris_actualizar (21487 llamadas, todas las de las grabaciones) |  |
| `Debris_Update` (debris.c) | T | arreglado | debris_empiezan_el_paso_siguiente; debris_se_borran; debris_actualizar | c8476ff |
| `Debris_Create` (debris.c) | V | arreglado | debris_crear (418 llamadas, 34 rechazadas en LEVEL2P) | c8476ff |
| `SmokeObj_DrawPuffs` (debris.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SmokeObj_Draw` (debris.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SmokeObj_Update` (debris.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SmokeObj_Create` (debris.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SmokeSource_Update` (debris.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SmokeSource_Create` (debris.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `DelayedSound_Update` (delayed_sound.c) | T | igual | delayed_sound_update (2956 que descuentan y 204 que suenan, con el Sound_Play del nativo; el tono, del Delayed… |  |
| `DelayedSound_Create` (delayed_sound.c) | T | igual | delayed_sound_create (205 llamadas; ninguna con 5 a la vez) |  |
| `inl_DistAbs` (explosion.c) | V | igual | inl_dist_abs |  |
| `inl_SetupSprite` (explosion.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Explosion_Draw` (explosion.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Explosion_UpdateParts` (explosion.c) | V | igual | explosion_actualizar_imagenes (1479 llamadas, todas las de las grabaciones) |  |
| `Explosion_Update` (explosion.c) | T | arreglado | explosion_dano_y_temblor; explosion_luz_y_estelas | 2167477; 28689db |
| `Explosion_OnDelete` (explosion.c) | T | excepción | — (solo libera la memoria del modelo (FreeRenderObject, free) y borra el objeto (SimpleObjectDeleteHand…) |  |
| `inl_SetHitNormal` (explosion.c) | V | igual | inl_set_hit_normal |  |
| `Explosion_Create` (explosion.c) | T | arreglado | explosion_crear (también el largo de las estelas, var0) | 28689db |
| `ScreenFade_Update` (fade.c) | P | igual | fundidos_de_pantalla (38 de InitNewLife, con FundidoVida, y 11 de la muerte, con el contador del juego, avanza… |  |
| `ScreenFade_Draw` (fade.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `ScreenFade_Find` (fade.c) | T | excepción | — (su único efecto es impedir la pausa mientras hay un fundido (main_loop.c:729, Pause_Update); el port…) |  |
| `ScreenFade_Create` (fade.c) | P | arreglado | fundidos_de_pantalla (los 49 que crea el nativo y ninguno en las 2 grabaciones LEVEL2P, cuyo InitNewLife no lo… | f422602 |
| `ScreenFlash_Update` (fade.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `ScreenFlash_Draw` (fade.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `ScreenFlash_Create` (fade.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `HitIndicator_InitQuad` (hit_indicator.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `HitIndicator_InitArrows` (hit_indicator.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `HealthRing_Init` (hit_indicator.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `HitIndicator_SetQuad` (hit_indicator.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `HitIndicator_Draw` (hit_indicator.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `HitIndicator_Show` (hit_indicator.c) | T | arreglado | hit_indicator_show (224 llamadas con la flecha que enciende el nativo; la resta en 16.16 de hit_indicator.c:24… | 3ad29e3 |
| `Music_AllocSpu` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Music_OnTransfer` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Music_OnIrq` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Music_Start` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Music_Rewind` (music.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Music_KeyOn` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Music_Stop` (music.c) | P | excepción | — (P: SPU y CD (la música en streaming); el port no tiene SPU ni CD (la música la lleva app/sonido.rs)…) |  |
| `Panel_Create` (panel.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Panel_DrawAll` (panel.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Panel_Free` (panel.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Panel_SetPos` (panel.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Panel_SetSize` (panel.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Panel_SetColor` (panel.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `SpriteDesc_Init` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `inl_ScaleRow` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Sprite_Draw` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Smoke_Init` (particles.c) | V | igual | smoke_init (los 2 cohetes de cohete_7_1) |  |
| `inl_AboveSq` (particles.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Smoke_Update` (particles.c) | V | arreglado | smoke_update (45 llamadas de cohete_7_1) | a11d508 |
| `Smoke_SetPos` (particles.c) | V | igual | smoke_set_pos (el cohete lo mueve el juego, paso_proyectiles, y suelta el humo desde la posición del Smoke_Set… |  |
| `Sparks_Draw` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Burst_Draw` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Sparks_Update` (particles.c) | T | igual | chispas_de_los_impactos (808 grupos, 4033 pasos: vida y color de cada chispa) |  |
| `Burst_Update` (particles.c) | T | igual | explosion_luz_y_estelas (las estelas se ven mientras el nativo tiene vivo su Burst) |  |
| `Sparks_Create` (particles.c) | P | arreglado | chispas_de_los_impactos (808 grupos: base, punta y color de las 8 chispas, en 16.16) | 1fe7fe2 |
| `Sparks_Spawn` (particles.c) | P | arreglado | chispas_de_los_impactos (808 grupos, con la dirección VectorNormalSS y la escala 0xC00) | 1fe7fe2 |
| `Smoke_SetTexture` (particles.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
| `Burst_Create` (particles.c) | V | arreglado | burst_create (14 llamadas, 980 palabras) | c0c863f |
| `Burst_Spawn` (particles.c) | V | arreglado | burst_spawn; explosion_luz_y_estelas; explosion_crear | 28689db; c0c863f |
| `Screen_ShowImage` (screen.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Screen_FadeOut` (screen.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `LevelExit3_Stub` (screen.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `LevelExit4_Stub` (screen.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `LevelRun_Check` (screen.c) | T | excepción | — (devuelve siempre 1 (screen.c:183) y Level_Run corre el nivel; el port no tiene la llamada y siempre…) |  |
| `LevelNoRun_Stub` (screen.c) | T | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Sound_Init` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_StopAll` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_FreeBanks` (sound.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `inl_ObjOfPtr` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_Update` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_FreeBank` (sound.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Sound_LoadBank` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_FindFreeVoice` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_StartVoice` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_Play` (sound.c) | P | igual | replay oraculo (grabaciones/oraculo), comparador P (los sonidos pedidos por paso): 202 llamadas del nativo (de… |  |
| `PlaySfx0` (sound.c) | P | igual | play_sfx0 (su única llamada, la entrada de nivel_9_4 en InitNewLife, paso 0: los argumentos del nativo frente… |  |
| `Sound_PlayOnVoice` (sound.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Sound_FadeOutObj` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_DetachObj` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_StopVoice` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_KillVoice` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `SoundBank_TonePitch` (sound.c) | V | igual | sound_bank_tone_pitch |  |
| `Sound_ResetBanks` (sound.c) | P | excepción | — (P: SPU; el port no tiene SPU (mezcla en app/sonido.rs) y el comparador P solo compara los sonidos pe…) |  |
| `Sound_Free` (sound.c) | P | excepción | — (sin ejecutar: ninguna llamada en las 30 corridas del nativo (22 niveles, 7 grabaciones de más y cohe…) |  |
| `Sound_ToListener` (sound.c) | V | arreglado | sound_to_listener (23186 llamadas); matriz_de_la_vista (la matriz de la vista: 1801 distintas) | 044ba6c |
| `Sound_DistVolume` (sound.c) | V | igual | sound_dist_volume (11560 llamadas) |  |
| `Sound_CalcVolume` (sound.c) | V | arreglado | sound_calc_volume (5004 llamadas) | 044ba6c |
| `Text_Clear` (text.c) | T | excepción | — (solo al cargar el nivel (una vez por corrida, paso 1): vacía la lista de textos; el port crea los te…) |  |
| `Text_AddFading` (text.c) | T | igual | aviso_de_lo_cogido (18 avisos de lo cogido, creados por recogible::coger, hasta que se quitan) |  |
| `Text_RemoveAt` (text.c) | T | igual | text_update_textos_de_guion; aviso_de_lo_cogido |  |
| `Text_RemoveById` (text.c) | T | excepción | — (solo en vacío: quita el aviso anterior al coger otra cosa (el port lo sustituye, Aviso en coger); en…) |  |
| `Text_Update` (text.c) | T | arreglado | text_update_textos_de_guion; aviso_de_lo_cogido | 5e77dfb |
| `Text_Draw` (text.c) | P | excepción | — (P: dibujo en la OT (fase de imagen); el port no tiene OT y el comparador P solo compara los sonidos…) |  |
