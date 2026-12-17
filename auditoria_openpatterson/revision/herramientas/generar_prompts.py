# Genera revision/prompts/*.md a partir del plan aprobado.
# Uso: python generar_prompts.py
import csv
import pathlib
import collections

REV = pathlib.Path(__file__).resolve().parent.parent
AUD = REV.parent
INV = AUD / "v2" / "inventario_HEAD"
PLAN = r"C:\Users\Pablo\.claude\plans\realiza-las-auditorias-todas-whimsical-popcorn-of-31e3b3d2-66a0-4884-ac44-81dfaa45f157.md"
REPO = r"C:\Users\Pablo\Documents\Proyectos\openpatterson_rust"
DECOMP = r"C:\Users\Pablo\Documents\Proyectos\moh99_decomp"
DISC = r"C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)"
ORACULO = r"C:\Users\Pablo\Documents\Proyectos\oraculo_moh"
REVW = str(REV)

COMUN = f"""
## Contexto común (léelo aunque creas conocerlo)

Formas parte de una revisión de **openpatterson_rust** (`{REPO}`), un port en Rust de *Medal of Honor* (PS1). La
referencia es **un nativo propio**: el C del decomp `{DECOMP}` compilado con clang para `i686-pc-windows-msvc`, sin
pantalla, con un arnés propio en Rust (`tools/nativo`, fuera del workspace) que hace de hardware y de SDK y lo registra
todo. El nativo no tiene que ser idéntico a la PS1, pero sí **fiel al decomp**.

El plan aprobado, que manda sobre todo lo demás, está en `{PLAN}`. **Léelo entero antes de empezar.** Una sesión
orquestadora reparte el trabajo en sesiones como la tuya y vigila `{REVW}` (`estado.md`, `funciones.csv`,
`informes/`). Los informes de las sesiones anteriores están en `{REVW}\\informes\\`: lee los que tu fase necesite.

Datos de partida:
- Inventario de funciones (v2): `{INV}` (`decomp_funciones.csv`: 2 209 filas, 1 601 en los módulos M01-M13 y 608 NA;
  `modulos/Mnn_funciones.csv`; `port_fn.csv`; `resumen.txt`).
- Decomp (solo lectura): `config/units.json`, `config/symbols*.txt`, `src/level/level.h`, `docs/motor/*.md`,
  `docs/research.md` (§9.1 `-DPORTABLE`, §9.2 32 bits), `docs/plataforma.csv`, `docs/motor/plataforma.md`,
  `include/gte.h`, `gte_macros.inc`.
- Disco original: `{DISC}` (bin/cue). La variable `OPENPATTERSON_DISC` apunta a él para las pruebas del port.
- Datos del nativo (target de cargo, trazas, vectores, volcados, worktrees de revisión): `{ORACULO}`.
- Herramientas: Rust 1.100 con `i686-pc-windows-msvc` y `wasm32`; enlazador x86 de VS Build Tools 18
  (`…/MSVC/14.51.36231/bin/Hostx64/x86/link.exe`); clang 22 de MSYS2 (`C:/msys64/clang64/bin/clang.exe`) y
  `lld-link`; Python.

## Reglas (no se discuten)

- **No se usa ni se mira nada de `C:\\Users\\Pablo\\Documents\\Proyectos\\moh99_native_making`**: ni código, ni
  binarios, ni grabaciones, ni documentos. Ni siquiera para comparar.
- Del port **no se reutiliza para el nativo nada que pueda tapar un fallo** (GTE, tablas, lector del disco). El GTE del
  port (`crates/sim/src/gte.rs`, `crates/libgte`) solo sirve para la comprobación cruzada de N2.
- Si el nativo y el port no coinciden, **se decide leyendo el decomp**, no dando por bueno a ninguno de los dos.
- Cada diferencia se arregla con **una prueba hecha con datos del nativo que falle antes del arreglo**.
- El decomp es de **solo lectura** y se lee en local, nunca en la web. **Nada del disco ni del C del decomp entra en el
  repo** (ni copiado, ni binarios, ni datos extraídos). Los datos del nativo van en `{ORACULO}`.
- **Nunca `git push`**, y no preguntes por él. Commits en local, en español, con el formato `área: Resumen` (p. ej.
  `nativo: Reserva la RAM en 0x80000000`), **sin líneas Co-Authored-By** ni otra atribución.
- Ventanas y consolas de prueba **en segundo plano, sin robar el foco** (sin ventanas visibles; procesos sin consola
  propia o minimizados).
- **No te pares a preguntar: decide y sigue**, y apunta la decisión en el informe. Pregunta al usuario solo lo que
  necesite su permiso.
- No toques `{REVW}` salvo tu informe (`informes/<id>.md`) y lo que tu prompt diga expresamente.
- **Como mucho 2 subagentes a la vez** (orden del usuario). Si necesitas más, en tandas de 2 o hazlo tú.
- Las órdenes largas (compilación del nativo, `cargo test --release`, `replay`) se lanzan en segundo plano.
"""

