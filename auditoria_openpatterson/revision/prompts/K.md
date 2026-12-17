# Sesión K: clasificar las 1 601 funciones

Eres la sesión **K**, de **solo lectura sobre el repo y el decomp**. A la vez N1 escribe el nativo en el repo: no
toques el repo ni compiles en él (lee con `git show HEAD:<ruta>` o los archivos tal cual). Solo escribes en
`C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision`.

## Objetivo

Producir `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\funciones.csv` (UTF-8, coma, con cabecera), **una fila por cada una de las 2 209 funciones** de
`C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\v2\inventario_HEAD\decomp_funciones.csv`, mismo `id` y mismo orden. Columnas exactas:

`id,funcion,modulo,tanda,config,tipo,archivo_decomp,equivalente_port,metodo,programa,motivo_metodo,ejecucion,resultado,prueba,commit,excepcion,revision_excepcion,revisada_por,na_confirmada,notas`

Rellenas tú: `id`, `funcion`, `modulo`, `tanda`, `config`, `tipo`, `archivo_decomp`, `equivalente_port`, `metodo`,
`programa`, `motivo_metodo`, `na_confirmada` (y `notas` si hace falta). El resto queda vacío (lo llenan las tandas).

- **tanda**: M13→T1, M02→T2, M01→T3, M04→T4, M03→T5, M05→T6, M06→T7, M07→T8, M08 y M09→T9, M10-M12→T10, NA→vacío.
- **equivalente_port**: la fn del port y `archivo:línea` (o varias separadas por `; `), comprobadas leyendo el código
  de HEAD, no copiadas del inventario sin mirar (las columnas `equivalente_port`/`candidatos_port` del inventario
  y `port_fn.csv` son pistas). Si no hay, `ninguno` y por qué en `notas`.
- **metodo**:
  - **V (vector)**: la fn del port se puede llamar con el mismo estado que el nativo (entrada y salida comparables);
  - **T (traza)**: lógica con estado y reparto distinto en el port; se compara paso a paso con el volcado;
  - **P (primitivas y sonido)**: lo que hace se ve en las primitivas de la GPU o en las órdenes de la SPU.
  `motivo_metodo`: una frase.
- **programa**: `nativo_level`, `nativo_level2p` o `nativo_shell` (según `config` y carpeta; `L+2P` → `nativo_level`
  salvo que solo corra en 2P).
- **NA (608)**: confirma cada una leyendo el decomp: que de verdad no aplica al port (SDK en asm, libc, código muerto…).
  `na_confirmada` = `sí: <motivo>` o `no: <por qué y qué método le toca>`; si es «no», rellena también método y
  programa y la tanda de su módulo más cercano.

Comprueba las 1 601 filas una por una (por módulo), no por patrón. Puedes usar subagentes para repartir módulos, pero
revisa tú una muestra de lo que te devuelvan.

Escribe también `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\herramientas\comprobar_funciones.py` que valide el CSV (2 209 filas, ids iguales al
inventario, columnas, métodos válidos, NA todas con `na_confirmada`) y córrelo.

## Fuera de alcance

Comparar comportamiento o decidir si el port está bien: eso lo hacen las tandas.

## Informe

Además de lo común: recuento por módulo y método, las NA que no se confirman, funciones sin equivalente, y dudas.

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

1. Escribe el informe en `C:\Users\Pablo\Documents\Proyectos\auditoria_openpatterson\revision\informes\K.md`, en español, con:
   - qué se hizo y qué no (con motivo);
   - los commits (hash corto y título) en orden;
   - la salida resumida de la verificación;
   - decisiones tomadas sin preguntar, y riesgos o dudas abiertas;
   - lo que la siguiente fase necesita saber (rutas, órdenes, formatos);
   - si procede, **qué tiene que probar el usuario jugando** el port (nivel, situación, qué mirar).
2. Copia **el informe entero** como tu respuesta final (no un resumen: el mismo texto).
3. No termines tu turno sin informe. Si no puedes acabar, escribe el informe de lo hecho y lo pendiente.
