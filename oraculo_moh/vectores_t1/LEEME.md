# vectores_t1

Vectores por función del nativo del decomp (`tools/nativo --vectores`, formato en `tools/nativo/FORMATO.md`,
«Vectores por función»). Rehechos en la segunda tanda de T1 con el nativo de después de N3 (`24c2dfc`), que ya trae
las matrices del GTE (`gte …`) y los bytes de los punteros sin tipo (`*arg[0..32]`). No están en el repo: llevan
datos del juego. Los de la primera tanda (sin GTE ni bytes) están en `oraculo_moh\t1\vectores_t1_antes`.

## Qué hay

| Carpeta | Corrida | Funciones |
|---|---|---|
| `1_1/` | `grabaciones/oraculo/nivel_1_1.opgrab`, 1 800 pasos | 112 |
| `2_1/` | `grabaciones/oraculo/nivel_2_1.opgrab`, 1 800 pasos | ver carpeta |
| `5_1/` | `grabaciones/oraculo/nivel_5_1.opgrab`, 1 800 pasos | 115 |
| `8_1/` | `nativo_level --mision 8 --nivel 1 --pasos 700`, sin mando | solo `inl_Rand` |

Un archivo `<función>.txt` por función de la lista de T1 (`oraculo_moh\t1\rehaz\lista.txt`: punto fijo, libgte,
inline de `inlines.h` y las de matrices), con hasta 20 llamadas distintas cada uno. Las de 1_1, 2_1 y 5_1 salen de
`oraculo_moh\t1\rehaz\v_1_1`, `v_2_1` y `v_5_1` (la corrida entera, con traza, registro y cobertura, está allí).

`8_1/inl_Rand.txt` son las 148 primeras llamadas, repetidas o no (`--vectores-repetidas --vectores-max 300`): con
llamadas distintas por argumentos solo quedaba la primera de `inl_RandSigned(2^17)` del paso 454, cuyo `rand()` era
3488 y no desborda. Con todas quedan dos (llamadas 49 y 50) en que `rand() · n` no cabe en 32 bits: el nativo
devuelve −43 480 y −25 128; con un producto de 64 bits saldría 218 664 y 237 016.

Hacerlas otra vez:

```powershell
oraculo nativo <disco.cue> grabaciones\oraculo\nivel_1_1.opgrab <carpeta> --vectores <lista>
```

```powershell
nativo_level --disco <disco.cue> --mision 8 --nivel 1 --pasos 700 --vectores <lista con inl_Rand> --vectores-dir <carpeta> --vectores-max 300 --vectores-repetidas
```

## Por qué no las de N2

En N2 cada copia de una `static inline` (una por unidad que la incluye) escribía en el mismo archivo con su propia
cuenta: los archivos de las inline salían con llamadas repetidas, números saltados y restos de otras copias. Desde
`53660e6` las copias comparten archivo, cuenta y vistas por nombre (`canon`, `tools/nativo/src/llamadas.rs`).

## Uso

Las pruebas V de las tandas los leen de `ORACULO_VECTORES` (`tools/oraculo/tests/t1_m13.rs`): con
`ORACULO_VECTORES=C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t1` cada prueba busca `<función>.txt` en
cada subcarpeta (directamente o en `vectores/`); sin la variable, o sin la función, se salta con un aviso.
`ObjDef_Find` necesita además `OPENPATTERSON_DISC` (carga el nivel de cada corrida).