VERIF_REPO = f"""
## Verificación (si has tocado el repo)

Todo en verde antes de cada commit que cierre un bloque, y entero al final:
- `cargo fmt --all -- --check`
- `cargo clippy --workspace --all-targets -- -D warnings` y `cargo clippy --workspace --target wasm32-unknown-unknown
  -- -D warnings` (lo que ya compile para wasm32; no empeores nada)
- `cargo test --release --workspace` con `OPENPATTERSON_DISC` apuntando al disco (`{DISC}`, el `.cue`/`.bin`)
- `cargo run --release -p replay -- todas`
- en `tools/nativo` (fuera del workspace): `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test --release`
  con `OPENPATTERSON_DECOMP={DECOMP}`, `OPENPATTERSON_DISC` y `CARGO_TARGET_DIR={ORACULO}\\target`
- cuando exista: `cargo run --release -p replay -- oraculo` y las pruebas de `tools/oraculo`

Copia en el informe la salida resumida (número de pruebas, fallos = 0) de cada orden. Si algo ya fallaba antes de ti,
demuéstralo (commit base) y dilo; no lo tapes.
"""


def entrega(id_):
    return f"""
## Entrega

1. Escribe el informe en `{REVW}\\informes\\{id_}.md`, en español, con:
   - qué se hizo y qué no (con motivo);
   - los commits (hash corto y título) en orden;
   - la salida resumida de la verificación;
   - decisiones tomadas sin preguntar, y riesgos o dudas abiertas;
   - lo que la siguiente fase necesita saber (rutas, órdenes, formatos);
   - si procede, **qué tiene que probar el usuario jugando** el port (nivel, situación, qué mirar).
2. Copia **el informe entero** como tu respuesta final (no un resumen: el mismo texto).
3. No termines tu turno sin informe. Si no puedes acabar, escribe el informe de lo hecho y lo pendiente.
"""


def escribir(id_, titulo, cuerpo, repo=True):
    txt = f"# Sesión {id_}: {titulo}\n" + cuerpo + COMUN + (VERIF_REPO if repo else "") + entrega(id_)
    (REV / "prompts" / f"{id_}.md").write_text(txt, encoding="utf-8")


