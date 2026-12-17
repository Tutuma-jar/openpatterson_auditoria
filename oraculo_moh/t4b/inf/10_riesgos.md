## Decisiones y riesgos

- **El jugador de `Ai_FindScenePoint` es el del paso anterior de la traza.** Lo justifica el orden de
  `g_pObjectList`: `ObjList_InsertAfterCamera` pone cada objeto nuevo detrás de la cámara, así que el jugador
  piensa después de los soldados. También lo confirma el `updateStamp` del blanco en `Ai_CanSee`.
- **Los acoples sin modelo en los vectores.** La prueba de `Attachment_VertWorldPos` toma el arma por el
  vértice que da la salida. Si dos armas compartieran índice y vértice, la prueba no las distinguiría. Aun
  así, compara exacta la transformación que usa el juego.
- **Las filas T «igual» por traza** citan las llamadas del nativo anteriores a la primera diferencia de un
  soldado, un perro o el jugador en su grabación. El cálculo está en `oraculo_moh\t4\antes_de_diferir.py`,
  con su salida en `.txt` y `.json`. Fuera de esa ventana no se afirma nada.
- **Siguen difiriendo pronto** (primer paso de un soldado, un perro o el jugador, sin floorY):
  - 3_2 en el 1 (el número de soldados; su posición, en el 3);
  - 5_1 y 5_4 en el 3 (el jugador; el soldado de 5_4, en el 26);
  - 4_2 en el 9 (el jugador; el soldado, en el 20); 5_3 en el 15;
  - 2_4 en el 24; 4_3 en el 25; 9_2 en el 28; 7_1 y 7_2 en el 36; 1_2 en el 37; 4_1 en el 42;
  - 7_3 en el 146; 1_1 en el 168; 1_3 en el 247.

  Lo que sé:
  - En 3_2 el nativo tiene 1 soldado en el paso 1 y el port 3 (aparición).
  - En 4_2 el soldado `000C000A` del port gira 2 pasos antes de que el nativo dé su primer paso de IA (orden
    de la lista o momento de aparición).
  - En 5_1 y 5_4 el primero que difiere es el jugador (`ctl.yaw` en el paso 3).

  Ninguna de esas causas es de M04, pero no he cerrado cada caso. Las funciones de IA que solo corren
  después (Ai_Chase y las de puntos de la escena) quedan sin comparar por traza.
- **El floorY de los soldados nuevos** (nativo 0 hasta su primer suelo) difiere desde antes de T4 y es de
  otro módulo. No lo toqué.
- **La pila de `StopAnim1`.** El C deja `depth` como estaba y el port vacía la pila. Nada la lee con el canal
  parado: `SetAnim1` la reinicia y `Anim_Exec` no corre con el canal parado. La prueba no compara la pila con
- **E1 cuenta aunque `replay oraculo` no lo vea.** El perro de 1_3 coincide igual con y sin el arreglo hasta el
  paso 247. El vector del nativo sí lo muestra, y dos trazas de regresión cambian.
- **La entidad del nacimiento.** Los vectores de `Obj_SetAnim` no dicen de qué entidad es cada llamada, así que
  `personaje_al_nacer` acepta una de su clase en el nivel que dé lo mismo.
  - En el soldado no discrimina entre entidades, porque todos nacen en el origen con la identidad.
  - En el perro sí: 1_3 tiene uno, y su posición y su giro son los del nativo.
- **El jugador muerto en las pruebas.** Para `vivo`, la prueba toma `health > 0` en la traza del nativo del paso
  anterior. El juego usa `!j.vuelo && j.muerte == 0`. Al morir, el C pone `OBJ_DEAD` y `health = 0` a la vez
  (obj_collide.c:127-138).
- **Lo que no compara `orden_con_el_mundo`:**
  - Los otros objetos de la vista: solo pone al jugador.
  - Las 4 llamadas a `AnimCmd_GetQuadrant` cuyo otro objeto sale de una variable (un puntero a su `Obj`), que
    van aparte.
  - `AnimCmd_FindScenePoint` con `skip ≠ −1`, que va aparte por `hUser`.
  - `AnimCmd_SendMsgSelf` solo tiene vectores de `Msg_Send` en `arma_fija_9_4` y 1_3: las de los otros
    niveles van aparte.
- **`cuadrante` y `obj->m` (para T5, M03).** `Obj_QuadrantOf` (ai_sight.c:12) toma el frente de `obj->m` y
  `cuadrante` (enemigo.rs) el de `rot`. Difieren si el soldado gira en el paso antes de la orden, pero ninguna
  de las 30 llamadas de los vectores lo distingue. No lo cambio: es de otra tanda y no hay dato que falle.
- **`por_tipo` y la instancia del jugador.** El C pide también `instance == id` (`Obj_FindByType`), y el port da
  el jugador para cualquier instancia: con varios jugadores da el que atiende (divergencia de 2P). No lo toqué:
  ninguna llamada de los vectores lo distingue.
- **`AnimCmd_Query` y `AnimCmd_SetOnObj`** también usan `por_tipo`, así que con el jugador muerto ya no lo
  encuentran, como en el C. Sus filas siguen «igual» por traza, en la ventana de antes de la primera
  diferencia, que no cambia.

