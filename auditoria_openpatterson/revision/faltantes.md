# Estado de las tandas F (funciones del original que faltan en el port)

Plan: `C:\Users\Pablo\.claude\plans\existen-funciones-faltantes-qu-deep-pine-of-26304573-8501-4c2b-8bd0-f135dd37eb8d.md`
Repo: `C:\Proyectos\Open Patterson\openpatterson_rust`, base `83fd4bf` (2026-12-20).
Briefs: `prompts_f/` (COMUN.md, COMUN_R.md, F1.md … F12.md). Informes: `informes/Fn.md`, `informes/FnR.md`.

Fuera, por decisión del usuario: multijugador, motor y el límite de 5 soldados vivos (sigue como divergencia).

## Orden

F1 → F1R → F2 → F2R → … → F9 → F9R. Como mucho dos sesiones a la vez; solo la Fn escribe en el repo.
Las sesiones esperan «ADELANTE <id>» (las Fn aceptan además «REHAZ <id>»).

## Sesiones

| id | tanda | sesión | estado | commits | veredicto | jugado_usuario |
|----|-------|--------|--------|---------|-----------|----------------|
| F1 | Trucos en el nivel y m_secret | local_557de0e9-62c9-4f74-9c2b-d4e323c93426 | cerrada 2026-12-20 | d1e45e6..e63ea46 (8) | OK (2.ª revisión) | |
| F1R | revisión F1 | local_254c9a89-11bb-449c-bcd3-362b358d9a96 | hecha (F1R.md, F1R_1.md) | | | |
| F2 | Efectos de guion y V2 | local_1037422b-a10e-4d42-af14-f5516cf76eb8 | cerrada 2026-12-20 | a06b865..70f5126 (5) | OK (2.ª revisión) | |
| F2R | revisión F2 | local_8d6e90be-be6e-409b-bce4-4e8ca7515cf9 | hecha (F2R.md, F2R_1.md) | | | |
| F3 | Sonido del nivel | local_826e32ca-1e40-4e1f-bfa1-9a0099ddab05 | cerrada 2026-12-20 | 3dbf099..88ff8e6 (3) | OK | |
| F3R | revisión F3 | local_6935cf62-a059-4ce7-938e-0694d619e501 | hecha (F3R.md) | | | |
| F4 | m_enigma y m_dwiemp | local_8ef47344-565e-4339-9a18-dc2ed00e2ef3 | cerrada 2026-12-20 | 39fa401..9993b3f (4) | OK (2.ª revisión) | |
| F4R | revisión F4 | local_f8b7b7f3-5408-410a-9feb-d88946266788 | hecha (F4R.md, F4R_1.md) | | | |
| F5 | m_gallery y m_slide | local_ef9d9d09-f544-4e20-8df2-637bbe9532ea | cerrada 2026-12-20 | e04d879..8c310e9 (2) | OK | |
| F5R | revisión F5 | local_683ce92d-6183-4cec-867a-260bb60f1e8a | hecha (F5R.md) | | | |
| F6 | m_pname | local_1d86a006-72c4-44a3-8844-6a1c2a661589 | cerrada 2026-12-20 | 44a8fe8..c9ff18e (2) | OK | |
| F6R | revisión F6 | local_0f03ef6a-741d-4687-88ca-3f04c97450e1 | hecha (F6R.md) | | | |
| F7 | Mando configurable | local_181e84b1-4a20-4b54-935f-b587560dc22a | cerrada 2026-12-21 | 92c1ff9..29c6d6f (5) | OK | |
| F7R | revisión F7 | local_4dacefcf-6e94-42a2-ab77-42c5feedfe08 | hecha (F7R.md) | | | |
| F8 | Modelos y actores 3D de la shell | local_088af96d-c571-43a0-9183-703b367c8cde | cerrada 2026-12-21 | bfac574..e822c31 (4) | OK | |
| F8R | revisión F8 | local_ad645068-8675-456d-b010-f122bdc1add7 | hecha (F8R.md) | | | |
| F9 | Arreglos menores de la shell | local_4b3d3ddc-4502-4009-afe1-7f6ebfc04c8b | cerrada 2026-12-21 | c61255d (1) | OK | |
| F9R | revisión F9 | local_445b3ac4-8041-4165-8097-fe92fbcd6e5b | hecha (F9R.md) | | | |
| F10a | Nivel a dos en pantalla partida | local_c2b553ca-5495-4c47-b8f0-f5a0747bc2b5 | cerrada 2026-12-22 | b1bc940..19c3ee7 (9) | OK (2.ª revisión) | |
| F10aR | revisión F10a | local_d0ba64df-ac20-4336-a088-f1213a348dd8 | hecha (F10aR.md, F10aR_1.md) | | | |
| F10b | Pantallas de dos jugadores y entrada del título | local_c8e1522f-2292-493e-83a0-dc3d0c074e84 | cerrada 2026-12-22 | 19c3ee7..f7ef47b (3) | OK | |
| F10bR | revisión F10b | local_d33d8f99-ebcf-4728-8e48-621beaf65ed2 | hecha (F10bR.md) | | | |
| F11a | El cuerpo y el arma giran hacia la mira | local_8b231c07-f04b-491e-b1f9-2dc9b94aca20 | cerrada | f7ef47b..0b8d045 | | |
| F11aR | revisión F11a | local_0204c3d8-924b-4a6d-8dec-c18a3f79922f | cerrada | f7ef47b..0b8d045 | OK (3.ª pasada) | |
| F11b | El cuerpo en la partida a dos | local_d3f5f029-1733-4148-9754-ad17f1afe63e | cerrada | 0b8d045..54a58c3 | OK (5.ª pasada) | |
| F11bR | revisión F11b | local_09487e38-a28f-46c9-a622-72c20f07dc13 | cerrada | 0b8d045..54a58c3 | OK (5.ª pasada) | |
| F12 | Granadas, efectos y objetos rotos | local_580a7ba4-d86d-4d99-b7d9-9e3e799eba33 | cerrada | 54a58c3..2ec4c77 | OK | |
| F12R | revisión F12 | local_8dd0d14c-894b-4a3d-913b-930a6bac2f73 | cerrada | 54a58c3..2ec4c77 | OK | |
| F13 | Pantallas de guardar y cargar | local_86325177-bdb0-49fa-af95-8d6175b1b2ac | cerrada | 2ec4c77..ab0af7d, 28e0bf0..9d4ec6e | | |
| F13R | revisión F13 | local_52e6c874-135f-4365-8383-19ea71283efb | revisada (2.ª) | 2ec4c77..ab0af7d | OK salvo una frase, corregida en 9085d08 | |
| F14 | El tramado de la PS1 | local_35fedafd-99bb-4330-aaac-1b5b1ab1c1ae | cerrada | 978f379..c61aba4 | | |
| F14R | revisión F14 | local_57baec3d-2174-4cc0-89cb-093744bc18d2 | revisada (2.ª) | 978f379..c61aba4 | OK | |
| F15 | El sonido al sacar un arma vacía | local_2b9ed8a8-84a9-44b1-bbf7-cd8a30b1c883 | cerrada | ab0af7d..28e0bf0, 9d4ec6e..978f379 | | |
| F15R | revisión F15 | local_911439e5-719c-4650-bb6b-4a9bd0f2bb0e | revisada (2.ª) | ab0af7d..28e0bf0, 9d4ec6e..978f379 | OK | |