# ---------------------------------------------------------------- N1
escribir("N1", "el nativo (nativo_level)", f"""
Eres la sesión **N1**. Escribes en el repo (`tools/nativo/`). A la vez corre K, de solo lectura; nadie más escribe.

## Objetivo

Construir el programa `nativo_level`: el C del SLUS y de LEVEL del decomp compilado con clang para
`i686-pc-windows-msvc`, con un arnés en Rust, que arranca directamente un nivel y corre pasos lógicos sin pantalla.
Sigue la **Fase N1** del plan punto por punto. Resumen:

1. **`tools/nativo/` fuera del workspace**: `exclude = ["tools/nativo"]` en el `Cargo.toml` raíz (y que
   `members = ["crates/*", "tools/*"]` no lo recoja), `Cargo.lock` propio, `.cargo/config.toml` con
   `target = "i686-pc-windows-msvc"`. `cargo test`, clippy y wasm32 del resto no deben cambiar.
2. **`build.rs`**: lee `OPENPATTERSON_DECOMP` (sin él, no compila el C y las pruebas se saltan con un aviso). clang
   compila las unidades del SLUS y de LEVEL según `config/units.json` con
   `--target=i686-pc-windows-msvc -DPORTABLE -std=gnu89 -ffreestanding -nostdinc -O1 -fwrapv -fno-strict-aliasing
   -fno-omit-frame-pointer -fno-delete-null-pointer-checks`, **sin tocar el decomp**: cabeceras propias delante en la
   ruta (`gte.h` con cada macro como llamada al GTE en software, `include_asm.h`, `pad.h`, `gpu.h`…) y
   `-include nativo.h`. Las sentencias `__asm__` sueltas (`objects.c`, `projectile.c`, `prop.c`, `sky.c`,
   `hit_indicator.c`, `common.h`) y las 31 funciones de clase `asm` (`game_80010000.c`, `game_800169FC.c`,
   `comp_draw.h`, `skin_asm.h`) se pasan a C con **parches en `tools/nativo/parches/`** aplicados a copias en
   `OUT_DIR` (el C copiado vive solo en `OUT_DIR`, fuera del repo). Cada parche dice qué instrucciones traduce; las
   del GTE se prueban contra el GTE en software. Las llamadas al SDK salen de `docs/plataforma.csv`: el arnés
   implementa las 215 o las deja en un stub **declarado** (lista en el informe, con qué devuelve).
3. **Memoria**: punteros de 32 bits; `/LARGEADDRESSAWARE`; con `VirtualAlloc` la RAM de la PS1 en **0x80000000**
   (2 MB o lo que pida el montón) y el scratchpad en **0x1F800000**; el montón del juego en esa RAM; `SetSp` no mueve
   la pila; lecturas por debajo de 0x10000 (p. ej. `Obj_Create` con `def` nulo) atendidas por un manejador de
   excepciones que devuelve ceros y las apunta en el registro.
4. **El arnés en Rust** (`extern "C"`): GTE propio **escrito desde la especificación** (psx-spx, `docs/motor`), sin
   mirar `crates/sim/src/gte.rs` ni `crates/libgte`; `rsin`/`rcos`/`ratan2`/`SquareRoot0/12` con las tablas leídas del
   SLUS **del disco**; `rand` LCG de PSY-Q y libc como en la consola; GPU que no dibuja pero guarda las primitivas de
   cada `DrawOTag` recorriendo la OT, con VRAM 1024×512 para `LoadImage`/`MoveImage`/`StoreImage`; SPU y libsnd que
   guardan cada orden y llevan el estado de voces que el juego consulta con un modelo de duración declarado; CD y
   libds con **lector ISO9660/MODE2 propio** sobre el `.bin`; streaming y MDEC dan «terminado»; tarjeta de memoria
   vacía o en memoria; mando con botones y ejes por VSync leídos de un archivo de entrada; VSync determinista, 2 por
   paso lógico como en LEVEL, sin pasos atrasados.
5. **Arranque directo de un nivel**: misión, nivel, dificultad, opciones y semilla de `rand` por línea de órdenes,
   poniendo las globales que pondría la shell y entrando en LEVEL.
6. **Comprobación** (pruebas en `tools/nativo/tests`): 1_1 corre 10 000 pasos sin entrada sin romperse; dos ejecuciones
   dan el mismo volcado (un volcado mínimo: `g_TickCount`, semilla, posición y salud del jugador; el volcado completo es
   de N2); salud y posición inicial del jugador cuadran con `docs/motor`.

## Fuera de alcance

`nativo_level2p` y `nativo_shell` (N3), generadores clang, volcado completo, vectores, UBSan y visor (N2), lado del port
(O2). No toques `crates/`.

## Consejos

- Trabaja en commits pequeños: esqueleto y exclusión del workspace; build.rs; memoria; GTE; SDK por grupos; parches de
  asm; arranque; pruebas.
- Documenta en `tools/nativo/README.md` cómo se compila y se ejecuta, las variables de entorno y los stubs.
""")

