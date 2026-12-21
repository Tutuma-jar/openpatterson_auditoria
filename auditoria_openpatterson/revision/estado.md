# Estado de la revisión contra el nativo

Plan: `C:\Users\Pablo\.claude\plans\realiza-las-auditorias-todas-whimsical-popcorn-of-31e3b3d2-66a0-4884-ac44-81dfaa45f157.md`
Repo: `openpatterson_rust`, base `db5403e` (2026-12-11). Datos del nativo: `Documents\Proyectos\oraculo_moh\`.

## Archivos

- `prompts/`: un prompt por sesión (los genera `herramientas/generar_prompts.py`).
- `informes/`: el informe de cada sesión (`<id>.md`; las revisoras `TnR.md`).
- `funciones.csv`: una fila por función (lo crea K; lo completan las tandas y las revisoras).
- `tandas.csv`: veredicto de cada revisora y si el usuario lo ha probado jugando.
- `cobertura_oraculo.py`: el proyecto termina cuando acaba en `RESULTADO: OK`.

## Orden

- Ranura 1: N1 → N2 → O2 → N3.
- Ranura 2: K → T1 → T1R → T2 → T2R → … → T10 → T10R.
- Como mucho dos sesiones a la vez y una sola escribe en el repo (escriben: N1, N2, O2, N3 y las Tn; leen: K y TnR).
- T1 empieza cuando N2 y O2 han dado vectores. N3 corre a la vez que una revisora.

## Sesiones

| id | estado | sesión | informe | commits | notas |
|----|--------|--------|---------|---------|-------|
| N1 | hecha 2026-12-12 | local_fe3e7749 (n1-nativo) | informes/N1.md | f9eb1e5..2d37d07 (10) | 1_1 10 000 pasos deterministas; SDK hoja interpretado del SLUS del disco (D1); fmt/clippy del workspace ya fallaban en la base → N2 |
| K | hecha 2026-12-12 | local_31147cea (k-clasificar) | informes/K.md | ninguno | funciones.csv: V 346, T 860, P 395; 493 sin equivalente; NA 598 confirmadas, 10 refutadas (8→T1, 2→T8) |
| N2 | hecha 2026-12-12 | local_3ed57741 (n2-herramientas) | informes/N2.md | 894f2ed..b1402c9 (5) | fmt/clippy en verde; traza, llamadas, vectores M13 (1_1 quieto/arriba), UBSan 6 sitios; GTE igual al del port, libgte del port difiere (→T1); arreglado Trigger_InCylinder del nativo; 5_2 y 8_1 caen (→N3) |
| O2 | hecha 2026-12-12 | local_76ea6b1b-2400-4456-a99a-658980e31e14 | informes/O2.md | 3e03bf0..9e3cd07 (4) | mando puro e inversa; tools/oraculo; replay oraculo con 22 escenarios (todos difieren desde el paso 1: firmas A y B); vectores M13 de 4 corridas; el nativo cae con entrada en 4_1,4_2,4_3,5_3,9_2 (→N3) |
| N3 | hecha 2026-12-12 (dos partes) | local_d9852ba2-2c54-47af-9135-c9b898380af5 | informes/N3.md | 770e948..3dd2c90 (6) | + 1a90102..24c2dfc (3) | caída arreglada; 3 programas; entrada por fotogramas; vectores con GTE y bytes; comparador P (solo sonidos); traza tras la espera; volcado con estadísticas, proyectiles, recogibles, explosiones y objetos; sin escenario ganador |
| T1 | CERRADA 2026-12-12: VEREDICTO OK en la tercera revisión; falta que el usuario la pruebe jugando | informes/T1.md (+T1_1.md) | + a3d2795..7ba4ceb (8) | 17 arregladas, 41 iguales, 83 excepciones | informes/T1.md | 68f9329..e1150db (10) | 8 arregladas, 65 iguales, 68 excepciones (43 por falta de herramienta → N3) | | | | |

## Sesiones en espera

Se crearon todas el 2026-12-12 por orden del usuario («lanza el siguiente sin preguntarme»), porque la app no deja
lanzar sesiones en un turno automático. Cada una espera un mensaje «ADELANTE <id>» (las que arreglan aceptan además
«REHAZ <id>»). Las revisoras de reserva (RR1, RR2) no se pudieron crear: si una tanda se rehace, la revisión nueva
la pide la orquestadora al usuario o la hace otra revisora libre.

| id | sesión |
|----|--------|
| O2 | local_76ea6b1b-2400-4456-a99a-658980e31e14 |
| N3 | local_d9852ba2-2c54-47af-9135-c9b898380af5 |
| T1 | local_a32d300f-9a48-4652-8ca7-3559890acf64 |
| T1R | local_d941910d-60b2-4d90-9bd9-1ff7df7144e2 |
| T2 | local_074923d6-fc37-4e9b-9327-c4f4eaabad61 |
| T2R | local_999b3396-b359-4f97-8f1f-dd0875945c99 |
| T3 | local_669126f3-1a02-40de-8057-c379bcf7655c |
| T3R | local_57866d2a-a165-478f-80c3-52a44dcbcbd1 |
| T4 | local_d9149188-3328-4709-9572-220a5120ec13 |
| T4R | local_f5add2b5-8670-44ac-bda5-b473f60c4d02 |
| T5 | local_0d27a608-9f18-40e5-aad7-26522bc3ebb7 |
| T5R | local_f52c8efc-e6c5-433d-becd-003e3b6d8c6f |
| T6 | local_f59018f8-1965-4c69-84ea-dd0a46849883 |
| T6R | local_ae5bce26-3ea6-4a83-92bd-e7a02ac03cc5 |
| T7 | local_24f4f658-6c56-4d29-b776-72d2c2f52d63 |
| T7R | local_9ca9a51b-aabb-4e52-bbc0-aa99aa4cc860 |
| T8 | local_73b0583b-24fe-4dae-9596-de49070e212c |
| T8R | local_20127094-368a-4781-bcdc-9b7adfc226e7 |
| T9 | local_74cf0f4a-d7d5-4987-99aa-c61007229c75 |
| T9R | local_9d17d151-f8bd-4210-b51e-0df3b3d0a672 (gastada en la 3.ª revisión de T1; hay que recrearla) |
| T10 | local_0b73d3c9-ebd8-4e9c-ac2c-7ff30a042bae |
| T10R | local_eb694edb-4496-42e6-8423-c17da8a85ee0 (gastada en la 2.ª revisión de T1; hay que recrearla) |
| T2R2 | local_7ada4894-db09-4e91-b57c-6fbe9e77c0cb (2.ª revisión de T2) |

## Bitácora

- 2026-12-11: creada `revision/`, prompts escritos, lanzadas N1 y K.
- 2026-12-11: orden del usuario: como mucho 2 subagentes a la vez; avisadas K y N1, regla añadida a los prompts.
- 2026-12-12: N1 y K terminadas y comprobadas (commits limpios, validador de K OK, muestra de 6 filas). Prompt de N2 ampliado con lo pendiente de N1. N2 propuesta (task_ce7cd698): la app no deja lanzar sesiones en un turno automático; espera al clic del usuario. Pruebas de tools/nativo repetidas por la orquestadora: 6+1 ok.
- 2026-12-12: el usuario arranca N2 (local_3ed57741).
- 2026-12-12: creadas en espera O2, N3, T1-T10 y T1R-T10R. RR1/RR2 denegadas por el clasificador.
- 2026-12-12: orden del usuario: trabajar sin parar hasta T1R (N2 → O2 → T1 → T1R ∥ N3); al cerrar T1R, informar y esperar.
- 2026-12-12: N2 comprobada (commits limpios, fmt ok, tools/nativo 6+13+2 ok). Caída 5_2/8_1 añadida a N3 (punto 0); hallazgos de libgte añadidos a T1. ADELANTE O2.
- 2026-12-12: O2 comprobada (commits limpios, trazas solo números, fmt ok, replay oraculo 22/22 como su .estado). N3 ampliada (caídas con entrada, entrada por fotogramas); T1 con el estado de partida. ADELANTE T1.
- 2026-12-12: orden del usuario: el límite pasa a T2R (… → T1R ∥ N3 → T2 → T2R); al cerrar T2R, informar y esperar.
- 2026-12-12: T1 comprobada (commits limpios, tablas del disco no copiadas, funciones.csv válido: 8 arregladas, 65 iguales, 68 excepciones). N3 ampliada (0c: vectores con contenido, comparador P, traza tras la cola). ADELANTE T1R y N3 a la vez.
- 2026-12-12: T1R: VEREDICTO SE REHACE (igual sin comparación real en ~35 funciones; inl_Rand sin vector que falle antes; 10 excepciones rechazadas). Arreglos de código fieles. N3 cortada por límite de uso con 6 commits limpios. Decisión: N3 termina primero (0c + adaptadores ampliados + verificación), luego REHAZ T1, luego revisión nueva por una sesión fresca (T10R se reutilizará como «T1R_2» si no hay otra; T10R se recreará en un turno del usuario).
- 2026-12-12: N3 parte 2 comprobada (3 commits limpios, replay oraculo 24/24). Prompts de tandas: límite del comparador P y regla de «igual». REHAZ T1.
- 2026-12-12: T1 rehecha comprobada (8 commits limpios, CSV válido 17/41/83, replay oraculo 24/24). Segunda revisión de T1 encargada a la sesión de T10R (local_eb694edb); T10R hay que recrearla en un turno del usuario.
- 2026-12-12: segunda revisión de T1 (sesión de T10R): SE REHACE por ObjDef_Find con −1, TransposeMatrix sin prueba que falle, 8 excepciones con motivo falso y Obj_UpdateMatrix sin escala. Arreglos de código fieles. REHAZ T1 (tercera). La tercera revisión la hará la sesión de T9R; T9R y T10R hay que recrearlas en un turno del usuario.
- 2026-12-12: T1 tercera tanda comprobada (3 commits limpios, CSV válido 17/42/82, replay oraculo 24/24). Tercera revisión encargada a la sesión de T9R (local_9d17d151).
- 2026-12-12: tercera revisión de T1 (sesión de T9R): VEREDICTO OK; 141 filas revisadas, 82 excepciones aceptadas. Orquestadora rellena `ejecucion` de 3 filas (LevelInit_Stub, Obj_ApplyLights, VectorNormal_Core). Menores para otras tandas: escala de objetos en choque y acoples (T2/T5), rama medalCode de Player_NewLife (T3), EnemyMeshPool_Alloc (T5), Pickup_Create con modelo −1 (T5). ADELANTE T2.
- 2026-12-12: T2 comprobada (10 commits limpios 8f1a8e3..43ecae4, CSV válido: 69 iguales, 1 arreglada, 35 excepciones; replay oraculo 24/24). ADELANTE T2R.
- 2026-12-12: T2R: VEREDICTO SE REHACE (11 igual sin comparación real, 3 excepciones rechazadas; el arreglo de la bala es fiel). Límite del usuario alcanzado (T2R): se para aquí, sin mandar REHAZ T2.
- 2026-12-12: orden del usuario: REHAZ T2 y su revisión, y parar ahí. REHAZ T2 enviado; creada en espera T2R2 (local_7ada4894) para la segunda revisión. T9R y T10R siguen sin reponer.
- 2026-12-12: T2 rehecha (914c1a2..4903951): mira contra objetos, Obj_Hurt con invulnerabilidad, 3 divergencias nuevas. T2R2 (local_7ada4894): SE REHACE otra vez — la mira nueva no sigue a Player_UpdateAim (V2 con OBJ2_NO_AIM, orden de la lista, redondeo de targetDist, d de 32 bits, 2P) y 914c1a2/9e44011 no tienen prueba con datos del nativo que falle antes. 4 errores de T2R_1 corregidos y 38 excepciones aceptadas. Parada por orden del usuario.
- 2026-12-12: orden del usuario: rehacer T2 otra vez. REHAZ (tercera) enviado a T2; creada en espera T2R3 (local_01029ea1) para la tercera revisión. Parar tras su veredicto.
- 2026-12-12: T2 tercera entrega (2757150..26f1d73). T2R3 (local_01029ea1): SE REHACE — los 2 errores de T2R_2 corregidos y la excepción de Obj_Hurt aceptada, pero la mira no mira TYPE_BOX2 (0x177A) y al otro jugador le pone radio fijo 200. Parada por orden del usuario.
- 2026-12-12: orden del usuario: rehacer T2 por cuarta vez. REHAZ enviado; creada en espera T2R4 (local_dc40a2a4). Parar tras su veredicto.
- 2026-12-12: T2 cuarta entrega (a1f1c32, 5432d23). T2R4 (local_dc40a2a4): SE REHACE — TYPE_BOX2 aceptada como excepción; errores: radio del otro jugador en la mira en los pasos en que cambia (orden de Obj_UpdateAnim respecto a Player_UpdateAim en LEVEL2P; la prueba compara con el estado de antes del paso) y Vec_AnglesTo sin el recorte a 16 bits. Parada por orden del usuario.
- 2026-12-12: orden del usuario: rehacer T2 por quinta vez. REHAZ enviado; creada en espera T2R5 (local_cb114c9d). Parar tras su veredicto.
- 2026-12-12: T2 quinta entrega (cdd22f6..9862824). T2R5 (local_cb114c9d): VEREDICTO OK. 105 filas: 62 iguales, 5 arregladas, 38 excepciones aceptadas, todas revisadas. Riesgo para T9: la bala del jugador 0 ve al 1 después de la pasada de choques (en el C antes de Obj_CollideAll); 0 de 3600 pasos. Falta jugado_usuario. Parada por orden del usuario.
- 2026-12-12: orden del usuario: seguir con T3 y solo T3. ADELANTE enviado a T3 (local_669126f3) sobre 9862824, con las lecciones de T1/T2. T3R (local_57866d2a) en espera. Parar tras el veredicto de T3R.
- 2026-12-13: T3 entregada (854d4e0..a7a3822): 95 filas, 31 igual, 5 arreglado, 59 excepciones; 3 arreglos (mira sin ZOOM AIM, golpe sin daño, vista del principio del paso) y 3 divergencias nuevas. ADELANTE enviado a T3R (local_57866d2a).
- 2026-12-13: T3R: SE REHACE — rama del arma fija en Player_OnDamage, mira de 2P a medias, Player_Stand igual sin comparar, 4 excepciones rechazadas. Parada a la espera del usuario.
- 2026-12-13: orden del usuario: rehacer T3. REHAZ enviado; creada en espera T3R2 (local_03cdda2d). Parar tras su veredicto.
- 2026-12-13: T3 rehecha (3f34f5e..a04331d). T3R2 (local_03cdda2d): SE REHACE — E1-E4 de T3R_1 corregidos; nuevos E5 (el stick mueve la mira sin triángulo, confirmado con el nativo) y E6 (menor). Parada a la espera del usuario.
- 2026-12-13: orden del usuario: rehacer T3 por tercera vez (E5 stick sin triángulo, E6 muerto y arma fija). REHAZ enviado; creada en espera T3R3 (local_2583d940). Parar tras su veredicto.
- 2026-12-13: T3 tercera entrega (e840c64..336bf24). T3R3 (local_2583d940): VEREDICTO OK. Nota para T6: el arma fija no cabecea con el stick ni con la cruceta sin triángulo. Falta jugado_usuario. Parada por orden del usuario (solo T3).
- 2026-12-14: orden del usuario: continuar con la siguiente. Build jugable de 336bf24 en Proyectos\builds\openpatterson_T3_336bf24. ADELANTE enviado a T4 (local_d9149188, M04, 128 filas) sobre 336bf24. T4R (local_f5add2b5) en espera.
- 2026-12-14: T4 entregada (5624fb3..5822934, 11 commits): 65 igual, 3 arreglado, 60 excepciones; 4 arreglos del soldado (Obj_AngleTo en 16.16, matriz al nacer, avance con la matriz del paso anterior, primer paso del programa en el origen). ADELANTE enviado a T4R.
- 2026-12-14: T4R (local_f5add2b5): SE REHACE — E1: los arreglos 2 y 4 (matriz sin girar y primer paso en el origen) se aplican también al perro, y Dog_Create lo coloca antes; E2: tres excepciones «solo después de la primera diferencia» tienen llamadas antes. Los 4 arreglos del soldado fallan antes y son fieles. Parada a la espera del usuario.
- 2026-12-14: orden del usuario: rehacer T4. REHAZ enviado (E1 perro, E2 tres excepciones, y analizar arma_fija_9_4 paso 91); creada en espera T4R2 (local_1974797c).
- 2026-12-14: T4 rehecha (8b360af..84bde77). T4R2 (local_1974797c): SE REHACE — E1 y E2 de T4R_1 corregidos y fieles; nuevo E1: Ctx::objeto exige o.vivo, así que las órdenes que reciben el objeto por variable (AnimCmd_Query, SetOnObj, GetQuadrant con -1) no ven al jugador muerto y el C sí (187 llamadas del nativo en 1_3). Parada a la espera del usuario.
- 2026-12-14: orden del usuario: rehacer T4 por tercera vez (jugador muerto por variable). REHAZ enviado; creada en espera T4R3 (local_60c2b0cb).
- 2026-12-14: T4 tercera entrega (b1bc38b..883256e). T4R3 (local_60c2b0cb): VEREDICTO OK. Falta jugado_usuario.
- 2026-12-16: orden del usuario: seguir con T5. Build jugable de 883256e en Proyectos\builds\openpatterson_T4_883256e. ADELANTE enviado a T5 (local_0d27a608, M03, 90 filas) sobre 883256e. T5R (local_f52c8efc) en espera.
- 2026-12-16: T5 entregada (de3c003..1889a0f, 7 commits): 43 igual, 1 arreglado (Obj_DistXZ en 16.16), 46 excepciones; nativo con --vectores-ctl. ADELANTE enviado a T5R.
- 2026-12-16: T5R (local_f52c8efc): SE REHACE — E1 Enemy_OnTouch sigue con rot y no con la matriz; E2 ATTC_THROW_FWD corre 5 veces, no se compara y el port no normaliza; E3 soltar acople sin articulación (pies frente a pieza joint); E4 las pruebas que apartan el azar del tono no comparan nada en esas llamadas (Enemy_Fire en ráfaga 1 de 168). Dbb4070 fiel; 46 excepciones aceptadas. Parada a la espera del usuario.
- 2026-12-16: orden del usuario: rehacer T5. REHAZ enviado (E1-E4); creada en espera T5R2 (local_e9d409b1).
- 2026-12-16: T5 entrega el REHAZ (24a472f..cc1cdd4, T5_1.md + T5.md nuevo; árbol limpio; comprobar_funciones OK). ADELANTE T5R2 enviado.
- 2026-12-16: T5R2 veredicto SE REHACE: E1-E4, 741aadd y traza piloto_4_1 bien; errores nuevos E5 (frente del jugador sin cabeceo), E6 (orden de la cola de alerta + 'igual' sin llamadas activas), E7 (ATTC_THROW sin comparar). Pendiente permiso del usuario.
- 2026-12-16: orden del usuario: rehacer T5 (3.ª). REHAZ enviado (E5-E7); creada en espera T5R3 (local_9d8967ac).
- 2026-12-16: orden del usuario: trabajar sin preguntar hasta T7 y su revisión; rehacer automáticamente hasta que pase.
- 2026-12-16: T5 entrega 3.ª vuelta (e7ad0bd..e391ff9; T5_2.md + T5.md nuevo; OnTouch a excepción; empate al más nuevo; nota T6: matriz del jugador muerto con giro y cabeceo de cámara). Árbol limpio, CSV OK. ADELANTE T5R3.
- 2026-12-16: T5R3 SE REHACE solo por E8 (prueba de Enemy_AlertStep no llama al juego). E1-E7 bien. Notas T6: rot.x del jugador al apuntar; Enemy_SetRangeVars agachado sin comparar. REHAZ automático (orden del usuario); creada en espera T5R4 (local_190ca043).
- 2026-12-16: T5 entrega 4.ª vuelta (63f360a..53bcc6c; E8 + 3 pruebas más que copiaban lógica; 8f7f9b3 no compila solo). Árbol limpio, CSV OK. ADELANTE T5R4.
- 2026-12-16: T5R4 SE REHACE por E9 (reserva del ojo de enemy_alert_step aparta lo que el juego decide mal). E1-E8 bien. Riesgos: ángulo enemy_fire, volumen culatazo, motivo pieza sin golpe. REHAZ automático (5.ª) con E9 + huecos. La app no deja crear sesión desde evento: la 5.ª revisión la hace la misma T5R4 (local_190ca043), en espera.
- 2026-12-16: T5 entrega 5.ª vuelta (073f833..7e53ddd; E9 + 6 huecos; 4 casos más arreglados; 54 filas sin revisión). Árbol limpio, CSV OK. ADELANTE T5R5 (misma sesión local_190ca043).
- 2026-12-16: T5R5 VEREDICTO OK (5.ª vuelta, 073f833..7e53ddd). Menores M1 (618 golpes, no 615) y M2 (motivo de Enemy_OnDamage en CSV) pasan a T6. Notas: ATTC_JOINT sin datos; cola de 5 sin datos; daño de explosión con soldados vivos fuera de la cabeza → revisor de explosiones (T7). T5 cerrada.
- 2026-12-16: ADELANTE T6 (local_f59018f8) con lecciones y notas (arma fija, caída arnés 9_4, matriz jugador muerto, rot.x al apuntar, SetRangeVars agachado, M1/M2).
- 2026-12-16: T6 entrega (d55c8d5..093c5c7, 172 filas: 79 igual, 3 arreglado, 90 excepciones; informe T6.md). Comprobado: árbol limpio, HEAD 093c5c7, comprobar_funciones OK, sin worktrees nuevos de T6. ADELANTE T6R.
- 2026-12-17: T6R SE REHACE (E1 inl_HandlerRefersTo sin prueba; E2 inl_SetPrevPos/inl_SetPrevRot sin equivalente). REHAZ automático a T6; la 2.ª revisión la hará la misma T6R (renombrar T6R.md a T6R_1.md).
- 2026-12-17: T6 entrega la 2.ª vuelta (sin commits; E1 a solo en vacío, E2 a sin equivalente; 76 igual, 3 arreglado, 93 excepciones). Comprobado: HEAD 093c5c7 limpio, comprobar_funciones OK. ADELANTE T6R2 (misma sesión T6R).
- 2026-12-17: T6R2 VEREDICTO OK; T6 cerrada (HEAD 093c5c7). Riesgos no bloqueantes: orden id/texto de Func_AddObjective, reemplazo filtro 0 de RegisterMessage, Prop_Create +1 en Y. ADELANTE T7.
- 2026-12-17: T7 entrega (7ac494e..4420653, 96 filas: 16 igual, 10 arreglado, 70 excepciones; 7 arreglos). Comprobado: árbol limpio, HEAD 4420653, comprobar_funciones OK. Hallazgo para T8: Camera_BuildMatrix no normaliza derecha/vertical. ADELANTE T7R.
- 2026-12-17: T7R SE REHACE (E1-E5: Text_AddFading, Smoke_SetPos, escala de estelas, igual con desviación sin declarar, 5 excepciones sin base). REHAZ automático a T7; la 2.ª revisión la hará la misma T7R.
- 2026-12-17: T7 entrega la 2.ª vuelta (4420653..d6abaf8, 7 commits; 17 igual, 14 arreglado, 65 excepciones; 40/40 mutaciones). Comprobado: árbol limpio, comprobar_funciones OK. ADELANTE T7R2 (misma sesión T7R).
- 2026-12-17: T7R2 SE REHACE (E1 fundido de la muerte calculado en la prueba, x04; E2 equivalente_port de 5 filas). REHAZ automático a T7 (3.ª vuelta).
- 2026-12-17: T7 entrega la 3.ª vuelta (7adf8a5; E1 fundido de la muerte con el contador del juego, E2 81 referencias corregidas). Comprobado: árbol limpio, comprobar_funciones OK. ADELANTE T7R3 (misma sesión T7R).
- 2026-12-17: T7R3 VEREDICTO OK; T7 cerrada (HEAD 7adf8a5). Fin del tramo pedido (hasta T7 y su revisión). Build jugable en builds\openpatterson_T7_7adf8a5.
- 2026-12-17: Orden del usuario: «sigue con T8 y su revisión». ADELANTE T8 (base 7adf8a5, 98 filas M07) con lecciones y notas (Camera_BuildMatrix, P de dibujo, 2 filas de K).
- 2026-12-17: T8 entrega (e363ab3..2378322, 14 commits; 15 igual, 4 arreglado, 79 excepciones; 5 arreglos: BuildMatrix sin normalizar, Update, ResetOffsets, Moon_Draw, Camera_Create sin prueba nativa). Comprobado: árbol limpio, comprobar_funciones OK. ADELANTE T8R.
- 2026-12-17: T8R SE REHACE (E1-E6: A3 contra player.c:685-701; A2, A4 y Camera_PoseModel sin prueba que vea mutaciones; filas sin ejecutar que corren; commits intermedios rotos). REHAZ automático a T8; la 2.ª revisión la hará la misma T8R.
- 2026-12-17: T8 entrega la 2.ª vuelta (0977014, 3efafdd, 6661073; 16 igual, 3 arreglado, 79 excepciones; 44/47 mutaciones). Comprobado: árbol limpio, comprobar_funciones OK. ADELANTE T8R2 (misma sesión T8R).
- 2026-12-17: T8R2 VEREDICTO OK (6 observaciones); T8 cerrada (HEAD 6661073). Build en builds\openpatterson_T8_6661073.
- 2026-12-17: Orden del usuario: «sigue con T9 y su revisión». Creada revisora nueva T9R local_45cb442f-f5a1-46be-b311-91e9953efc60 (en espera). ADELANTE T9 (base 6661073, 223 filas M08+M09).
- 2026-12-17: T9 entrega (b44f8b0..d8fd4ee, 4 commits; 16 igual, 8 arreglado, 199 excepciones, 77 'sin prueba en T9'). Árbol limpio, comprobar_funciones OK. OJO: t6_m05 guiones_eventos falla con vectores_t6 ya en 6661073 (regresión de T8 no vista por T8R). ADELANTE T9R con eso señalado.
- 2026-12-19: T9R 8.ª (sobre 8a4f32e..7322275), con el criterio nuevo de Pablo (solo bloquean fallos del port o afirmaciones falsas; los huecos de cobertura sin discrepancia son observaciones): VEREDICTO OK; T9 cerrada (HEAD 7322275). E1 (ajk4) y E2 (volumen de enfundar) de la 7.ª cerrados; los 3 arreglos fieles y con prueba que falla sin ellos; verificación y los 9 commits a 0. Observaciones: casquillo de Player_Fire sin comparar (tono y posición coinciden con el nativo), q1-q3/h1/h2 miden la voz de sacar (las de enfundar real fallan), razón de h12 de otra rama, vibración sin comparar. Falta jugado_usuario. Informe informes/T9R.md; registros oraculo_moh/t9r8.
- 2026-12-19: T10R 2.ª (sobre 1cf54ae, revisión del rehacer): VEREDICTO OK; T10 cerrada (HEAD 1cf54ae). B1 cerrado: las_voces_de_la_shell_acaban falla con shell_sdk.rs y spu.rs de ee65cd5^ y pasa en HEAD; verificación a 0 (app --lib STATUS_HEAP_CORRUPTION intermitente, repetida sola 326/0) y 1cf54ae solo a 0 (nativo 46/0). Observación O1: la razón que da T10.md de que viva la mutación «mitad de las ondas» es falsa (las corridas tocan las ondas 31-35 y 53; sobrevive porque esas voces dan la vuelta a la RAM y acaban en la onda 1); sin fallo detrás. Falta jugado_usuario. Informe informes/T10R.md (la 1.ª en T10R_1.md); registros oraculo_moh/t10r2.

- 2026-12-19: Orden de Pablo: tanda nueva T11, hacer en el port las pantallas de la shell que faltan (dos jugadores, contraseñas, trucos y sus efectos, galería, mando, nombre del jugador, créditos de DWI; calib y video si se llega). Encargos prompts/T11.md y T11R.md. Fuera: modelos 3D de la shell, dev_menu, tarjeta real.
- 2026-12-19: T11 no se hace: la sesión T11 la declinó (sería escribir de nuevo partes del juego original a partir del decomp, no auditar lo que ya hay) y no se relanza. Sin commits; las 117 filas siguen en T10 y «Pantallas de la shell que faltan» sigue en docs/divergencias.md. Retirados la fila T11 de tandas.csv y los encargos prompts/T11.md y T11R.md.
