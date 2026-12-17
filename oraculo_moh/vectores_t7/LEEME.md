# vectores_t7: los datos del nativo de la tanda T7 (M06)

Una carpeta por grabación del oráculo (`grabaciones/oraculo/*.opgrab` del repo, 29) y `cohete_7_1` (el escenario del
bazuca, abajo). Las lee `tools/oraculo/tests/t7_m06.rs` con `ORACULO_VECTORES` apuntando aquí. Nada de esto entra en
el repo.

## Cómo se hacen

Con el nativo actual (`tools/nativo`, `ORACULO_TARGET=…\oraculo_moh\target`) y el `oraculo` del repo:

```
oraculo nativo <cue> <grabación.opgrab> <carpeta> --vectores <lista> [opciones]
```

Los guiones están en `..\t7\todas_*.sh` y las listas en `..\t7\lista_*.txt`:

| corrida | lista | opciones | lo que deja aquí |
| --- | --- | --- | --- |
| `va_<g>` | `lista_a.txt` (explosión, ráfagas, restos, casquillos, indicador, textos, fundido, chispas, `SoundBank_TonePitch`) | `--vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000` | esos `<función>.txt` |
| `vb_<g>` | `lista_b.txt` (`Sound_ToListener`, `Sound_DistVolume`, `Sound_CalcVolume`, `Sound_FindFreeVoice`, `Sound_StartVoice`, `Sound_Play`) | `--vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1` | esos `<función>.txt` |
| `vc_<g>` (13 con restos) | `lista_c.txt` (`Debris_UpdateParts`) | como `va_` | `Debris_UpdateParts.txt`, sin las líneas `*unused` (el `Obj` que se vuelca entero y no se usa; con ellas pasaban de 5 GB) |
| `va_cohete_7_1` | `lista_d.txt` (humo, cohete, explosión, restos) | como `va_` | los de `cohete_7_1` |
| `ve_cohete_7_1` | `lista_e.txt` (la `lista_a` para el cohete: `Burst_Update`, `Debris_Update`, casquillos, textos…) | como `va_` | los que faltaban en `cohete_7_1` |

Los archivos sacados de las trazas del nativo (`..\t7\w_<g>\<g>.traza.txt`, las corridas con `--presentacion 1`, y
`va_cohete_7_1`):

- `explosiones.txt` (`..\t7\explosiones.py`): cada explosión, con su paso, su posición, la semilla y la ventana de
  daño y de temblor.
- `voces.txt` y `yaw.txt` (`..\t7\voces.py`): el volumen de cada voz (`g_Voices[i].volume`) y la guiñada de la vista
  del jugador 0 (`jugador.ctl.yaw`) en los pasos en que cambian.
- `textos.txt` (`..\t7\textos.py`): los textos en pantalla (`g_Texts`, id y pasos que les quedan) en los pasos en que
  cambian.

## cohete_7_1

Ninguna grabación del oráculo dispara el bazuca, así que `Smoke_*` y `Rocket_Create` no corrían. `..\t7\cohete` (un
programa de cargo que depende de `sim`) toma `grabaciones/oraculo/nivel_7_1.opgrab`, la corta a 400 pasos y cambia
los mandos del jugador 0: quieto, cambia de ranura en los pasos 40 y 90 (del Garand al bazuca, que en 7_1 empieza
con 2 cohetes), dispara en 160–163 y en 300–303 y gira a la izquierda en 200–229. Sale `..\t7\cohete_7_1.opgrab`, que
corren `va_cohete_7_1` y `ve_cohete_7_1`.

```
cargo run --release --manifest-path ..\t7\cohete\Cargo.toml -- <repo>\grabaciones\oraculo\nivel_7_1.opgrab ..\t7\cohete_7_1.opgrab
```

## Otros archivos de `..\t7`

- `recuento.py` → `recuento.json` y `ejecucion.json`: las llamadas de cada función de T7 en las 30 corridas (los
  `llamadas.txt`).
- `sonidos_p.py`: las llamadas a `Sound_Play` (de los vectores) antes de la primera diferencia de sonidos del
  comparador P de cada grabación (los `.estado` del repo). Los sonidos de la carga (paso 0 de los vectores) salen en el
  paso 1 de la presentación. `PlaySfx0` no pasa por `Sound_Play` y la presentación del nativo no lo trae.
- `chispas.py` → `<g>\chispas.txt`: cada grupo de chispas (`SparksCtl`) al final de cada paso, de la traza
  (`w_<g>\<g>.traza.txt`): `paso handle vida n | fx fy fz tx ty tz r0 g0 b0 r1 g1 b1 | …` y `paso handle borrado`. Lo
  lee `chispas_de_los_impactos`.
- `fundidos.py` → `<g>\fundidos.txt`: cada fundido de pantalla (`type` 50) al final de cada paso, de la traza: `paso
  handle dibuja r0` (si tiene `onDraw` y el rojo de su primitiva) y `paso handle borrado`. Lo lee
  `fundidos_de_pantalla`.
- `mutaciones.py` → `mut\`: las mutaciones del código del juego y las pruebas que las detectan.
  La segunda vuelta (n01 a n12) en `mut\`; los registros de la primera, en `mut_1\` y `mut\resumen_1.txt`.
- `*_antes.log`: las pruebas fallando antes de cada arreglo.