# ---------------------------------------------------------------- K
escribir("K", "clasificar las 1 601 funciones", f"""
Eres la sesión **K**, de **solo lectura sobre el repo y el decomp**. A la vez N1 escribe el nativo en el repo: no
toques el repo ni compiles en él (lee con `git show HEAD:<ruta>` o los archivos tal cual). Solo escribes en
`{REVW}`.

## Objetivo

Producir `{REVW}\\funciones.csv` (UTF-8, coma, con cabecera), **una fila por cada una de las 2 209 funciones** de
`{INV}\\decomp_funciones.csv`, mismo `id` y mismo orden. Columnas exactas:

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

Escribe también `{REVW}\\herramientas\\comprobar_funciones.py` que valide el CSV (2 209 filas, ids iguales al
inventario, columnas, métodos válidos, NA todas con `na_confirmada`) y córrelo.

## Fuera de alcance

Comparar comportamiento o decidir si el port está bien: eso lo hacen las tandas.

## Informe

Además de lo común: recuento por módulo y método, las NA que no se confirman, funciones sin equivalente, y dudas.
""", repo=False)

# ---------------------------------------------------------------- N2
escribir("N2", "las herramientas del nativo", f"""
Eres la sesión **N2**. Escribes en el repo (`tools/nativo/`) y nadie más lo hace mientras tanto. N1 ya construyó
`nativo_level`: lee `{REVW}\\informes\\N1.md` y `tools/nativo/README.md` primero.

## Objetivo

Sigue la **Fase N2** del plan:
1. **Generadores desde clang**: `-Xclang -ast-dump=json` y `-fdump-record-layouts` sobre el decomp en i686 → firma de
   cada función y disposición de cada estructura (campo, desplazamiento, tipo). De ahí, en `build.rs`/`OUT_DIR`, los
   serializadores por nombre de campo y la tabla nombre ↔ puntero de cada función y global, en C, compilados en el
   mismo programa. Nada de desplazamientos escritos a mano.
2. **Volcado por paso lógico** (texto o JSON con nombres de campo) en `{ORACULO}\\trazas\\`: `g_TickCount`, semilla de
   `rand`, el jugador (`Obj` y `PlayerCtl` enteros, por campo), la lista de objetos, los guiones, los objetivos y el
   estado del nivel. **Define y documenta el formato** (`tools/nativo/FORMATO.md`): O2 lo reproducirá en el port.
3. **Registro de llamadas** con `-finstrument-functions` (`__cyg_profile_func_enter/exit`): qué funciones corren en cada
   paso y cuántas veces. Debe poder apagarse y **no cambiar el volcado**.
4. **Vectores por función**: para una lista de funciones dada, hasta N llamadas variadas; de cada una, argumentos
   (del marco de pila con la firma generada), estructuras apuntadas, memoria antes/después (globales, montón y
   scratchpad, como diferencia, traducida a «objeto/campo») y el valor devuelto. En `{ORACULO}\\vectores\\`.
   Deja hechos los vectores de **todas las funciones de M13** (T1) que corran en 1_1 y en las grabaciones disponibles.
5. **Versión con UBSan** (`-fsanitize=undefined`): lista de comportamientos indefinidos del decomp con, para cada uno,
   la decisión (qué valor se da por bueno), en `tools/nativo/UBSAN.md`.
6. **Validar el GTE propio** contra `crates/sim/src/gte.rs` del port con entradas al azar (millones, cada orden y
   flags). Si no coinciden, decide con la especificación cuál está mal; si es el del nativo, arréglalo; si es el del
   port, **no lo arregles**: apúntalo como hallazgo para T1 (M13) en el informe. Este es el único uso permitido del GTE
   del port.
7. **Visor mínimo**: dibuja a PNG las primitivas de un paso (planas y con textura, sin efectos), en `{ORACULO}\\png\\`.
   Mira el PNG de 1_1 y di si se reconoce la escena.

Comprobaciones: dos ejecuciones dan el mismo volcado; con el registro de llamadas también.

## Pendiente de N1 (lee `informes/N1.md`, apartados «Decisiones» y «Riesgos»)

1. **Primero, en commits propios**: `cargo fmt --all -- --check` y `cargo clippy` (escritorio y wasm32) del workspace
   ya fallaban en la base `db5403e` (15 diferencias de formato por el rustfmt nuevo, y `clippy::type_complexity` en
   `crates/app/src/lib.rs:79`). Déjalos en verde sin cambiar comportamiento (formato y un alias de tipo), con
   `cargo test --release` y `replay todas` iguales. Así todas las sesiones siguientes verifican con todo en verde.
2. **El salto del paso 1 al 3** tras la carga: confirma leyendo `Frame_Sync` en el decomp si es del juego o del arnés,
   y arréglalo si es del arnés.
3. **Campos de bits**: con la disposición de clang (punto 1 de arriba), comprueba que cada estructura de `level.h`
   cae en los desplazamientos comentados (o los de la PS1, gcc `-m32`); cualquier campo de bits que se mueva es un
   fallo del nativo.
4. **Lecturas por debajo de 0x10000** (220 041 en 10 000 pasos): clasifícalas por función (EIP → símbolo) y confirma
   que todas son las que el decomp hace con punteros nulos (`Obj_Create` y la cámara), no un fallo del arnés.
5. **Retardo de carga del R3000** en el intérprete del SDK: demuestra con el código de las funciones interpretadas que
   no depende de él, o modélalo.
6. Que el nativo corra al menos 2 000 pasos sin entrada en **todos los niveles de la campaña**, y apunta lo que falle.
""")

