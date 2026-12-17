# Vectores T6 de carga (tanda T6, funciones de carga de M05)

Vectores del nativo (`tools/nativo`, `--vectores`) de las 17 funciones de `lista.txt`, con todas las líneas `mem`
de cada llamada (las reubicaciones tocan tablas enteras), para `tools/oraculo/tests/t6_carga.rs`.

Hechos el 2026-12-16 con `oraculo_moh\t6c\todas.sh` (desde el repo, con el `oraculo` de `target/release` y el
nativo de `oraculo_moh\target`):

```
OPENPATTERSON_DISC='...\Medal of Honor (USA).cue' ORACULO_TARGET='...\oraculo_moh\target'
./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/<g>.opgrab oraculo_moh\t6c\w_<g> \
    --vectores oraculo_moh\t6c\lista.txt --vectores-max 5000 --vectores-mem 100000
```

para las 28 grabaciones de `grabaciones/oraculo/*.opgrab` (con `xargs -P 3`), y después se copió cada
`w_<g>\vectores\*.txt` a `<g>\` quitando el `nivel_` delante (como `vectores_t6`). Ningún archivo lleva
`mem ... (N cambios más)`: no hay líneas cortadas.

Uso: `ORACULO_VECTORES=C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t6c` y `OPENPATTERSON_DISC` al
correr `cargo test --release -p oraculo --test t6_carga`.
