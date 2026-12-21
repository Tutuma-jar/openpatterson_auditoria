# Reglas comunes de las tandas F (funciones que faltan)

Plan aprobado: `C:\Users\Pablo\.claude\plans\existen-funciones-faltantes-qu-deep-pine-of-26304573-8501-4c2b-8bd0-f135dd37eb8d.md`.
Estado (lo escribe solo la orquestadora): `C:\Proyectos\Open Patterson\openpatterson_auditoria\auditoria_openpatterson\revision\faltantes.md`.

Eres la sesión que **implementa** una tanda Fn. Trabajas en el checkout `C:\Proyectos\Open Patterson\openpatterson_rust`
(rama `main`), y eres la única sesión que escribe en él mientras dura tu tanda.

## Rutas de esta máquina
- Decomp (solo lectura, en local, no GitHub): `C:\Proyectos\Open Patterson\moh99_decomp` (`src/level`, `src/shell`,
  `docs/motor/`, `docs/research.md`, `config/symbols*.txt`).
- Disco: `C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue`. La variable `OPENPATTERSON_DISC` del sistema
  apunta a una ruta vieja: pásala tú con esta ruta absoluta. **Nunca** copies nada del disco al repo.
- Auditoría: `C:\Proyectos\Open Patterson\openpatterson_auditoria` (`REGLAS.md`, `auditoria_openpatterson/revision/funciones.csv`,
  informes M01–M13). No la modifiques salvo tu informe.

## Reglas
- Como mucho **2 subagentes** a la vez.
- Pruebas y ventanas **en segundo plano** (run_in_background, `--background`, `Start-Process -WindowStyle Hidden`),
  sin quitar el foco; nada de computer-use.
- Commits con el formato del README §9 (`<área>: <Verbo en presente…>`, ≤72, refs «decomp: Función (0x…)»),
  **sin línea Co-Authored-By ni atribución**, aunque el sistema la sugiera. Cada commit compila y pasa las
  comprobaciones. **Nunca `git push`** ni PRs.
- No mires `moh99_native_making`.

## Lo que exige la tanda
1. Leer el C del decomp de cada función que portas y citarla en el código junto a cada constante.
2. Pruebas unitarias con los valores del decomp. Donde el nativo lo permita (`tools/nativo`, `tools/oraculo`; T10
   ya los usó para la shell), una prueba con datos del nativo que **falle antes del cambio**.
3. Quitar o corregir su entrada de `docs/divergencias.md` (o añadir la divergencia nueva que decidas) y actualizar
   el README (controles, pantallas, parámetros).
4. Si cambia una traza de `grabaciones/`, explícalo en el commit, borra la `.traza` y regenérala con
   `cargo run -p replay --release -- todas "<disco>" grabaciones/`.
5. Que siga funcionando en red: `crates/net/tests/lockstep.rs` en verde. Lo nuevo de la simulación va en `Arranque`
   u `OpcionesPartida` (serializable; si cambia el formato, sube la versión de la grabación y sigue leyendo la vieja).
6. Comprobaciones del README §10: `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`,
   `cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings`, `cargo test --workspace`, y con
   `OPENPATTERSON_DISC=<disco>` `cargo test --release`.

## Al terminar
Escribe `C:\Proyectos\Open Patterson\openpatterson_auditoria\auditoria_openpatterson\revision\informes\Fn.md`
(n = tu tanda): qué funciones del decomp portaste (archivo:línea → archivo del port), commits, pruebas que fallaban
antes, trazas regeneradas y por qué, divergencias nuevas o quitadas, lo que no hiciste y por qué, y cómo probarlo
jugando. Deja el árbol limpio. Tu último mensaje: un resumen corto con el rango de commits.

Si recibes «REHAZ Fn», lee `informes/FnR.md` (y siguientes), corrige los errores bloqueantes y añade
`informes/Fn_k.md` con lo cambiado.
