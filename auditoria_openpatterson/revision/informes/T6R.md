# T6R2: 2.ª revisión de la tanda T6 (M05)

VEREDICTO: OK

E1 y E2 de la primera revisión (ahora `informes/T6R_1.md`) están bien corregidos:
- inl_HandlerRefersTo pasa a «solo en vacío»;
- inl_SetPrevPos e inl_SetPrevRot pasan a «sin equivalente».

Comprobé en el decomp los motivos de E2: los lectores de prevPos y prevRot y el pisado en el primer Obj_Move.

Las 76 «igual» y las 3 «arreglado» tienen cada una una mutación del juego que falla. Lo comprobé así:
- con los resultados de T6;
- volviendo a correr la mutación dudosa (`colocar_mas_1`) y la nueva de LoadScene;
- con 16 mutaciones mías nuevas sobre una muestra de 10 funciones y sobre LoadScene.

No hay errores nuevos. Quedan riesgos de cobertura, que listo abajo, pero ninguna «igual» queda sin una mutación que falle.

En funciones.csv puse `revisada_por = T6R` en las 172 filas de T6.

## Qué se hizo y qué no

Hecho:
- Renombré mi informe anterior a `informes/T6R_1.md`.
- Comprobé el estado del repo: HEAD está en 093c5c7, el árbol está limpio y no hay commits nuevos. No repetí la verificación completa, porque el código no ha cambiado.
- Comparé funciones.csv con mi copia de antes de T6R. Fuera de mis columnas, solo cambian:
  - `resultado`, `prueba`, `commit` y `excepcion` de las tres filas de E1 y E2;
  - el texto de `prueba` de LoadScene.
- El recuento queda en 76 «igual», 3 «arreglado» y 93 excepciones.
- Comprobé E2 en el decomp. Detalle en la sección de E2.
- Crucé `oraculo_moh\t6\rehaz\cobertura_igual.md` con `oraculo_moh\t6\mut\resultados*.txt`. Las 33 mutaciones de T6 que cita la tabla constan como FALLA. Las que llevan «T6R:» son mías de la primera revisión, y fallaron. Las «carga: …» están en `t6\informe_carga.md`.
  - Una tenía dos resultados: `colocar_mas_1` sale PASA en `resultados.txt` y FALLA en `resultados2.txt`, con la misma definición. La volví a correr: **FALLA**.
  - Otra, `crear_sin_init`, sale NO_APLICA en resultados2 y FALLA en resultados4, ya con el texto corregido.
- Corrí 16 mutaciones nuevas, más una de control, en el worktree `T6R2_wt`, ya quitado.
- Instrumenté las ramas de las mutaciones que pasaron para saber si corren alguna vez en los datos.
- `herramientas/comprobar_funciones.py`: RESULTADO OK, antes y después de mis cambios en el CSV.

No hecho:
- No regeneré los vectores.
- No jugué.

Reglas cumplidas:
- no miré moh99_native_making y leí el decomp en local;
- no escribí en el repo ni hice push;
- no usé subagentes;
- quité el worktree de mutación.

## E2 en el decomp

- `Obj_SavePrevPos` (objects.c:1478) copia `pos` y `rot` en `prevPos` y `prevRot`. `Obj_Move` lo llama al empezar (objects.c:1507). Lo que pone `Player_PlaceAtStart` (spawn.c:421-422) solo dura hasta el primer movimiento del jugador.
- anim.c:636 está en `Ai_FollowPath`, que lee el `prevPos` del soldado que sigue un camino, no el del jugador.
- camera.c:614 está en `Camera_Follow`, que lee el `prevPos` del blanco que sigue. En el port eso es la divergencia declarada «Cámara sin retraso».
- player.c:160-161 y 240-241 copian `prevPos` y `prevRot` entre el jugador y la cámara de la muerte. La nota 3 de T6 ya lo cubre.
- El motivo de «sin equivalente» se sostiene.

## Mutaciones nuevas de T6R2 (`oraculo_moh\t6r\mut\resultados_r2.txt`)

Muestra de las 79 filas con la semilla 6007: Func_UnregisterMsg, RegisterMessage, Trigger_SendLeavePlayer, inl_ScopeEntity, Obj_PlaceAtEntity, Func_AddObjective, AnimSpinProp_Create, SpawnEntity, Func_RegisterMsg y Prop_Create. Añadí LoadScene, como pedía la orquestadora.

En la columna «Se corre», G = `t6_m05 guiones_` y R = `replay oraculo`.

