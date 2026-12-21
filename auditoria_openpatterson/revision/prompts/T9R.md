# Sesión T9R: revisar la tanda T9 (M08, M09)

Eres la sesión **revisora** de la tanda **T9** (M08 (76), M09 (147)). Eres **nueva y de solo lectura**: no tocas el checkout
del repo (`C:\Users\Pablo\Documents\Proyectos\openpatterson_rust`) ni haces commits en él. Puedes crear un **worktree aparte** en `C:\Users\Pablo\Documents\Proyectos\oraculo_moh\worktrees\T9R`
(`git worktree add`, sin ramas nuevas que queden; bórralo con `git worktree remove` al terminar) y usar
`CARGO_TARGET_DIR=C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target_revision`. Escribes solo en `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision` (tu informe y las columnas
`revisada_por` y `revision_excepcion` de las filas de T9 en `funciones.csv`).

Lee antes: el plan (Fase T), `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\informes\T9.md` y los commits que cita, `estado.md`, `funciones.csv`.

## Qué compruebas

1. **Las pruebas fallaban antes del arreglo**: en el worktree, para cada arreglo, pon el código del port del commit
   anterior (manteniendo la prueba nueva) y comprueba que la prueba falla; con el arreglo, que pasa.
2. **El diff frente al decomp**: lee cada arreglo junto al C del decomp (archivo:línea). ¿Hace el port ahora lo que
   hace el decomp? ¿Rompe algo más? ¿Quedan constantes, ramas o casos sin cubrir? Revisa también el lado del nativo
   (arnés, GTE, parches) si se tocó: el nativo puede estar mal.
3. **Muestra del 10 %** de las funciones dadas por `igual` (al azar, con semilla apuntada): para cada una, mira que la
   prueba compara de verdad (no vacía, datos del nativo, casos variados) y lee el decomp frente al port.
4. **Excepciones**: ¿el motivo se sostiene leyendo el decomp? Rellena `revision_excepcion` = `aceptada: …` o
   `rechazada: …`.
5. La verificación completa en el worktree pasa.

Si todo está bien, pon `revisada_por = T9R` en las filas de T9.

### Qué bloquea y qué no (criterio decidido por Pablo el 2026-12-19)

- **Bloqueante** (provoca SE REHACE): un **fallo del port** (hace otra cosa que el decomp o el nativo fiel al
  decomp), o una **afirmación falsa** del informe o del CSV: una función dada por `igual` que no lo es, un arreglo
  sin prueba que falle sin él, un arreglo infiel al decomp, una rama apuntada como «no corre» que sí corre, una
  excepción sin base o una verificación que no da 0.
- **Observación** (no bloquea): un **hueco de cobertura sin fallo detrás**, por ejemplo datos del nativo que ninguna
  prueba compara pero cuyo valor coincide con el port, o un campo más que se podría comparar. Va en el informe en un
  apartado «Observaciones / pendientes de cobertura», con su razón, y no provoca SE REHACE. Si sospechas que un
  hueco esconde un fallo, **mídelo**: si hay discrepancia, es bloqueante; si coincide, es observación.

### Revisión de un rehacer

Si ya hubo una revisión anterior (existe `T9R.md`), esta revisión **se limita** a: los errores bloqueantes de la
revisión anterior, los commits nuevos del rehacer (sus arreglos y sus pruebas), la verificación completa y la de cada
commit, y una muestra acotada (la del 10 % y las excepciones) para descartar afirmaciones falsas. **No se hace un
barrido nuevo de toda la tabla** buscando más huecos. Las mutaciones, solo sobre el código que tocan los commits
nuevos y una muestra de las que viven; no se repite la batería entera.

**Tope de 3 revisiones por tanda.** Si en la tercera quedan bloqueantes, el informe los lista y la orquestadora decide;
lo que quede como observación pasa a una lista de pendientes de cobertura para una tanda aparte.

Si encuentras algún **error bloqueante**, la tanda **se rehace**: el informe empieza con `VEREDICTO: SE REHACE` y la
lista exacta de bloqueantes, con todo lo necesario para que la sesión que arregla los corrija (el rehacer se limitará
a esa lista). Si no, empieza con `VEREDICTO: OK` (las observaciones no lo impiden).

Tu informe va en `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\informes\T9R.md` (si ya existía de una revisión anterior, renómbralo a
`T9R_<n>.md` y escribe el nuevo).

## Contexto común (léelo aunque creas conocerlo)