# ---------------------------------------------------------------- O2
escribir("O2", "el lado del port (oráculo)", f"""
Eres la sesión **O2**. Escribes en el repo (`crates/`, `tools/oraculo/`, `tools/replay/`, `tools/nativo/` si hace
falta) y nadie más lo hace mientras tanto. Lee antes `{REVW}\\informes\\N1.md`, `N2.md`, `K.md`,
`tools/nativo/README.md` y `tools/nativo/FORMATO.md`.

## Objetivo

Sigue la **Fase O2** del plan:
1. **Mando**: `con_mando` (`crates/app/src/lib.rs`, hoy privado) pasa a ser una función pura
   `fn(botones, ejes) -> Comando`, y su **inversa completa** (botones, cruceta y ejes analógicos; hoy
   `Comando::botones` en `crates/sim/src/comando.rs` da solo los botones del esquema 1). Con ella, una herramienta que
   convierta cada `.opgrab` (`crates/sim/src/grabacion.rs`) en el archivo de entrada del nativo. Prueba: ida y vuelta
   exactas sobre las 20 grabaciones de `grabaciones/`.
2. **Volcado del port** por paso con los mismos campos y nombres que el del nativo.
3. **`tools/oraculo`** (dentro del workspace) compara: primer paso y primer campo distintos; qué funciones corrieron en
   ese paso según el nativo; objetos emparejados por clase y orden de alta, y si no, por posición; lo no emparejable
   aparte. Debe poder cargar **vectores** del nativo y montar estado del port para pruebas V (deja la infraestructura
   de adaptadores: `Obj` ↔ entidad, `PlayerCtl` ↔ jugador; los adaptadores concretos los harán las tandas).
4. **`replay oraculo`**: las trazas del nativo (solo números, sin datos del juego) se guardan en
   `grabaciones/oraculo/`, y `replay oraculo` compara el port con ellas.
5. **Escenarios**: una grabación por nivel de la campaña, de LEVEL2P y de la shell (las de LEVEL2P y shell pueden
   quedar preparadas para N3), más las necesarias para la cobertura de M13 (T1). Apunta en el informe qué funciones
   no corren nunca y por qué (candidatas a inalcanzables).

Deja escrito en el informe el **estado de partida de T1**: qué diferencias da ya `replay oraculo` en cada escenario
(sin arreglarlas: eso es de las tandas) y qué vectores de M13 hay.
""")

