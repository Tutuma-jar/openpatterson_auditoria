# Vectores de T4 (M04: animación, programas de animación, matrices, poses y texturas animadas)

Los lee `tools/oraculo/tests/t4_m04.rs` con `ORACULO_VECTORES` apuntando aquí (y `OPENPATTERSON_DISC`); sin la
variable, las pruebas se saltan con un aviso. Una carpeta por nivel (`1_1` … `9_4`, los 22 de `grabaciones/oraculo`
de LEVEL) con un `.txt` por función, en el formato de `tools/nativo/FORMATO.md` (con lo que se añadió en T4: el
`render`, la `ai`, los canales, los programas del `ObjDef` y las poses).

## De dónde salen

- `oraculo_moh\t4\todas.sh`: el nativo de cada grabación con `--vectores t4\lista.txt --vectores-max 60` (las 128
  funciones de la tanda T4); deja `t4\w_<nivel>\vectores`, que se copian aquí.
- `oraculo_moh\t4\extra.sh`: las otras 6 grabaciones de `grabaciones/oraculo` (apuntar_1_1, apuntar_stick_1_1,
  arma_fija_9_4, lanzar_stick_1_1, level2p_12_1 y apuntar_level2p_12_1), solo con la cobertura (`t4\extra\<grabación>`).
- `oraculo_moh\t4\cobertura.py`: la cobertura de las 128 funciones en las 28 grabaciones (`t4\cobertura.txt`,
  `t4\cobertura_t4.json`).

Como mucho 60 llamadas distintas por función y nivel: las cuentas de las pruebas son de esas.

## Rehacerlos

Con el nativo compilado en `oraculo_moh\target` (`tools/nativo`, `CARGO_TARGET_DIR`, `OPENPATTERSON_DECOMP`),
`bash t4/todas.sh` desde `oraculo_moh`, en segundo plano (unos 20 minutos; 7 GB), y la copia de arriba.

## Lo que se añadió al rehacer T4

- `arma_fija_9_4/`: `AnimCmd_GetQuadrant`, `AnimCmd_FindScenePoint` y `Ai_FindScenePoint` de
  `oraculo_moh\t4b\af94.sh` (`--vectores t4b\lista.txt --vectores-max 400`), y `AnimCmd_SendMsgSelf` y `Msg_Send` de
  `t4b\msg.sh` (`--vectores t4b\lista_msg.txt --vectores-max 400`).
- `1_3/`: `AnimCmd_SendMsgSelf` (sustituye al de 60, del que es un superconjunto) y `Msg_Send`, de `t4b\msg.sh`.
- Las trazas de esas corridas son idénticas a las de antes (`cmp`).

## Lo que se añadió en la tercera entrega de T4

- `1_3/AnimCmd_Query.txt` y `1_3/Ai_CanSee.txt`: de `oraculo_moh\t4c\q13.sh` (`--vectores t4c\lista_q.txt
  --vectores-max 6000`, las dos funciones en la misma corrida), filtradas con `t4c\filtrar.py`: las llamadas 1 a 60
  (idénticas a las de antes) y las de los pasos 1440 en adelante (el jugador muere en el 1449). Quedan 386 y 142.
  Las corridas enteras (2327 y 421 llamadas) están en `t4c\q13\vectores`. La traza es idéntica a la de
  `t4r2\q13`. Las de antes están en `t4c\*.antes.txt`.