## Bitácora

- 2026-12-20: plan aprobado por el usuario (todas las tandas, cada una en su sesión, esta sesión orquesta). Briefs
  escritos en `prompts_f/`.
- 2026-12-20: el usuario manda arrancar. Creadas las 18 sesiones (F2–F9 y F1R–F9R en espera); F1 arranca con ADELANTE.
- 2026-12-20: F1 entregada (d1e45e6..ece0930, 6 commits): 5 trucos en sim, TAF y alambre, m_secret, oráculo f1_trucos; 20 trazas regeneradas; grabación v6. Comprobado: árbol limpio, sin Co-Authored-By, fmt ok. ADELANTE F1R.
- 2026-12-20: F1R: SE REHACE solo por texto (E1 informe/commit de trazas: piloto_2_1/3_1 y arma inicial con CHEAT_AMMO; E2 divergencias del fuego rápido; E3 citas cruzadas). Código fiel, pruebas fallan sin el cambio, verificación 0. REHAZ F1 enviado; la segunda revisión la hace la misma F1R.
- 2026-12-20: F1 rehecha (63195c4, e63ea46 + F1_1.md: tabla de trazas, divergencia del fuego rápido, citas, comentarios). Comprobado árbol limpio, fmt, sin atribución. ADELANTE F1R (2.ª revisión).
- 2026-12-20: F1R_1: VEREDICTO OK (E1–E3 corregidos, verificación 0 en e63ea46). F1 cerrada; falta jugado_usuario. ADELANTE F2.
- 2026-12-20: F2 entregada (a06b865..bcd3635): daño de explosiones de guion, V2 en espiral, fuentes de humo, peticiones al arma fija; trazas por serialización; sin pruebas del nativo. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F2R.
- 2026-12-20: F2R: SE REHACE (E1 granadas sin esfera de límites ante explosiones de guion 0/5, objects.c:1142; E2 frase falsa del informe sobre el oráculo). Lo demás fiel, verificación 0. Aviso: target_revision compartido pisa ejecutables → COMUN_R.md pasa a uno por revisora. REHAZ F2.
- 2026-12-20: F2 rehecha (70f5126 + F2_1.md: esfera de límites de la granada, texto del oráculo, O1/O2 con pruebas, O3 a divergencias). Comprobado árbol limpio, fmt, sin atribución. ADELANTE F2R (2.ª revisión).
- 2026-12-20: F2R_1: VEREDICTO OK. F2 cerrada; falta jugado_usuario. ADELANTE F3.
- 2026-12-20: F3 entregada (3dbf099..88ff8e6): Sound_FadeOutObj, opciones de sonido en el nivel, sonidos de la pausa; oráculo f3_sonido y volcado de pausa v2; 10 trazas (solo huella). Comprobado árbol limpio, fmt, sin atribución. ADELANTE F3R.
- 2026-12-20: orden del usuario: parar al terminar la revisión de F3 (F3R); no mandar más ADELANTE/REHAZ hasta nueva orden.
- 2026-12-20: F3R: VEREDICTO OK a la primera (observaciones O1–O4: silencio en el nivel casi seguro mono, recorte de los soldados sin dato del nativo, conexión de la app sin prueba, oyente de la pausa). F3 cerrada; falta jugado_usuario. Parada por orden del usuario; F4 en espera.
- 2026-12-20: orden del usuario: «Adelante F4». ADELANTE F4 sobre 88ff8e6. Parar tras el veredicto de F4R.
- 2026-12-20: F4 entregada (39fa401..937dcbf): salud del código de medalla (grabación v7, 20 trazas solo huella), m_enigma y m_dwiemp, oráculo shell_enigma. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F4R.
- 2026-12-20: F4R: SE REHACE solo por E1 (frase falsa del informe: con salud 0 el jugador no muere al entrar, muere al primer golpe; obj_collide.c:184-185). Código, pruebas, trazas, red y verificación bien; 0 textos del disco en el repo. Observaciones: frase de 0x3B/0x3A, aviso si no se lee la tabla. Parada por orden del usuario; REHAZ F4 pendiente de su permiso.
- 2026-12-20: orden del usuario: «trabaja continuamente sin preguntar, si hay que rehacer rehaz». REHAZ F4 enviado (E1 texto).
- 2026-12-20: F4 rehecha (9993b3f solo README + F4_1.md). Comprobado árbol limpio, sin atribución. ADELANTE F4R (2.ª revisión).
- 2026-12-20: F4R_1: VEREDICTO OK. F4 cerrada; falta jugado_usuario. ADELANTE F5.
- 2026-12-20: F5 entregada (e04d879..8c310e9): m_gallery y m_slide, entrada 5 del título, escenario shell_vuelta_galeria (0 de 3000 distintos; antes 319). Sin trazas cambiadas. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F5R.
- 2026-12-20: F5R: VEREDICTO OK a la primera (7 mutaciones detectadas; M8 = M7 confirmado). F5 cerrada; falta jugado_usuario. ADELANTE F6.
- 2026-12-20: F6 entregada (44a8fe8..c9ff18e): m_pname, guardado v2 (lee v1), escenarios shell_nombre y shell_vuelta_nombre. Sin trazas cambiadas. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F6R.
- 2026-12-20: F6R: VEREDICTO OK a la primera (6 mutaciones detectadas; O1 guardar desde fin de misión sin comparar con el nativo). F6 cerrada; falta jugado_usuario. ADELANTE F7.
- 2026-12-21: F7 entregada (92c1ff9..29c6d6f): esquemas 0–5 y opciones del mando (grabación v8, 20 trazas solo huella), escalera de lado en LEVEL2P (duda de T9R, dig_12_3), guardado v3, m_ctrl/m_config/m_calib, oráculo shell_mando* y mando_*. Una corrupción de memoria no reproducida en pruebas de app. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F7R.
- 2026-12-21: F7R: VEREDICTO OK a la primera (corrupción de memoria de app no viene de F7: ya salía en T9/T10R; O1 mira_2p se pierde al reaparecer en LEVEL2P, anterior). F7 cerrada; falta jugado_usuario. ADELANTE F8.
- 2026-12-21: F8 entregada (bfac574..e822c31): Gt3 en render, actores del título (empleado y oficial), alternancia mtitle1/2, sonido de las claves; oráculo f8_modelos (0 triángulos distintos en 16 grabaciones). No porta mallas/luces/modelos de menú sin uso en el disco. 1adee43 sin pasada propia. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F8R.
- 2026-12-21: F8R: VEREDICTO OK a la primera (recuento propio: solo mtitle1/2 tienen actores; 13 de 14 mutaciones detectadas; O1 huella sin puesto en la OT). F8 cerrada; falta jugado_usuario. ADELANTE F9.
- 2026-12-21: F9 entregada (c61255d): cifra suelta de m_pmeval visible (escenario shell_pmeval), frase de la mezcla de luces; los otros 5 puntos ya estaban arreglados. Comprobado árbol limpio, fmt, sin atribución. ADELANTE F9R.
- 2026-12-21: F9R: VEREDICTO OK a la primera. **F1–F9 cerradas** (83fd4bf..c61255d, 32 commits locales, sin push). Falta jugado_usuario en todas. Pendientes no bloqueantes: O1 de F7R (mira_2p se pierde al reaparecer en LEVEL2P, anterior a F7), huecos de prueba de la conexión con la app (F3R O3, F9R O1/O2).
- 2026-12-21: el usuario pide F10 (pantalla partida a dos con sus pantallas y entrada desde el título). Decide: J1 teclado+ratón o mando 1, J2 mando; franjas arriba/abajo como display.c. Plan aprobado: F10a (nivel) → F10aR → F10b (shell) → F10bR. F10a incluye O1 de F7R.
- 2026-12-22: por falta de disco se borran (con permiso) los vectores intermedios de t9b…t9h y t10b y los directorios de compilación target_revision* y oraculo_moh/**/target* (7,7 GB → 202G libres). Quedan los vectores que usan las pruebas. Creadas las 4 sesiones de F10 con Opus 5.6 (lo pide el usuario); F10a en marcha sobre c61255d.
- 2026-12-22: F10a entregada (b1bc940..637f767; los 3 commits c61255d..b1bc940 son ajenos a F10, ya en origin). Comprobado: fmt, sin atribución, árbol limpio salvo puertas_2_2/2_3.opgrab (ajenos). Avisa: `replay oraculo` cambia en nivel_4_2 y nivel_5_1 desde f4ed9d4. ADELANTE F10aR.
- 2026-12-22: F10aR: SE REHACE por E1 (brazos y arma del rival sin la pose de la animación 24, Player_PoseBody). REHAZ F10a. Aparte: confirma que `replay oraculo` se rompe en f4ed9d4 (ajeno; nivel_4_2 se aleja del nativo, nivel_5_1 mixto: el port rompe objetos que el nativo no) y que `cargo test -p app --lib` se cuelga ~5 % desde antes de F10a.
- 2026-12-22: F10a rehecha (637f767..19c3ee7): E1 corregido con prueba, 12 de 14 huecos cubiertos, lo que se ve en red declarado. ADELANTE F10aR (2.ª).
- 2026-12-22: F10aR (2.ª): VEREDICTO OK. F10a cerrada; falta jugado_usuario. Pendientes ajenos: nivel_4_2/5_1 desde f4ed9d4 y el cuelgue de `cargo test -p app --lib`. ADELANTE F10b sobre 19c3ee7 (incluye la prueba de reparto::plazas).
- 2026-12-22: F10b entregada (19c3ee7..f7ef47b), con build en builds/openpatterson_F10_f7ef47b. Comprobado fmt, sin atribución, árbol limpio salvo los puertas_2_* ajenos. ADELANTE F10bR.
- 2026-12-22: F10bR: VEREDICTO OK a la primera. **F10 cerrada** (b1bc940..f7ef47b, 12 commits, sin push). Falta jugado_usuario (mandos físicos, dos personas, navegador). Pendientes: prueba de `arranque_de_shell` desde `base`; nivel_4_2/5_1 desde f4ed9d4; cuelgue de `cargo test -p app --lib`.
- 2026-12-23: plan de F11a, F11b y F12 aprobado; briefs escritos. Humo de los cohetes con la imagen del de los guiones (decisión del usuario). Orden: F11a → F11aR → F11b → F11bR → F12 → F12R, sobre f7ef47b. La app no dejó crear las sesiones en este turno: faltan por crear, con Opus 5.6.
- 2026-12-23: creadas las 6 sesiones de F11a a F12R (Opus 5.6). F11a en marcha sobre f7ef47b.
- 2026-12-24: F11a entregada (f7ef47b..6f97a1d, 2 commits, build openpatterson_F11a_6f97a1d). Comprobado: árbol limpio, 0 coautores, fmt bien. Lanzada F11aR.
- 2026-12-24: F11aR: SE REHACE. E1: al reaparecer no se rehace el desfase del cuerpo desde spin (LEVEL2P, transporte y vida nueva en LEVEL). El resto, bien. Enviado REHAZ F11a.
- 2026-12-24: F11a rehecha (322a8b6, build openpatterson_F11a_322a8b6). Lanzada la segunda pasada de F11aR.
- 2026-12-24: F11aR, 2.ª pasada: SE REHACE. E1 arreglado; E2: el arma se dibuja girada un paso al volver en LEVEL2P (solo dibujo); E3: dos frases falsas en F11a.md. Enviado REHAZ F11a.
- 2026-12-24: F11a rehecha por 2.ª vez (0b8d045, build openpatterson_F11a_0b8d045). Lanzada la tercera pasada de F11aR.
- 2026-12-24: F11aR, 3.ª pasada: OK sobre 0b8d045. F11a cerrada. O1 (cámara al entrar en red) y O2 (pruebas flojas de los saltos) pasan a F11b, en marcha sobre 0b8d045.
- 2026-12-24: F11b entregada (0b8d045..168775d, 5 commits, build openpatterson_F11b_168775d). Lanzada F11bR.
- 2026-12-24: F11bR: SE REHACE. E1: las balas no comprueban la esfera de límites antes de las piezas del cuerpo; E2: causas falsas en 5 acuerdo.txt y el empujón del golpe mortal que sigue 8 pasos tras volver no se lleva ni se declara. Enviado REHAZ F11b.
- 2026-12-24: F11b rehecha (0b8d045..f3046f2, 5 commits más, build openpatterson_F11b_f3046f2; porta también Obj_TrackBounds). Lanzada la segunda pasada de F11bR.
- 2026-12-24: F11bR, 2.ª pasada: SE REHACE. E1: la esfera se arrastra con la posición de antes de onUpdate (mira y transporte); E2: vida_nueva pierde el empujón en la campaña. Enviado REHAZ F11b. Recogibles y dieciseisavos de las balas, anteriores, pasan a F12.
- 2026-12-24: F11b rehecha por 2.ª vez (f3046f2..5e4ec44, build openpatterson_F11b_5e4ec44). Lanzada la tercera pasada de F11bR.
- 2026-12-24: F11bR, 3.ª pasada: SE REHACE por un solo error: en los 12_n, tocar a un muerto debe refrescar las dos esferas de límites. Enviado REHAZ F11b, con el recorrido entero de Obj_CollideAll.
- 2026-12-24: F11b rehecha por 3.ª vez (5e4ec44..540e9f8, build openpatterson_F11b_540e9f8). La explosión un paso antes en los niveles pasa a F12. Lanzada la cuarta pasada de F11bR.
- 2026-12-24: F11bR, 4.ª pasada: SE REHACE. E1: el cohete de lleno estalla en otro sitio en los 12_n; E2: dos frases falsas (escala del cohete, giro del recogible). Enviado REHAZ F11b. El cohete contra soldados en la campaña pasa a F12.
- 2026-12-24: F11b rehecha por 4.ª vez (540e9f8..54a58c3, build openpatterson_F11b_54a58c3). La altura de los recogibles y el cohete contra el jugador de la campaña pasan a F12. Lanzada la quinta pasada de F11bR.
- 2026-12-24: F11bR, 5.ª pasada: OK sobre 54a58c3. F11b cerrada. O15 (la bala que atraviesa la pared por truncar la rapidez) pasa a F12, en marcha sobre 54a58c3.
- 2026-12-24: F12 entregada (54a58c3..2ec4c77, 7 commits, build openpatterson_F12_2ec4c77). Según su informe, verificar.sh da 0 en todo, también replay oraculo. Lanzada F12R.
- 2026-12-24: F12R: OK sobre 2ec4c77, con seis observaciones que no bloquean. F12 cerrada: F1–F12 terminadas. Sin push desde f7ef47b.
- 2026-12-24: F11 y F12 subidas (openpatterson_rust 2ec4c77, auditoría 95ef587). El usuario, jugando: en guardar y cargar no se puede elegir partida y el texto sale encimado. Reproducido con capturas: m_save y m_load están a medias (una sola ranura, sin Save_ShowPrompt). Abierta F13.
- 2026-12-24: el usuario ve franjas de color en los cielos. Causa: se trunca a 5 bits sin el tramado que el original activa (drawEnv.dtd = 1). Elige el tramado de la PS1. Creadas F14 y F14R; F14 arranca al cerrar F13.
- 2026-12-24: F13 entregada (2ec4c77..ab0af7d, 2 commits, build openpatterson_F13_ab0af7d). La orquestadora ha visto en capturas la lista, moverse por ella y la pregunta de sustituir. Lanzada F13R.
- 2026-12-25: el usuario, jugando F13: la primera vez que saca un arma falta su sonido. Causa leída: el de recargar se apunta antes del Sound_FadeOutObj de sacarla (mundo.rs). F15 en marcha sobre ab0af7d; F14 pasa a después de F15. Si F13R pide rehacer, F13 espera a que F15 acabe de escribir.
- 2026-12-25: F13R: SE REHACE. E1: las capturas de la shell no hacen caso a --mando; E2: faltan dos diferencias en divergencias.md. Jugando no afecta y las partidas no se pierden. El REHAZ se envía cuando F15 (d0e12d1..28e0bf0 ya en main, comprobándose) acabe.
- 2026-12-25: F15 entregada (ab0af7d..28e0bf0; fmt, árbol limpio y 0 atribuciones comprobados por la orquestadora). F15R en marcha. REHAZ enviado a F13 (E1, E2) sobre 28e0bf0. F14 sigue esperando a las dos.
- 2026-12-25: F13 2.ª entregada (28e0bf0..9d4ec6e); F13R 2.ª en marcha. F15R: SE REHACE, solo por dos pruebas que faltan; el código es fiel. REHAZ enviado a F15 sobre 9d4ec6e. F14 espera a las dos.
- 2026-12-25: F13R 2.ª: código bien, SE REHACE por una frase de divergencias.md (E3) que la revisora da por cerrada al corregirla; la corrige F14 en su primer commit. F15 2.ª entregada (9d4ec6e..978f379, solo pruebas); F15R 2.ª en marcha. F14 arranca sobre 978f379 e investiga además el 0xC0000005 de render --test mundo (visto en F13R y F15).
- 2026-12-25: F15R 2.ª: OK; F15 cerrada. F14 con los commits hechos (978f379..4302267), aún pasando pruebas y sin build.
- 2026-12-25: F14 entregada (978f379..4302267) con build; la frase de F13 corregida en 9085d08, F13 cerrada. F14R en marcha. El 0xC0000005 de render --test mundo no se reprodujo (168 vueltas): sigue abierto.
- 2026-12-25: F14R: SE REHACE solo por E1 (la mira en pausa se trama y en el original no). REHAZ enviado. Aparte, sin decidir por el usuario: hud.wgsl:29 pinta G3/Gt3 con el color del primer vértice (figuras del título a facetas), anterior a F14.
- 2026-12-25: F14 2.ª entregada (4302267..c61aba4) con build; F14R 2.ª en marcha.
- 2026-12-25: F14R 2.ª: OK. F13, F14 y F15 cerradas (2ec4c77..c61aba4), sin push. Abierto: 0xC0000005 de render --test mundo; G3/Gt3 a facetas (hud.wgsl:29), a decidir por el usuario; O4 de F14R (prueba de la mira automática en pausa).