# ---------------------------------------------------------------- N3
escribir("N3", "nativo_level2p y nativo_shell", f"""
Eres la sesión **N3**. Escribes en el repo (`tools/nativo/` y, si hace falta, `tools/oraculo/`); la orquestadora
garantiza que mientras tanto solo corre a la vez una sesión **revisora de solo lectura**. Lee antes
`{REVW}\\informes\\N1.md`, `N2.md`, `O2.md` y la documentación de `tools/nativo/`.

## Objetivo

0. **Primero: la caída del nativo en 5_2 (paso ~818) y 8_1 (paso ~930)** en los modos normal y limpio, pero no en UBSan
   (ver «Riesgos» de `informes/N2.md`: `esi` a 0 en `Enemy_UpdateAttachments` al volver de `Sound_Play`). Encuentra la
   causa en el arnés o en el código generado, arréglala con una prueba que falle antes y deja los 21 niveles que
   existen corriendo 2 000 pasos en el modo normal. Con entrada caen además 4_1, 4_2, 4_3, 5_3 y 9_2
   (`Enemy_UpdateAttachments+0x1c7`, `informes/O2.md`): regenera esos escenarios de `grabaciones/oraculo/` y
   `replay oraculo --actualizar 1`, sin tocar el port. Coordínate con T1 por los `.estado`: si T1 ya los cambió,
   regenera sobre su último commit.
0b. **Entrada por fotogramas** en `tools/nativo` (indexada por VSync/2, no por `g_TickCount`), para poder manejar la
   pausa y la shell (`informes/O2.md`, «Cobertura de M13»), y una entrada que cubra las 12 funciones de pausa y fin de
   nivel de M13.
0c. **Herramientas que faltan para las tandas** (`informes/T1.md`, «Lo que necesita la fase siguiente»):
   - `--vectores` con contenido: la matriz del GTE (rotación y traslación) y lo apuntado por los punteros sin tipo;
   - **comparador P**: el nativo vuelca la OT de cada fotograma (tipo, posición en pantalla, UV, color,
     semitransparencia, orden) y las órdenes de la SPU en un formato documentado, y `tools/oraculo` saca lo mismo del
     port (sus listas de dibujo y sus órdenes de sonido) y los compara;
   - la traza del nativo después de `MsgSys_ProcessPendingMessages` (o la del port antes de `paso_guiones`), para que
     la aparición de objetos no difiera un paso;
   - los vectores de las `static inline` de N2 están corruptos: usa y documenta `oraculo_mohectores_t1`.
   Mientras trabajas corre a la vez T1R, que solo lee; tú eres la única que escribe en el repo.
1. **`nativo_level2p`** y **`nativo_shell`** como programas separados, cada uno con el C del SLUS y su overlay, igual
   que N1 hizo `nativo_level` (mismas reglas de compilación, parches, memoria y arnés; amplía el arnés con lo que pidan,
   p. ej. tarjeta de memoria, vídeo, segundo mando).
2. Generadores, volcado, registro de llamadas, vectores y UBSan de N2 también para los dos.
3. Arranque directo: LEVEL2P con dos mandos y opciones de partida; la shell desde el arranque con entrada de mando.
4. **La shell se compara por estado de menús**: define el volcado de la shell (pantalla activa, cursor, opciones,
   progreso guardado) y su par en el port con `tools/oraculo`; `replay oraculo` lo incluye.
5. Escenarios de LEVEL2P y de la shell (con O2 ya preparados o nuevos) y su cobertura.
6. Comprobación: cada programa corre 10 000 pasos sin entrada; dos ejecuciones dan el mismo volcado.

No arregles el port: las diferencias que veas, al informe, para T9 y T10.
""")

# ---------------------------------------------------------------- tandas
TANDAS = [
    ("T1", ["M13"], "punto fijo, `inlines.h`, objetos y bucle (incluye el arranque y los transversales)"),
    ("T2", ["M02"], "proyectiles y colisión"),
    ("T3", ["M01"], "jugador, armas y mando"),
    ("T4", ["M04"], "animación y poses"),
    ("T5", ["M03"], "enemigos, IA y recogibles"),
    ("T6", ["M05"], "guiones, escena y objetos del escenario"),
    ("T7", ["M06"], "efectos, sonido y HUD"),
    ("T8", ["M07"], "cámara, dibujo y arma en primera persona"),
    ("T9", ["M08", "M09"], "LEVEL2P: jugador, partida, potenciadores y radar"),
    ("T10", ["M10", "M11", "M12"], "shell: base, recursos, progreso, vídeo, menús y pantallas"),
]

