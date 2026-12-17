# T6 — M05, segunda vuelta: lo que cambia tras la revisión T6R

La revisión T6R (`informes/T6R.md`) dio SE REHACE por dos errores de clasificación, E1 y E2. Esta vuelta los
corrige y repasa todas las «igual» de T6 buscando más filas en el mismo caso. El informe de la primera vuelta queda
en `informes/T6_1.md`, y todo lo que no se dice aquí sigue como allí: arreglos, notas, excepciones, mutaciones y
riesgos. Base: 093c5c7, la misma. Esta vuelta no cambia el juego, las pruebas ni la documentación del repo, así que
no hay commits nuevos.

## Resumen

- **172 filas:** 76 «igual», 3 «arreglado» y 93 excepciones. En la primera vuelta eran 79, 3 y 90.
- **E1: `inl_HandlerRefersTo` pasa de «igual» a «solo en vacío».** Tiene el mismo motivo que
  `UnregisterObjectMessages`, la única que la llama en el C. Las mutaciones `refiere_sin_filtro` y `refiere_nunca`
  de T6R pasan todas las pruebas.
- **E2: `inl_SetPrevPos` e `inl_SetPrevRot` pasan de «igual» a «sin equivalente».** El port no guarda `prevPos` ni
  `prevRot` del jugador, y lo que escribe `Player_PlaceAtStart` en ellos solo dura hasta el primer `Obj_Move`. El
  motivo va contado abajo.
- **Las demás «igual» y «arreglado» (79) tienen cada una al menos una mutación del juego que hace fallar su
  prueba.** Salen de la tabla de mutaciones de T6, de las 28 que fallan en T6R y de las del parser de la carga
  (`t6\informe_carga.md`). La tabla va en «Cómo se demostró que fallan antes».
- **Una mutación nueva**, para `LoadScene`, que en la primera vuelta solo tenía las de las funciones a las que
  llama. Sin la herencia de los `ObjDef` (`bsd.inherit()` en `game::nivel::cargar_con`), `replay oraculo` cambia
  en 27 grabaciones.
- **CSV:** cambian las columnas `resultado`, `prueba`, `commit` y `excepcion` de las tres filas, y el texto de
  `prueba` de `LoadScene`. `revisada_por` y `revision_excepcion` quedan como las dejó T6R. `comprobar_funciones`:
  OK.

## Arreglos

No hay arreglos del juego en esta vuelta. Son tres reclasificaciones:

### E1: `inl_HandlerRefersTo`, solo en vacío

- **En el C** solo la llama `UnregisterObjectMessages` (script.c:468 y 502), para quitar los registros que nombran
  al objeto que se borra. En el port es la condición de `Guiones::olvidar`.
- **Por qué no se distingue.** Un registro que queda de un objeto borrado no se usa nunca en las corridas:
  - `QueueMessage` no encola para un destinatario que muere;
  - un filtro por quién con el objeto borrado ya no casa.

  Por eso `UnregisterObjectMessages` ya era «solo en vacío» en la primera vuelta: con `olvidar` vacío, las pruebas
  pasan (`olvidar_nada`).
- **La comprobación es de T6R** (`oraculo_moh\t6r\mut`). Con la condición sin el filtro por objeto
  (`refiere_sin_filtro`) o siempre falsa (`refiere_nunca`), pasan `guiones_eventos`, `guiones_estado` y
  `replay oraculo`.
- **Mi error** fue darla por «igual» por estar dentro del tramo comparado, sin una mutación propia. La tabla de la
  primera vuelta la tenía en la misma fila que `UnregisterObjectMessages`, que sí pasé a excepción.

### E2: `inl_SetPrevPos` e `inl_SetPrevRot`, sin equivalente

- **En el C**, `Player_PlaceAtStart` (spawn.c:421-422) copia la posición y el giro de partida en `obj->prevPos` y
  `obj->prevRot`.
- **El valor dura poco.** `Obj_SavePrevPos` (objects.c:1478) los vuelve a copiar de `pos` y `rot` al empezar cada
  `Obj_Move` del jugador (objects.c:1507). Lo de `Player_PlaceAtStart` solo vive hasta su primer paso.
- **Quién lee esos campos en el C:**
  - `Ai_FollowPath` (anim.c:636). Lee el `prevPos` del soldado que sigue el camino, no el del jugador.
  - La cámara de persecución (camera.c:614-628). Mira cuánto se movió su blanco para volver el ojo a su base. En el
    port, la cámara va en el ojo del jugador, sin seguimiento: es la divergencia declarada «Cámara sin retraso».
  - La cámara de la muerte (player.c:160-161 y 240-241). Copia `prevPos` y `prevRot` entre el jugador y la cámara.
    En el port, la cámara de la muerte lleva su propio estado (`sim::camara`), y la nota 3 de la primera vuelta ya
    declara que el cuerpo no copia la cámara.
  - Los hijos de un objeto (objects.c:1000-1016). Siguen el movimiento y el giro de su padre en el paso, siempre
    tras el `Obj_SavePrevPos` del padre.
  - Los choques y los trazos de bala (obj_collide.c, objects.c:1176 y 1384, projectile.c). Leen el `prevPos` del
    propio objeto, tras su `Obj_SavePrevPos`.
