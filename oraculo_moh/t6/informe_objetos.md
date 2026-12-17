# T6: los objetos del escenario (`prop.c`, `spin_prop.c`) frente al port

Lo he hecho solo leyendo, sin tocar el repo. Fuentes: el C del decomp, el port, los vectores de `vectores_t6`, las
trazas `t6/w_*` y los `.estado` del repo. Para ver el estado interno del port (variables y canal del programa
de animación) he escrito una sonda fuera del repo: `scratchpad/sonda`, compilada con
`CARGO_TARGET_DIR=oraculo_moh/target_t6b`. La sonda corre la grabación como `oraculo port` e imprime cada paso
los `Mundo::objetos` de un tipo. También he sacado la traza del port de 1_1 con el `target/release/oraculo.exe`
que ya estaba compilado.

## Resumen

| Función | Veredicto |
|---|---|
| Obj_SetBoundsFromBox | Sin equivalente en el port. No hace falta: solo afecta a `BREAKABLE`, `ANIM_PROP` y `BOX_GHOST`, que no chocan con nada, y su esfera solo sirve para la vista y el borrado fuera de pantalla (declarados). |
| Prop_OnTouch | Sigue al C (daño, `MSG_HURT`, roto y lo que suelta, sonido por modelo, culatazo con producto escalar y alcance, truco del daño ×4). Dos detalles menores, en el apartado. |
| Prop_Create | Sigue al C. El suelo a menos de 55 está declarado, pero el párrafo describe mal el original (ver abajo). Las diferencias de pos.y en 3_2 y 5_4 entran en "El suelo con varias zonas" y "todas las zonas". |
| FixedGun_Draw | Solo dibujo (app/src/lib.rs:1624). Sigue al C, con escala 1 (declarado "Sin escala de objetos"). |
| FixedGun_Update | Giro y disparo como el C (la guiñada sale idéntica en los pasos 260-279 de arma_fija_9_4). **No declarado:** (a) el cabeceo no lee el mando como el C; (b) el orden jugador/arma adelanta un paso `GVAR_MANNED` y retrasa un paso `ctl.yaw`. |
| FixedGun_OnTouch | En el C no hace nada (60 de 60 vectores devuelven 0, sin efectos). El port no tiene equivalente. Correcto. |
| FixedGun_Create | Sigue al C (`GVAR_BASE_YAW`, esfera de 100 con centro en −50, fogonazo). El bloque de IA no se usa (declarado: consulta 46). |
| AnimProp_Update / AnimProp_Create | Siguen al C. En 5_1 (3600 llamadas) no hay diferencias de posición. |
| SolidProp_Update / SolidProp_Create | Siguen al C. En 2_1 (8966 llamadas) no hay ninguna diferencia de 1776 en 1800 pasos. Las diferencias de número en 2_2, 2_3 y 5_1 son de la cola de creación (declarado). |
| BoxProp_Draw | Solo `seen` y la cuenta fuera de pantalla: declarado ("Nada se borra fuera de la vista" y "Los objetos fijos están siempre"). |
| BoxProp_Create | Sigue al C (caja de \|tamaño\|/2; la fantasma sin caja; las demás dañables, la `TYPE_BOX` atravesable). |
| Alarm_Create / Update / OnDelete / Start | 0 llamadas en el nativo, así que no hay datos. Leyendo, el port sigue al C salvo el truco de la alarma (sin pantalla de trucos, declarado de forma indirecta), el final del toque estimado por duración y la voz 0 (detalles). |
| AnimSpinProp_Update / AnimSpinProp_Create | Siguen al C. La diferencia de 1_1 no está en ellas (pregunta 1). |

## Las preguntas

### (1) Por qué el 1771 de 1_1 difiere desde el paso 6, y quién tiene razón

El programa 0 del modelo del 1771 (lo he volcado con la sonda) empieza así:

