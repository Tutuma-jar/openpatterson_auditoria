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
- **N1 de T4R, para T5:** `Enemy_OnTouch` toma el lado con `obj->m` y rehace la matriz a medio paso. El port no
  actualiza `rot_matriz` ahí.
- **N2 de T4R:** las cifras «N llamadas antes de diferir» de las T «igual» cuentan también llamadas sobre objetos
  que difieren antes (recogibles, giratorios). Son un máximo, no un número exacto.