filas = list(csv.DictReader(open(INV / "decomp_funciones.csv", encoding="utf-8")))
por_mod = collections.Counter(f["modulo"] for f in filas)

EXTRA = {
    "T1": """**Hallazgos de N2 que te tocan** (`informes/N2.md`, «GTE cruzado»): el libgte del port difiere del SLUS del disco
en `ratan2` (±1), `SquareRoot12` (raíz exacta frente a la de la tabla), `SquareRoot0` con negativos (el port da 0;
`Stars_Init` lo usa en 1_1), `RotMatrix` y `RotMatrixYXZ` (±1 a ±3). La prueba `gte_cruzado` de `tools/nativo` fija
esos números: al arreglar el port, actualízala para que dé 0. También: las lecturas de `ents` con `cell == 0xFFFF`, y
los disparadores cilíndricos (`Trigger_InCylinder`), que el nativo de N1 no disparaba.

**Estado de partida** (`informes/O2.md`): los 22 escenarios de `replay oraculo` difieren desde el paso 1. Empieza por
la firma A (`pos.y` 2,0 más alta en el nativo: ¿gravedad o los dos tics del primer fotograma?), la firma B (`vel.z`:
`optionsWait` de `PlayerApplyOptions`), la semilla de rand consumida en la carga, el signo de `rot.y` del soldado y
los soldados creados un paso antes. Los escenarios 4_1, 4_2, 4_3, 5_3 y 9_2 solo comparan hasta que cae el nativo
(lo arregla N3, que trabajará a la vez que tu revisora; no toques `tools/nativo` para eso). Mapea los nombres de M13
que el nativo no tiene (`rand` → `psx_rand`, `sin_1`, `SetRotMatrix`…).

""",
}

