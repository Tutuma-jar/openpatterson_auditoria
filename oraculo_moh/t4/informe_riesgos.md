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
  - 3_2 en el 1 (el número de soldados; su posición, en el 3); 5_1 y 5_4 en el 3 (el jugador; el soldado de 5_4, en el 26); 4_2 en el 9 (el jugador; el soldado, en el 20); 5_3 en el 15;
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
  el canal parado. No lo declaro en `divergencias.md` porque no se ve.

## Lo que necesita la fase siguiente

- **Pruebas V para Ai_Chase, Ai_GoToScenePoint y las órdenes de puntos de la escena.** Los vectores ya están
  en `vectores_t4` (Ai_Chase, GetScenePoint, SetScenePoint…). Por traza no se pueden comparar porque corren
  después de que el soldado difiera. Habría que montar un `Ctx` de prueba con la vista, los puntos y la
  ocupación del nativo (`hUser` no se vuelca: haría falta añadirlo al formato).
- **Las primeras diferencias de soldados que quedan** (lista de arriba). Son de aparición (3_2, 4_2), del
  jugador (5_1, 5_4) o sin determinar. Son del módulo de aparición y del de IA de T5.
- **Las balas de los soldados por `Obj_JointPos`** (el cohete y los soldados sin arma en la mano). Usan la pose
  de la simulación, que es divergencia declarada.
- **Fase de imagen.** Las P sin comparador (`Gte_*`, `Box_InView`, `Obj_BoundsInView`, `Obj_UpdatePose`) y las
  texturas animadas.