| Mutación | Función | Se corre | Resultado |
|---|---|---|---|
| r2_control | ninguna | G | pasa, como debe |
| r2_func_reg_sin_ent | Func_RegisterMsg | G | **FALLA** |
| r2_func_quitar_sin_ent | Func_UnregisterMsg | G | **FALLA** |
| r2_sale_jugador_como_otro | Trigger_SendLeavePlayer | G | **FALLA** |
| r2_colocar_soldado_rot | Obj_PlaceAtEntity | R | **FALLA** |
| r2_colocar_mas_1_t6 (la de T6, repetida) | Obj_PlaceAtEntity, Prop_Create | R | **FALLA** |
| r2_carga_sin_herencia (sin `bsd.inherit()` en `cargar_con`) | LoadScene | R | **FALLA** |
| r2_herencia_sin_disparadores | LoadScene (herencia) | R | **FALLA** |
| r2_herencia_sin_anim | LoadScene (herencia) | R | **FALLA** |
| r2_herencia_sin_partes | LoadScene (herencia) | R | **FALLA** |
| r2_reg_filtro0_no_quita | RegisterMessage | G | pasa |
| r2_reg_sustituye_nunca | RegisterMessage | G | pasa |
| r2_reg_duplica | RegisterMessage | G | pasa |
| r2_func_quitar_todo | Func_UnregisterMsg | G | pasa |
| r2_objetivo_id_texto | Func_AddObjective | G | pasa |
| r2_ambito_ent_ptr | inl_ScopeEntity | G | pasa |
| r2_prop_pos_y | Prop_Create | R | pasa |

¿Corren esas ramas en los datos? Lo medí con `eprintln` en el worktree, con todas las corridas de `guiones_`. El log está en `t6r\mut\instrumento_r2.log`.
- **Ramas que no corren nunca** (las mutaciones no cambian nada con estos datos):
  - RegisterMessage: sustituir un registro con filtro 0 y el registro repetido salen 0 veces;
  - Func_UnregisterMsg: el filtro siempre es 0, en 264 llamadas;
  - inl_ScopeEntity con un puntero: siempre el ámbito propio, en 14550 lecturas.
- **Huecos reales de cobertura**, que son riesgos y no errores, porque esas funciones tienen otra mutación que falla:
  - **Func_AddObjective**: el orden del id y el texto no lo mira nada. En las 226 llamadas, el id y el texto son distintos. Pero `guiones_estado` solo compara `g_ObjectiveCount` y `g_ObjectiveDone`, y `objective_add` llama directamente a `Guiones::objetivo`. El port sigue al C: script.c:1640 saca primero el id. Siguen fallando `objetivo_no_se_anade` y `objetivo_delante`.
  - **RegisterMessage con filtro 0 sobre un registro previo**: corre 40 veces, y sin el `quitar` las pruebas pasan. Sí fallan `registro_al_final` y `registros_tope_40`.
  - **Prop_Create**: subir el objeto una unidad en Y no lo ve nada, probablemente porque el objeto se asienta en el suelo (44a2af7). Sí falla `vida_prop`.
  - **AnimSpinProp_Create**: ya lo dejó dicho T6 (`gira_var5_mas_1` pasa); falla `vida_gira`.

## Riesgos y cosas menores

- **Cobertura**:
  - los de la tabla anterior;
  - los de T6R_1: los filtros 1, 2 y 4 de SendMessage, MSG_TICK, las operaciones del intérprete y las banderas de la vida nueva.
- **Las líneas de equivalente_port no siempre coinciden con 093c5c7**. Por ejemplo, RegisterMessage dice guion.rs:480 y la función está en la línea 518. Viene de antes y no impide localizar el código.
- **`informes/T6.md` cita la revisión como `informes/T6R.md`**, que ahora es T6R_1.md.
- **En funciones.csv solo escribí `revisada_por` en las 172 filas de T6 y `revision_excepcion` de las tres filas de E1 y E2**, ahora «aceptada (T6R2): …». La copia previa está en `oraculo_moh\t6r\funciones.antes_T6R2.csv`.

## Lo que necesita la fase siguiente

Nada bloqueante. Si se amplían las grabaciones, conviene cubrir:
- el orden id/texto de Func_AddObjective, comparando el texto de cada objetivo en `guiones_estado`;
- el reemplazo con filtro 0 de RegisterMessage.

## Qué probar jugando

Lo mismo que en T6R_1:
- el guion al empezar el nivel y al volver tras morir (1_1, 3_2);
- LEVEL2P con dos jugadores;
- el arma fija de 9_4: el cabeceo y morir subido a ella;
- las escaleras de 2_3;
- el fin de nivel al entrar en el volumen de salida.

Además: en el menú de pausa, que el texto de cada objetivo sea el que toca. Es justo lo que las pruebas no miran.

VEREDICTO: OK