`13000002 0` (var2=0), `13000006 1E0` (var6=480), `0400000b …` (velocidad 0), **`1e000000 000a0000`**, `16010000`, …

- `1e000000 000a0000` es `AnimCmd_RandomVar` (anim_cmd.c:641). Escribe en la var0 un número al azar de 0 a 10: primero `rand()%100` y luego `lo + rand()%(hi-lo+1)`.
- `16010000` es la espera, con la máscara que la lee de la var0 (`espera = var0 − 1`).
- Después pasa al programa 1, que pone la velocidad a 20 y suma 1 a la var2 en cada paso.

Lo que da cada lado:

- **Nativo** (vectores 1_1/AnimSpinProp_Update): tras la creación, `vars[0]=5` y `wait=4`. Las llamadas de los pasos 2 a 5 bajan la espera a 0. En la llamada 5 (paso 6) arranca el programa 1 (`speed=1310720`, `vars[2]=1`) y `Obj_Move` lo mueve 20 en ese mismo paso.
- **Port** (sonda): `vars[0]=9` y `espera=8`. La espera llega a 0 en el paso 9 y el programa 1 arranca en el **paso 10**.

Desde ahí los dos avanzan lo mismo por paso (+651264 en x, +1134592 en z), con 4 pasos de retraso en el port. Por eso pos.x/z difieren durante 481 pasos. Con la var2 también 4 pasos atrás, el port lo borra en el 491 y el nativo en el 487: es el "objetos de tipo 1771 desde el paso 487 (4 pasos)".

**Ninguno de los dos se equivoca en estas funciones.** `AnimSpinProp_Create` (la var1 con el var5 antes de `Obj_SetAnim`/`Obj_UpdateAnim` de `Entity_SpawnPosed`), `AnimSpinProp_Update` y `AnimCmd_RandomVar` del port (anim.rs:903) hacen lo mismo que el C. La causa es el flujo de `rand()`:

- He recorrido el LCG desde la semilla 1. El port llega al paso 0 con 511 llamadas, al paso 1 con 514, y el nativo al paso 1 con 557.
- El port saca para el 1771 las llamadas 512 y 513: `seq[512]%11 = 9`. El primer par que da 5 es el 514-515, justo detrás de las 513 llamadas a `psx_rand` que registra el nativo en la carga.
- Es decir, cuando se crea el 1771 el nativo lleva unas 2 llamadas más que el port, y hacia el final del paso 1 ya son 43 más.

Es el mismo "primera diferencia: paso 1 rand.semilla" de casi todos los `.estado`. Según el C, el valor correcto de la var0 es el que dé el `rand()` en el estado del juego de verdad. El port acertará cuando su flujo de `rand()` en la carga y en el paso 1 cuadre con el del nativo. La causa está fuera de estas funciones (habría que buscar quién gasta esas llamadas de más en la carga del nativo). El párrafo "Semilla de la grabación" de divergencias.md cubre la siembra, pero no el número de llamadas.

### (2) La ametralladora fija: ¿cabecea con el stick o con la cruceta sin triángulo?

`Player_UpdateMounted` (player.c:410) no lee los ejes: solo la acción para bajarse y la colocación detrás del arma. El mando lo lee `FixedGun_Update` (prop.c:328-334):

```c
input = CtlDigitalUpdate(pad, AXIS_PITCH, 0);          /* useButton = 0 */
if (input == 0 && g_PadAnalog[pad] != 0) {
    input = CtlAxisValue(pad, AXIS_PITCH, 0);          /* stick derecho Y (eje 1) */
    if (input == 0)
        input = CtlAxisValueWith(pad, 0, 2, 0);        /* stick izquierdo Y (el de AXIS_WALK) con la config. del cabeceo */
}
```

En el esquema 1, el control digital `AXIS_PITCH` es arriba/abajo con `button = PAD_TRIANGLE` y `held = 1` (control.c:419). Como `useButton = 0`, `CtlDigitalUpdate` (control.c:133-142) **no mira el triángulo**. Por tanto, en el C el arma cabecea:

1. con la cruceta arriba/abajo, **sin triángulo** (y también con él);
2. si no, con el stick derecho vertical;
3. si no, con el **stick izquierdo vertical** (`g_CtlAxesOn` es 1 en el esquema 1, control.c:426).

El port (arma_fija.rs:361) solo lee `j.ejes[CABECEO].leer(c.mirar, …)` más el ratón. `c.mirar` sale de `mando::comando` (mando.rs:153): es la cruceta **solo con triángulo**, o el stick derecho. Sin triángulo, la cruceta va a `c.andar`, que montado no se usa, y el stick izquierdo vertical también va a `c.andar`. **Diferencia no declarada:**

- montado, la cruceta arriba/abajo sin triángulo no cabecea en el port y en el C sí;
- tampoco cabecea con el stick izquierdo.

(La guiñada sí cuadra: `CtlDigitalUpdate(pad, AXIS_YAW, 1)` en el esquema 1 no tiene botón, y el analógico es el stick 2, izquierdo X, que es `c.girar`.) Ninguna grabación lo prueba: en arma_fija_9_4 el `rot.x` del arma del nativo es 0 en todos los pasos.

Lo que sí miden los datos de arma_fija_9_4: la guiñada del arma (`rot.y` y la var8) es **idéntica** en el nativo y el port en los pasos 260-279 (65536, 262144, 655360…), con la rampa de `CtlDigitalUpdate` y `(spin*3+input)>>1`. Además, dos efectos de orden no declarados:

- **`GVAR_MANNED`/`GVAR_WAS_MANNED` (vars 9 y 10) pasan a 1 en el paso 241 en el port y en el 242 en el nativo.**
  - En el C, el arma va antes que el jugador en `g_pObjectList`. La cadena de la traza es cámara 00020001 → … → arma 00150014 → … → jugador 00030002.
  - Así, el `REQ_GUN_TAKEN` que pone `Player_UpdateMounted` en el paso N lo ve el programa del arma en el N+1. El `Obj_UpdateAll` borra el `request` justo tras el `onUpdate` del arma, no tras el del jugador.
  - En el port, el jugador se mueve antes que los objetos (`Mundo::paso`: el `paso_montado` en mundo.rs:311 va antes que `paso_objetos` en mundo.rs:400). El arma ve la petición en el mismo paso.
  - Con ello, la cámara se pone a la altura del arma y el disparo podría arrancar un paso antes.
- **`jugador.ctl.yaw` va un paso por detrás en el port** (arma_fija_9_4.estado: "desde el paso 260 (20 pasos): nativo 65536 port 0").
  - En el C, `Player_UpdateMounted` copia `o->rot.y` cuando el arma ya ha girado en ese paso. En el port, `paso_montado` copia el giro del paso anterior.
  - El párrafo "Las plataformas solo llevan al jugador" admite que "el jugador se mueve antes que los objetos", pero solo para el arrastre de las plataformas, no para el arma.

Lo demás de `FixedGun_Update` sigue al C:

- el disparo (`CtlActionHeld(CTL_FIRE)` → `GVAR_FIRING`; la espera de 2; la bala desde 0x94 → 0x38 con la matriz del paso anterior; la rapidez 600 + `rand%70`);
- el casquillo con `RAND(100) ≥ 0x33`, la vibración, `Camera_Shake(5,3)`, `g_LevelShots++` y el retroceso `RAND(20)-10`, `RAND(66)-33`, `RAND(40)-20` sumado a la guiñada y al cabeceo de la bala;
- el sonido 0xB del banco 1;
- el tope de ±0x294 alrededor del giro de la entidad;
- `base` = y del arma − (suelo + 0x5F);
- el paso del cabeceo `>>3` limitado a ±0x30000 entre base−0x3C y base+0x6E.

