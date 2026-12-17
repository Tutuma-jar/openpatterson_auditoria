## Comparaciones nuevas sin arreglo

Las pruebas con vectores del nativo comparan funciones del port que antes no se podían llamar. Para ello se
movieron trozos de código a funciones públicas, sin cambiar lo que hacen (142ff46, da3a053):

- **`Ai_FindScenePoint`** es `buscar_punto`. Compara 872 llamadas (730 en la primera entrega; ahora también las de `arma_fija_9_4`) con los puntos del nivel y el jugador de la
  traza del nativo al acabar el paso anterior. Usar ese paso es correcto: en los vectores de `Ai_CanSee`, el
  `updateStamp` del jugador va un paso por detrás del soldado. 35 de esas llamadas devuelven un punto y no −1,
  así que la prueba discrimina. Las 108 llamadas con `skip ≠ −1` miran los puntos ocupados (`hUser`), que no
  vienen en los vectores, y se cuentan aparte.
- **`Ai_CanSee`** es `puede_ver`. Recibe lo que le da el juego: el `Cuerpo`, la foto del fotograma del
  `Animador` y el blanco. Da igual en 1250 de 1260 llamadas.
  - En las 10 que cambian, la prueba calcula el ojo del C con los datos del nativo: `obj->m`,
    `render.jointPos` y el cuaternión de `pose`. Con ese ojo, el resto del port (`desde_el_ojo`) da lo mismo
    que el nativo.
  - La causa es, pues, el ojo de la pose dibujada: 5 con la pose mezclada y 5 de soldados aún sin dibujar, con
    todas las articulaciones a 0, que ven desde los pies.
  - Es la divergencia declarada «La simulación coloca con la pose sin mezclar», ampliada a los soldados sin
    dibujar.
- **`Attachment_VertWorldPos`** es `vertice_en_el_mundo`. Compara 387 llamadas, las de `Weapon_GetBarrelPoints`.
  Los vectores no dicen de qué modelo es el acople: vale el arma del nivel cuyo vértice de cañón da la salida.
  Las 101 de `Flash_Draw` colocan el fogonazo al dibujar.
- **`Obj_JointPos`** se compara en 864 llamadas, las de `Obj_UpdateBounds`. Las 456 de
  `Weapon_GetBarrelPoints` (el cohete) usan la pose de la simulación, que es divergencia declarada.


