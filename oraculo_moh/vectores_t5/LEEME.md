# Vectores de T5 (M03: enemigos, IA, acoples, recogibles y el V2)

Los lee `tools/oraculo/tests/t5_m03.rs` con `ORACULO_VECTORES` apuntando aquí (y `OPENPATTERSON_DISC`); sin la
variable, las pruebas se saltan con un aviso. Una carpeta por grabación de `grabaciones/oraculo` (`1_1` … `9_4`,
`apuntar_1_1`, `apuntar_stick_1_1`, `apuntar_level2p_12_1`, `arma_fija_9_4`, `lanzar_stick_1_1`, `level2p_12_1`)
con un `.txt` por función, en el formato de `tools/nativo/FORMATO.md`. Las pruebas leen una corrida cada vez: los
archivos con `ctl` pasan de cientos de MB.

## De dónde salen (tres corridas del nativo; cada una sobrescribe las funciones de su lista)

1. `oraculo_moh\t5\todas.sh`: las 90 funciones de T5 (`t5\lista.txt`) con `--vectores-max 60`. De aquí salen
   también la cobertura (`t5\cobertura.py`, `t5\cobertura.txt`, `t5\cobertura_t5.json`) y las llamadas antes de
   la primera diferencia (`t5\antes_de_diferir.py`, `t5\antes_de_diferir.txt`).
2. `oraculo_moh\t5b\todas.sh`: 42 funciones (`t5b\lista.txt`) con `--vectores-max 4000`, para tener todas las
   llamadas de las que se llaman poco (`Obj_DistXZ`, `Obj_QuadrantOf`, `Obj_ProbeMove`, `Attachment_*`, `Pickup_*`,
   `Enemy_OnTouch`, …).
3. `oraculo_moh\t5c\todas.sh`: 10 funciones (`t5c\lista.txt`: `Enemy_Fire`, `Enemy_SetAttachments`,
   `Enemy_UpdateAttachments`, `Enemy_OnDamage`, `Enemy_SpawnHitFx`, `Enemy_Create`, `Dog_Create`,
   `Enemy_InitAttachments`, `Enemy_OnTouch`, `Pickup_Drop`) con `--vectores-max 1500 --vectores-ctl 1`: de cada
   `Obj`, también su `ctl` (`*o.ctl.campo`), y de cada `RenderObj` del `ctl` el id de su modelo
   (`*o.ctl.….render.def.id`). Sin soldados no hay llamadas: `apuntar_level2p_12_1`, `lanzar_stick_1_1`,
   `level2p_12_1` y `3_3` no tienen archivos de esta corrida.

4. `oraculo_moh\t5d\todas.sh` (REHAZ T5): `Enemy_SetAttachments` de `4_2`, `4_3`, `5_3` y `9_2` con
   `--vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1`: además, en cada llamada, los campos del `Obj` del
   jugador (`*g_pPlayerObj.campo`), para comparar hacia dónde salen las granadas y lo que se suelta. Sustituyen a
   los de la corrida 3 de esas cuatro grabaciones (que quedan en `t5d\anteriores`): son las mismas 1500 llamadas y,
   sin las líneas del jugador y el valor de antes de las líneas `mem` (restos del anfitrión en la memoria recién
   reservada para la granada), los archivos son idénticos (`t5d\comprobacion.txt`).

5. `oraculo_moh\t5e\correr_set.sh` (3.ª vuelta de T5): `Enemy_SetAttachments` de `4_2`, `4_3`, `5_1`, `5_3`, `7_2`,
   `9_2` y `arma_fija_9_4`, con lo de la corrida 4 y además, al volver, las granadas de la lista
   (`despues *granada[H].rot.y`, `.speed`, `.vel.y`): una granada creada en un hueco que ya fue granada no saca en
   `mem` lo que no cambió. Sustituyen a los de las corridas 3 y 4 (que quedan en `t5e\anteriores`): sin las líneas
   nuevas y las `mem`, los archivos son idénticos.
6. `oraculo_moh\t5e\correr_alerta.sh` (3.ª vuelta de T5): `Enemy_AlertOthers` y `Enemy_AlertStep` de `3_1` (pasos
   886-916), `4_1` (118-215), `4_2` (352-385), `5_1` (443-475), `5_3` (251-290), `7_1` (216-335) y `9_2` (1103-1175)
   con `--vectores-repetidas 1 --vectores-pasos A-B --vectores-max 4000`: todas las llamadas de esos pasos, con la
   cola de la voz (`*g_AlertQueue.campo`, antes y después), de `Enemy_AlertOthers` la lista de objetos en su orden
   (`*g_pObjectList[i].handle`, `.type`, `.varBits`) y de `Enemy_AlertStep` el que da la voz y el último apuntado
   (`a`, `b`, como un `Obj`). Sustituyen a los de la corrida 1 de esas siete (en `t5e\anteriores`); en las demás
   quedan los de la corrida 1, sin la cola, que la prueba aparta.

Las trazas de las corridas 2 y 3 son idénticas byte a byte a las de la 1 (`cmp`): las tres son la misma partida.

## Rehacerlos

Con el nativo compilado en `oraculo_moh\target` (`tools/nativo`, `CARGO_TARGET_DIR`, `OPENPATTERSON_DECOMP`) y
`target/release/oraculo` del repo, `sh t5/todas.sh`, `sh t5b/todas.sh` y `sh t5c/todas.sh` desde `oraculo_moh`, en
segundo plano, y en ese orden copiar `w_<grabación>\vectores\*.txt` a `vectores_t5\<grabación sin nivel_>\`. La
tercera tarda unos 12 minutos y ocupa unos 20 GB.

7. `oraculo_moh\t6` (T6, nota del jugador agachado): `agachado_1_1\Enemy_SetRangeVars.txt`, de la grabación
   `t6\agachado_1_1.opgrab` (la de `nivel_1_1` con el jugador agachándose en el paso 30 y sin levantarse; la hace
   `t6\cabeceo` con `agachado`), `--vectores-max 4000`, y `agachado_1_1\jugador_agachado.txt`, el `PL_CROUCHED` de
   `jugador.ctl.flags` por paso, sacado de la traza de esa corrida. La prueba `enemy_set_range_vars` compara con él
   la rama agachada (1767 llamadas).