Lo declarado en "La ametralladora fija", que el port cumple:

- nadie más la maneja;
- tiene una sola pieza;
- no hace `RIDE_ON`, `ST_GOT_OFF` ni `OBJ2_BLOCKS_SIGHT` (port: `MONTADA_ANTES = 0`);
- sin jinete no dispara y la petición sobrevive (port: `soltar`);
- la cámara cambia de golpe y `rot.x` se calcula contra `MIRA_LEJOS = 200`, sin `lookGoal.x/z` ni `lookHeight = base−2`;
- los disparadores leen el mando del jugador 0.

### (3) Qué compara hoy `replay oraculo` de estos objetos y qué se queda fuera

`tools/oraculo/src/volcado.rs` vuelca de los tipos 0x1770-0x177A:

- `pos.x`, `pos.y` y `pos.z` (la posición de su entidad, 16.16) y `health` (`Objeto::vida`), en `CAMPOS_OTROS`;
- el número de objetos de cada tipo y su emparejamiento (los "sin pareja");
- las globales `g_LevelPropsBroken`, `g_LevelHits` y `g_LevelShots` (los disparos de la ametralladora montada);
- del `PlayerCtl`, `yaw` y la posición del jugador montado;
- con el comparador P, los `Sound_Play`: golpe de `Prop_OnTouch`, disparo de la ametralladora, aviso 0x13 y sirena de la alarma;
- los recogibles que suelta un objeto roto (tipo 0x65).

Lo que no se compara, función por función:

- **Prop_OnTouch**: `OBJ_DEAD`/`OBJ_BROKEN` (`flags`), `MSG_HURT` a su guion, `state |= ST_DIED`, `OBJ2_HIT_COUNTED` del proyectil, el valor que devuelve.
- **Prop_Create / SolidProp_Create / BoxProp_Create / AnimProp_Create**:
  - `flags`, `flags2`, `collideMask`, `instance`, `offscreenFrames/Left`, `maxHealth`, `prevPos/prevRot` y `rot`;
  - la caja de choque (planos, `boundRadius`, `boundLocal`, `bound`), es decir, la geometría que de verdad para balas, granadas y personajes;
  - la escritura del suelo en la **definición de la entidad** (`edef->hdr.pos.vy`), que el port no guarda en la entidad.
- **Obj_SetBoundsFromBox**: `boundLocal` y `boundRadius` (vectores 1_3: 13,−8 r=62 y 64,−58,−48 r=188).
- **AnimProp_Update / SolidProp_Update / AnimSpinProp_Update**: `rot` (los que giran: el 1771, las puertas), `spin`, `vel`, `speed`, las variables del programa y el canal (`animIdx`, `wait`, `pos`). En 1_1 hoy se ve el retraso solo por la posición. Tampoco `state/request/scriptFlags` ni lo que manda el programa (mensajes `SendMsgSelf`).
- **AnimSpinProp_Create**: la var1 = var5 y `OBJ_ACTOR`.
- **FixedGun_Update**:
  - `rot.y` y `rot.x` del arma: hoy la guiñada solo se nota por `jugador.ctl.yaw`, y el cabeceo nada;
  - las variables `GVAR_*`: `FIRING`, `WAIT`, `MANNED` (la diferencia de un paso de arriba no sale en el `.estado`), `KICK_*` y `YAW`;
  - `request` (`REQ_GUN_RELEASED`);
  - de la cámara: `eyeHeight`, `eyeOff`, `eyeGoal`, `lookHeight` y `lookGoal`;
  - la vibración, el temblor, el fogonazo y el casquillo (`DelayedSound`).
  - **Ojo:** el C crea las balas de la ametralladora montada como `TYPE_ENEMY_BULLET` (0x13F4) con `OBJ_PLAYER_SHOT` (prop.c:377). El volcado del port las pone como `TYPE_BULLET` (0x13F6) porque su tirador es un jugador (volcado.rs, `(Clase::Bala, Tirador::Jugador(_)) => TYPE_BULLET`). Cuando una grabación dispare con el arma, el comparador las verá como objetos sin pareja de tipos distintos, no como posiciones distintas.
