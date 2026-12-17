# Notas de trabajo T7 (base 093c5c7)
- Corridas: t7/todas.sh -> w_<grab>/ (traza, llamadas, cobertura, presentacion, vectores max 60). cobertura.txt.
- Semilla rand en vectores: mem g_CrtSavedRa+0x4 (0x800CA2A4).
- SprPart 0x3C: state,holdTime,holdLeft,reps(u8) kind u16@4 delay s16@6 spin u16@8 angle s16@A w@C h@E growRate@10 x14@14 maxBright@18 fadeRate@1C bright@20 pos@24 vel@30
- ExplosionCtl: fireDone@0 smokeDone@4 fire SprGroup@C smoke@38 ; parts tras ctl (0x64?)
- 4_2: Explosion creada paso 355, numParts=0 en paso 364 (9 pasadas de daño), OnDelete 441. Port FUEGO=25, DURACION 90.
- Sonido del paso 3 (N3): es Player_Reload (banco 2 muestra 1 vol 0x20000 tono 0x7FFF). Port no recarga al empezar?
- 1_1: objetos tipo 0x31 del nativo son de Debris_Create (debris.c:258 pone TYPE_EXPLOSION); el port no vuelca restos.