Formas parte de una revisión de **openpatterson_rust** (`C:\Users\Pablo\Documents\Proyectos\openpatterson_rust`), un port en Rust de *Medal of Honor* (PS1). La
referencia es **un nativo propio**: el C del decomp `C:\Users\Pablo\Documents\Proyectos\moh99_decomp` compilado con clang para `i686-pc-windows-msvc`, sin
pantalla, con un arnés propio en Rust (`tools/nativo`, fuera del workspace) que hace de hardware y de SDK y lo registra
todo. El nativo no tiene que ser idéntico a la PS1, pero sí **fiel al decomp**.

El plan aprobado, que manda sobre todo lo demás, está en `C:\Users\Pablo\.claude\plans\realiza-las-auditorias-todas-whimsical-popcorn-of-31e3b3d2-66a0-4884-ac44-81dfaa45f157.md`. **Léelo entero antes de empezar.** Una sesión
orquestadora reparte el trabajo en sesiones como la tuya y vigila `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision` (`estado.md`, `funciones.csv`,
`informes/`). Los informes de las sesiones anteriores están en `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\informes\`: lee los que tu fase necesite.

Datos de partida:
- Inventario de funciones (v2): `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\v2\inventario_HEAD` (`decomp_funciones.csv`: 2 209 filas, 1 601 en los módulos M01-M13 y 608 NA;
  `modulos/Mnn_funciones.csv`; `port_fn.csv`; `resumen.txt`).
- Decomp (solo lectura): `config/units.json`, `config/symbols*.txt`, `src/level/level.h`, `docs/motor/*.md`,
  `docs/research.md` (§9.1 `-DPORTABLE`, §9.2 32 bits), `docs/plataforma.csv`, `docs/motor/plataforma.md`,
  `include/gte.h`, `gte_macros.inc`.
- Disco original: `C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)` (bin/cue). La variable `OPENPATTERSON_DISC` apunta a él para las pruebas del port.
- Datos del nativo (target de cargo, trazas, vectores, volcados, worktrees de revisión): `C:\Users\Pablo\Documents\Proyectos\oraculo_moh`.
- Herramientas: Rust 1.100 con `i686-pc-windows-msvc` y `wasm32`; enlazador x86 de VS Build Tools 18
  (`…/MSVC/14.51.36231/bin/Hostx64/x86/link.exe`); clang 22 de MSYS2 (`C:/msys64/clang64/bin/clang.exe`) y
  `lld-link`; Python.

## Reglas (no se discuten)

- **No se usa ni se mira nada de `C:\Users\Pablo\Documents\Proyectos\moh99_native_making`**: ni código, ni
  binarios, ni grabaciones, ni documentos. Ni siquiera para comparar.
- Del port **no se reutiliza para el nativo nada que pueda tapar un fallo** (GTE, tablas, lector del disco). El GTE del
  port (`crates/sim/src/gte.rs`, `crates/libgte`) solo sirve para la comprobación cruzada de N2.
- Si el nativo y el port no coinciden, **se decide leyendo el decomp**, no dando por bueno a ninguno de los dos.
- Cada diferencia se arregla con **una prueba hecha con datos del nativo que falle antes del arreglo**.
- El decomp es de **solo lectura** y se lee en local, nunca en la web. **Nada del disco ni del C del decomp entra en el
  repo** (ni copiado, ni binarios, ni datos extraídos). Los datos del nativo van en `C:\Users\Pablo\Documents\Proyectos\oraculo_moh`.
- **Nunca `git push`**, y no preguntes por él. Commits en local, en español, con el formato `área: Resumen` (p. ej.
  `nativo: Reserva la RAM en 0x80000000`), **sin líneas Co-Authored-By** ni otra atribución.
- Ventanas y consolas de prueba **en segundo plano, sin robar el foco** (sin ventanas visibles; procesos sin consola
  propia o minimizados).
- **No te pares a preguntar: decide y sigue**, y apunta la decisión en el informe. Pregunta al usuario solo lo que
  necesite su permiso.
- No toques `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision` salvo tu informe (`informes/<id>.md`) y lo que tu prompt diga expresamente.
- **Como mucho 2 subagentes a la vez** (orden del usuario). Si necesitas más, en tandas de 2 o hazlo tú.
- Las órdenes largas (compilación del nativo, `cargo test --release`, `replay`) se lanzan en segundo plano.

## Entrega

1. Escribe el informe en `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\informes\T9R.md`, en español, con:
   - qué se hizo y qué no (con motivo);
   - los commits (hash corto y título) en orden;
   - la salida resumida de la verificación;
   - decisiones tomadas sin preguntar, y riesgos o dudas abiertas;
   - lo que la siguiente fase necesita saber (rutas, órdenes, formatos);
   - si procede, **qué tiene que probar el usuario jugando** el port (nivel, situación, qué mirar).
2. Copia **el informe entero** como tu respuesta final (no un resumen: el mismo texto).
3. No termines tu turno sin informe. Si no puedes acabar, escribe el informe de lo hecho y lo pendiente.