- **FixedGun_Create**: `vars[GVAR_BASE_YAW]`, `boundRadius=100`, `boundLocal.vy=−50` y el `AiBlock`.
- **FixedGun_OnTouch / FixedGun_Draw / BoxProp_Draw**: no afectan a la simulación del port (dibujo y `seen`); nada que comparar.
- **Alarm_***: el objeto `TYPE_ALARM` (0x20) no está en `TIPOS`. Tampoco se comparan `g_AlarmPoint`, `g_pAlarmObj`, `frames`, el `REQ_ALARM` de los soldados (solo por su efecto), `MSG_ALARM` ni `Sound_StopVoice`. Solo los sonidos, con P.

## Función por función: detalles

- **Obj_SetBoundsFromBox** (prop.c:14). La esfera es (lado mayor + 30) / 2 y el centro está en el medio. El port no la calcula: `escenario::cajas` no da caja a `BREAKABLE`, `ANIM_PROP` ni `BOX_GHOST` (game/src/escenario.rs:1049-1056), igual que el C (`numPlanes = 0`, `collideMask = 0`, `OBJ2_NO_TOUCH`). Sin efecto en la simulación.

- **Prop_OnTouch** (prop.c:31) → `Mundo::tocar_objeto` (proyectil.rs:2291) y `culatazo_a_objetos` (proyectil.rs:2787).
  - Cuadra:
    - `danable` = `TYPE_PROP`, `TYPE_BOX` y `TYPE_BOX2`, los que tienen `onTouch = Prop_OnTouch`;
    - las explosiones dañan y no suenan;
    - los disparos de enemigos no dañan pero suenan;
    - `Obj_Hurt` con salud a 0 y la marca de muerto; `MSG_HURT`; `OBJ_BROKEN` una vez, `g_LevelPropsBroken++` y lo que suelta;
    - el sonido 0x23/0x25/0x27 con vol 0x20000, tono 0x10000/0x4000 y alcance 1;
    - el acierto, una vez por proyectil y nunca en el culatazo;
    - el culatazo con `PART_HIT5` en la primera pieza, `d·dir ≥ 0` → nada, y el alcance `(r_pieza + r_obj)² − d² > 0`, con ×4 por el truco del daño.
  - Comprobado con el vector 1 de 1_2 (paso 496): jugador con `parts[0].kind = 5`, d = (207, 87), dir = (4088, 264), producto > 0. El C devuelve 0, el port hace `continue`, y la salud no cambia en ninguno de los dos.
  - Los 213 vectores guardados (1_2, 2_2, 3_2, 3_3, 4_2, 5_1) devuelven todos 0: son el jugador sin culatazo de frente o soldados (tipo 0x1402, que el C ignora).
  - Detalles menores, sin efecto con los datos:
    - el C daña con cualquier proyectil que no sea `OBJ_ACTOR` (por ejemplo, una bala de la ametralladora sin jinete), y el port solo con los del jugador. Es inalcanzable porque el arma nunca dispara sola en el port (declarado);
    - el C no suena en una `TYPE_BOX`, que no tiene `render`, y el port miraría `d.modelo` de su `ObjDef`.
  - Diferencias de datos que **no** son de esta función:
    - 5_1, `obj(1770).health` desde el paso 448 (nativo 3, port 1,5). En el paso 447 la bala del jugador da en el nativo a un soldado (`g_LevelHits`, salud del 1402) y en el port en el objeto. El jugador ya va por otro sitio desde el paso 3. Además, la bala se para en la caja más cercana del tramo (declarado: "Los objetos del escenario", `Caja::corte_cara`).
    - 5_1, `g_LevelPropsBroken` desde el paso 1360. Los dos objetos 0x1770 los rompe en el nativo la explosión del guion (`Func_Effect` y `Script_DeleteObj` en los pasos 1360-1361). Declarado: "Las explosiones de los guiones (`Entity_SpawnEffect`) no hacen daño".