for tid, mods, nombre in TANDAS:
    extra = EXTRA.get(tid, "")
    n = sum(por_mod[m] for m in mods)
    lista = ", ".join(f"{m} ({por_mod[m]})" for m in mods)
    escribir(tid, f"comparar y arreglar {', '.join(mods)} ({nombre})", f"""
Eres la sesión que **compara y arregla** la tanda **{tid}**: módulos {lista}, {n} funciones en total. Escribes en el
repo y, mientras tanto, solo puede correr a la vez una sesión **de solo lectura**. Si `{REVW}\\informes\\{tid}R.md`
existe y dice que la tanda se rehace, **empieza por ahí**: corrige lo que señala.

Lee antes: el plan (Fase T), `{REVW}\\estado.md`, los informes `N1.md`, `N2.md`, `O2.md`, `N3.md` (si existe), `K.md`
y los de las tandas anteriores; `tools/nativo/README.md`, `FORMATO.md`, `UBSAN.md`.

## Alcance

Las filas de `{REVW}\\funciones.csv` con `tanda = {tid}` (más las NA reasignadas a {tid}). Para cada una, su
`metodo`:
- **V**: adaptador en `tools/oraculo` que monta el estado del port con el vector del nativo, llama a la fn del port y
  compara. **Una prueba por función**, con datos del nativo (vectores en `{ORACULO}\\vectores\\`; si falta, genéralo).
  Las pruebas que necesiten datos del nativo o del disco se saltan sin ellos, como las de `crates/*/tests/disco.rs`;
  en el repo solo entran números derivados (p. ej. trazas en `grabaciones/oraculo/`), nunca C ni datos del juego.
- **T**: `replay oraculo` con los escenarios que la ejecuten, y la cobertura del paso donde difieren.
- **P**: con el mismo estado en los dos, primitivas del nativo (posición en pantalla, UV, color, semitransparencia,
  orden) frente a las del port, y órdenes de la SPU frente a las del port.
  **Límite conocido** (`informes/N3.md`, segunda parte): el port no tiene OT ni SPU, así que el comparador P de
  `replay oraculo` solo compara los sonidos pedidos (`Sound_Play` frente a `Mundo::sonidos`). Para lo que solo se ve
  en la OT, compara lo que se pueda (la lógica que decide qué se dibuja, con vectores o traza) y lo que no, excepción
  con motivo concreto para la revisora; nunca `igual` sin comparación.
- **Regla de `igual`**: solo si una prueba o la traza compara de verdad los efectos de la función (campos que entran en
  el volcado, o vector). Una divergencia declarada no es `igual`. Mira qué compara `tools/oraculo/src/volcado.rs`.
- Los vectores con matrices del GTE y bytes de punteros se sacan con el nativo actual (`oraculo nativo … --vectores`);
  los de `oraculo_mohectores_t1` no los traen.

{extra}Trabaja en **bloques de 30-50 funciones**, de lo básico hacia arriba. Por cada diferencia:
1. decide **leyendo el decomp** quién tiene razón (el port, o el nativo: arnés, GTE, parche);
2. escribe la prueba con datos del nativo y **comprueba que falla** antes del arreglo (apunta el commit base);
3. arregla en un **commit pequeño** (`área: Resumen`), con la prueba en verde;
4. si el fallo está en el nativo, arréglalo allí y explícalo en el informe.

Lo que se decida no arreglar (divergencia aceptada: red, plataforma, decisión de diseño) va como **excepción con
motivo**, que revisará otra sesión. Una función que no corre en ningún escenario: crea el escenario; si es imposible,
excepción «inalcanzable: <motivo>».

## Lo que actualizas en `{REVW}\\funciones.csv` (solo tus filas)

`ejecucion` (escenario y paso, o veces en el registro de llamadas), `resultado` (`igual` o `arreglado`), `prueba`
(`ruta::nombre`), `commit` (si se arregló), `excepcion` (si la hay). No toques `revisada_por` ni
`revision_excepcion`: son de la revisora.

## Informe (además de lo común)

- tabla por función: método, resultado, prueba, commit;
- para cada arreglo: qué hacía mal el port, qué dice el decomp (archivo:línea) y la prueba que fallaba antes;
- excepciones con motivo;
- **lista para que el usuario pruebe jugando** el port: nivel, situación, qué debe ver ahora.
""")
    escribir(f"{tid}R", f"revisar la tanda {tid} ({', '.join(mods)})", f"""
Eres la sesión **revisora** de la tanda **{tid}** ({lista}). Eres **nueva y de solo lectura**: no tocas el checkout
del repo (`{REPO}`) ni haces commits en él. Puedes crear un **worktree aparte** en `{ORACULO}\\worktrees\\{tid}R`
(`git worktree add`, sin ramas nuevas que queden; bórralo con `git worktree remove` al terminar) y usar
`CARGO_TARGET_DIR={ORACULO}\\target_revision`. Escribes solo en `{REVW}` (tu informe y las columnas
`revisada_por` y `revision_excepcion` de las filas de {tid} en `funciones.csv`).

Lee antes: el plan (Fase T), `{REVW}\\informes\\{tid}.md` y los commits que cita, `estado.md`, `funciones.csv`.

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

Si todo está bien, pon `revisada_por = {tid}R` en las filas de {tid}. Si encuentras **cualquier error** (prueba que no
fallaba, arreglo infiel al decomp, función mal dada por igual, excepción sin base), la tanda **se rehace**: el informe
empieza con `VEREDICTO: SE REHACE` y la lista de errores, con todo lo necesario para que la sesión que arregla los
corrija. Si no, empieza con `VEREDICTO: OK`.

Tu informe va en `{REVW}\\informes\\{tid}R.md` (si ya existía de una revisión anterior, renómbralo a
`{tid}R_<n>.md` y escribe el nuevo).
""", repo=False)

print("prompts:", sorted(p.name for p in (REV / "prompts").glob("*.md")))