- **Por qué el port no los necesita.** El movimiento del jugador usa, en el mismo paso, la posición de antes de
  moverse, y ningún lector del C lee el valor de partida antes del primer paso salvo la cámara de persecución, que
  el port no tiene. No hay código en el port que mutar.
- **Mi error** fue contarlas como «igual» por ir dentro de `Player_PlaceAtStart`, que sí tiene mutación
  (`inicio_mas_1`). Lo que esa mutación prueba es la posición y el giro, no los previos.

## Excepciones

Hay tres excepciones nuevas, 93 en total:

- **Solo en vacío: 8.** La nueva es `inl_HandlerRefersTo` (E1).
- **Sin equivalente en el port: 16.** Las nuevas son `inl_SetPrevPos` e `inl_SetPrevRot` (E2).
- **Las demás siguen como en la primera vuelta:** 46 sin ninguna llamada, 11 solo después de la primera
  diferencia y 12 P.

## Qué probar jugando

Nada nuevo: esta vuelta no cambia el juego. Vale la lista de `T6_1.md`.

## Cómo se demostró que fallan antes

### Las tres filas reclasificadas

No son «igual», así que no llevan prueba que falle:
- E1 se apoya en las dos mutaciones de T6R que pasan (`refiere_sin_filtro`, `refiere_nunca`).
- E2 se apoya en la lectura del C de arriba y en que el port no tiene el campo.

### `LoadScene`

- **Mutación nueva** en el worktree `oraculo_moh\worktrees\t6_rehaz`, en 093c5c7: `bsd.inherit();` cambiado por
  `let _ = &mut bsd;` en `crates/game/src/nivel.rs`.
- **Resultado:** `replay oraculo` sale con 1 y cambian 27 grabaciones respecto a su `.estado`. Lo que cambia es el
  `rand()` del paso 1 y lo que sigue (`oraculo_moh\t6\rehaz\carga_sin_herencia.log`).
- El worktree se quitó al acabar.

### Todas las «igual» y «arreglado», con su mutación

`oraculo_moh\t6\rehaz\cobertura_igual.py` junta, para cada fila, las mutaciones del juego que hacen fallar su
prueba, de tres fuentes:
- la tabla de mutaciones de `T6_1.md`;
- las 28 que fallan en T6R (prefijo `T6R:`);
- las del parser de la carga (`carga:`, `t6\informe_carga.md`).

No queda ninguna fila sin mutación.

[COBERTURA]

## Commits, en orden

Ninguno nuevo. Siguen los 11 de la primera vuelta, de d55c8d5 a 093c5c7, cada uno compilando solo (`T6_1.md`).

## Verificación

[VERIFICACION]

## Decisiones y riesgos

- **No implemento `prevPos` ni `prevRot` en el port.** Ningún lector del C usa el valor de partida en una rama que
  el port tenga. Implementarlos sería un campo que nadie lee.
- **Las mutaciones de T6R cuentan como prueba** para las filas que no tenían una mía (`Entity_SpawnOnce`,
  `QueueMessage`, `MsgSys_ProcessNextMessage`, `SendMessage`, `Msg_Send`, `CreateHandlerRegData`,
  `inl_ScriptPeek`, `Func_Spawn`, `SpawnEntity`, `FixedGun_Update` y las de la carga). Sus logs están en
  `oraculo_moh\t6r\mut`; no las he vuelto a correr.
- **Los riesgos de cobertura de T6R siguen en pie**, sin ser «igual» falsas:
  - los filtros 1, 2 y 4 de `SendMessage` no corren;
  - `MSG_TICK` no lo atiende ningún guion de los tramos comparados;
  - las operaciones aritméticas y de comparación del intérprete no se distinguen;
  - las banderas que conserva la vida nueva no se prueban;
  - la altura del volumen no decide nada;
  - el contador de los colores animados no desborda.
- **Los dos matices de documentación de T6R** son de columnas o de archivos que no son míos (`equivalente_port` de
  `SpawnEntity`, T5.md:294). No los toco.

## Lo que necesita la fase siguiente

- La revisión de esta vuelta.
- Lo demás, como en `T6_1.md`: el `rand()` de la carga, las holguras de paso, las ramas sin datos (alarma, órdenes
  de nivel 0, 3 y 4, objetivos que se quitan o se cumplen, banderas del guion, `MSG_TICK`, filtros 1, 2 y 4) y la
  fase de imagen.

## Tabla por función (solo las filas que cambian)

| Función | Método | Antes | Ahora | Motivo o prueba |
|---|---|---|---|---|
| `inl_HandlerRefersTo` | T | igual | excepción | solo en vacío: la condición de `Guiones::olvidar`; con `refiere_sin_filtro` o `refiere_nunca` (T6R) pasan todas las pruebas |
| `inl_SetPrevPos` | T | igual | excepción | sin equivalente: `prevPos` del jugador solo vive hasta el primer `Obj_Move` (objects.c:1507); el port no lo guarda y nadie lo lee antes |
| `inl_SetPrevRot` | T | igual | excepción | sin equivalente: lo mismo con `prevRot` (spawn.c:422; lo leen objects.c:1003 y player.c:161 y 241, tras el primer paso) |
| `LoadScene` | T | igual | igual | se añade la mutación `carga_sin_herencia`: 27 grabaciones cambian |