- **Prop_Create** (prop.c:137).
  - El port hace caja de seis planos a `TYPE_PROP` y no a `BREAKABLE`, con la vida de la entidad, y lo pone en el suelo a menos de 55.
  - Divergencias.md (Mundo, "Los objetos fijos están siempre") dice: «Un `TYPE_PROP` a menos de 55 del suelo se pone en él desde el principio (el original lo hace en la entidad, así que vale desde que se vuelve a crear)». **El paréntesis no describe bien el C.**
    - `Prop_Create` deja `obj->pos` sin ajustar y escribe el suelo en la definición. Pero `SpawnEntity`/`SpawnEntityDef` llaman después a `Obj_PlaceAtEntity` (spawn.c:20-28, 56 y 75), que relee esa definición ya ajustada.
    - Así que en el C el objeto está en el suelo **desde la primera creación**. Lo confirma el nativo: el vector de 1_2 cambia la definición de y=−8 a −2 y el objeto sale en la traza con `pos.y = −131072` (−2) en el paso 15; el port da lo mismo (1_2 no tiene diferencias de 1770).
    - El port hace lo que el C; solo hay que corregir el texto.
  - 3_2 (`obj(1770).pos.y` desde el paso 1: nativo −904, port −901) y 5_4 (−354 frente a −305): el port lo ha bajado y el nativo no (el vector de 3_2, llamada 2, no escribe la definición). Lo más probable es que salga de la búsqueda del suelo: el C mira solo las zonas cargadas (`Floor_ListZones`) y compara la y en 16.16 (`World_FloorAt`), y el port mira todas las zonas, en unidades. Declarado en "El suelo con varias zonas (research BY1)" y "Se dibuja el nivel entero" (todas las zonas). No he medido cuál de las dos reglas lo decide.

- **FixedGun_Draw** (prop.c:208) → app/src/lib.rs:1624-1647. El retroceso hacia atrás en z, `rot.x + KICK_X` y `rot.y + KICK_Y`, sin alabeo. El C usa la matriz con escala (`obj->m`) y el port escala 1: declarado en "Sin escala de objetos". `Flash_Draw` lo lleva el fogonazo de app/src/efectos.rs (no lo he revisado más).

- **FixedGun_Update**: en la pregunta 2.

- **FixedGun_OnTouch** (prop.c:422): `Obj_Collide` sin planos. Los 60 vectores de arma_fija_9_4 (paso 172 en adelante, con el jugador) devuelven 0 y no cambian nada. El port no lo tiene. Correcto.

- **FixedGun_Create** (prop.c:432) → mundo.rs:493-499 (`GUINADA_BASE = rot[1]`), arma_fija.rs (`RADIO_LIMITES = 100`, `CENTRO_LIMITES = −50`). El port no tiene `wallRadius` ni el `AiBlock`, que no se leen (declarado: "La consulta 46 no corre…").

- **AnimProp_Update / SolidProp_Update** (prop.c:507 y 558) → `paso_objetos` → `animar_objeto(…, true)`, luego `borrar_bits` (`state = request = scriptFlags = 0`) y `mover_objeto` (`Obj_Move`, no `OBJ_FROZEN`). Los disparadores son 5 y 10, el número del `Obj_Create`. En 2_1 (8966 llamadas a SolidProp_Update) y 5_1 (3600 a AnimProp_Update) no hay diferencias de posición.

