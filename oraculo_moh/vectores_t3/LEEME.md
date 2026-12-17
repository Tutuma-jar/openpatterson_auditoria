# Vectores de T3 (M01: jugador, armas y mando)

Los lee `tools/oraculo/tests/t3_m01.rs` con `ORACULO_VECTORES` apuntando aquí (y `OPENPATTERSON_DISC`); sin la
variable, las pruebas se saltan con un aviso. Una carpeta por nivel (`1_1` … `9_4`, los 22 de `grabaciones/oraculo`
de LEVEL) con un `.txt` por función, en el formato de `tools/nativo/FORMATO.md`.

## De dónde salen

- `oraculo_moh\t3\todas.sh`: el nativo de cada grabación con `--vectores t3\lista.txt --vectores-max 60` (las 95
  funciones de la tanda T3); deja `t3\w_<nivel>\vectores`. Después se copian aquí.
- `oraculo_moh\t3\rep\todas.sh`: lo mismo con `--vectores-repetidas 1 --vectores-max 2000` y `t3\rep\lista.txt`
  (`PadUpdate`, `PadRead`, `CtlDigitalUpdate`, `Player_Control`, `PlayerApplyOptions`, `CtlActionHeld`,
  `CtlActionPressed`): todas las llamadas, para seguir el mando y la vista paso a paso. Se quedan en
  `t3\rep\w_<nivel>`; no se copian aquí.
- `oraculo_moh\t3\apuntar`: el programa que hace `grabaciones/oraculo/apuntar_1_1.opgrab` (la de `nivel_1_1` con el
  jugador apuntando entre los pasos 60 y 700); su corrida del nativo está en `t3\w_apuntar`.

Como mucho 60 llamadas distintas por función y nivel: las cuentas de las pruebas son de esas.

## Rehacerlos

Con el nativo compilado en `oraculo_moh\target` (`tools/nativo`, `CARGO_TARGET_DIR`), `bash t3/todas.sh` desde
`oraculo_moh`, en segundo plano (unos 10 minutos), y la copia de arriba.

## Qué no traen

- Las funciones `static inline` que el compilador funde con su llamador solo salen donde quedan como llamada.
- Las palabras de la RAM que no cambian no salen en las líneas `mem`: el `PlayerCtl` solo sale entero cuando es
  argumento (`PlayerScale`, `PlayerPitch`…); en `Player_OnDamage`, `lastHitBy` solo sale si cambió.
- El primer fotograma del nativo avanza dos pasos (`g_TickCount` de 1 a 3) y la línea de entrada del paso 2 no se lee
  nunca: en 5_1 y 5_4, donde esa línea es distinta de la del 3, la vista difiere desde el paso 3.