- **AnimProp_Create / SolidProp_Create** (prop.c:513 y 564). Equivalentes: `anima`/`mueve` en escenario.rs:1098-1103; caja solo para `SOLID_PROP`, que sigue a su entidad (`caja_de`). Las diferencias de número (2_2 y 2_3 en los pasos 14 y 1304, 5_1 en el 1063) son de un paso: el nativo crea con la cola (`Entity_SpawnOnce` → `SpawnQueue_Step` en `Frame_IdleStep`). Declarado: "Nada depende del tiempo de CPU" (cola de entidades).

- **BoxProp_Draw / BoxProp_Create** (prop.c:606 y 616).
  - La caja es ±\|tamaño\|>>1 (escenario.rs:1053-1055); la fantasma no tiene caja; las balas atraviesan la `TYPE_BOX` (`DefObjeto::atraviesa`, proyectil.c:322).
  - El nativo borra cajas y objetos fuera de pantalla o en la vida nueva:
    - 9_2: las dos 0x1777 se borran en el paso 427, en una vida nueva, y vuelven en el 852;
    - 1_3: las 0x1778 se borran en los pasos 420 y 453 con `Obj_TickOffscreen`.
  - El port los mantiene. Declarado: "Los objetos fijos están siempre" y "Nada se borra fuera de la vista".

- **Alarm_Create** (prop.c:702) → `encender_alarma` (alarma.rs:132).
  - Cuadra: el tono por misión (4/8/9 → 0x10000; 3 → 0x8000 en el nivel 1 y 0x10000 en los demás; 2/5 → 0x8000; si no, el que se pide), el aviso 0x13 con 0x10000/0x3333 sin posición (`OBJ_CENTER_SOUND`), y `REQ_ALARM` a los soldados vivos, menos quien la da por la orden 73 (`AnimCmd_Alarm`: `o != obj`; `Alarm_Start` a todos, y el port pasa `None`).
  - Falta el truco "Temperamental Tocsin" (`CHEAT_ALARM`: sonido de una tabla de 25 y tono al azar, con sus `rand()`). Divergencias.md no lo nombra; solo dice que no hay pantalla de trucos ("Pantallas de la shell que faltan"), así que no se puede encender.

- **Alarm_Update** (prop.c:786) → `paso_alarma` (alarma.rs:206).
  - Cuadra: los 0x708 pasos, el punto caído (con "Los objetos rotos cuentan como muertos", declarado) y el intervalo de 0xA VSync = 5 pasos (el `jitter` siempre es 0, en las dos llamadas).
  - El toque acaba en el port por la duración de la muestra (`esc.duracion`), no por el estado de la voz (`g_VoiceState[voice] != 1`), que en el C puede acabar antes si otro sonido le roba la voz. No está declarado; es menor.
  - Sin datos del nativo (0 llamadas).

- **Alarm_OnDelete** (prop.c:831) → `apagar_alarma`. El C solo para la voz si es > 0: con la voz 0 la sirena sigue sonando. El port siempre la quita. Detalle no declarado, sin datos.

- **Alarm_Start** (prop.c:845) → `alarma_de_guion` (alarma.rs:100): el último punto con ese id; si su entidad es la que lo nombra y está muerta, nada; si ya suena, `frames = 0x709`. `MSG_ALARM` a los objetos de la entidad del punto (en el C, con `Msg_Send`, encolado). Con `point->entity = −1`, el C leería `entityList[−1]`; el port lo toma como vivo.

- **AnimSpinProp_Update / AnimSpinProp_Create** (spin_prop.c:8 y 23) → `paso_objetos` (mundo.rs:540-558) y `add_objeto` (mundo.rs:485-491).
  - Cuadra: la var6 frente a la var2 antes de animar; programa sin disparadores; giro de las vars 3-5 << 16 aplicado por `Obj_Move` en el mismo paso; borrado. Sin caja y con `collideMask 0`.
  - Ya está en divergencias.md ("Los objetos del escenario": «El objeto que gira… como en el original»), y es cierto. La diferencia de 1_1 sale del `rand()` (pregunta 1).
