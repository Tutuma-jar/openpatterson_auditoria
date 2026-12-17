# Plan: un nativo propio del decomp y herramientas para auditar el port por tandas

## Contexto

Las 16 auditorías de lectura (v1) dejaron un inventario completo, pero sus veredictos eran opiniones. Los arreglos los
revisó la misma sesión que los escribió, y `replay todas` solo compara el port consigo mismo, así que se escaparon
muchas cosas. La v2 se canceló.

Esta revisión mide **cada función del decomp por lo que hace al ejecutarse**. La referencia es **un nativo propio**:
el C de `moh99_decomp` compilado para Windows de 32 bits, sin pantalla, con un arnés propio que hace de hardware y de
SDK y que registra todo. No hace falta que sea idéntico a la PS1, pero sí fiel al decomp.
- **No se usa `moh99_native_making`:** ni su código, ni sus binarios, ni sus grabaciones.
- **Del repo del port no se reutiliza nada que pueda tapar un fallo:** ni GTE, ni tablas, ni lectura del disco.

Cada diferencia se **arregla con una prueba hecha con datos del nativo**, la revisa otra sesión, y el usuario lo
prueba jugando el port al cerrar cada tanda.

**Cómo se ejecuta:** al aprobar, esta sesión solo lanza **una sesión orquestadora limpia** (`start_session`:
user_asked, context fresh, en el repo), con este plan como brief. La orquestadora escribe los prompts y lanza sus
propias sesiones individuales, como mucho dos a la vez.

## Lo que hay

- **En el equipo:**
  - Rust 1.100 con los objetivos `i686-pc-windows-msvc` y `wasm32` instalados;
  - el enlazador x86 de VS Build Tools 18 (`…/MSVC/14.51.36231/bin/Hostx64/x86/link.exe`);
  - clang 22 de MSYS2 (`C:/msys64/clang64/bin/clang.exe`, con objetivos x86, wasm32 y mipsel) y `lld-link`;
  - Python.
- **El decomp** (`moh99_decomp`, solo lectura):
  - Las 2 269 funciones del juego están en C (el SDK está en asm). Las unidades están en `config/units.json`.
  - Los símbolos y direcciones están en `config/symbols*.txt`, y los desplazamientos de las estructuras comentados en
    `src/level/level.h`.
  - El motor está documentado en `docs/motor/*.md` y los hallazgos en `docs/research.md`.
  - Las macros `gte_*` están en `include/gte.h` y `gte_macros.inc`.
  - El disco original está en `Documents/Proyectos/Medal of Honor (USA)/`.
  - **El decomp ya prevé un puerto.**
    - Tiene el modo `-DPORTABLE` (las macros `MATCH_*` como C llano), probado función a función sin diferencias
      (`docs/research.md` §9.1).
    - Compila con gcc 15 `-m32`, `-std=gnu89 -ffreestanding -nostdinc`, y en 32 bits todos los campos caen en su
      sitio (§9.2).
    - `docs/motor/plataforma.md` y `docs/plataforma.csv` dan, por función, su clase (`asm`, `hw`, `cd`, `pad`, `spu`,
      `gpu`, `gte`, `sistema`, `pura`) y las llamadas al SDK. Son **215 funciones del SDK** (172 sin contar libc y
      libm), y 1 593 de las 2 269 son puras.
  - **El asm:**
    - 82 sentencias `__asm__` en 18 archivos: sobre todo las macros de `gte.h` (una instrucción por sentencia),
      `common.h` y unas pocas sueltas en `src/level` (`objects.c`, `projectile.c`, `prop.c`, `sky.c`,
      `hit_indicator.c`).
    - Las 31 funciones de clase `asm` son el dibujo del SLUS: `game_80010000.c`, `game_800169FC.c`, `comp_draw.h` y
      `skin_asm.h`, asm transliterado con variables de registro.
  - **Trampas que ya están documentadas:**
    - `Obj_Create` lee `def->type` con `def` nulo;
    - el fin del programa de animación se decide por el signo de una dirección de KSEG0, así que **el montón tiene que
      quedar en 0x80000000 o más arriba**;
    - `SetSp` pasa la pila al scratchpad.
- **El port:**
  - Las mismas unidades (16.16, ángulos de 4096) y el `rand` de PSY-Q.
  - Grabaciones `.opgrab` con un `Comando` por paso y trazas en `grabaciones/` (20 pares): `crates/sim/src/grabacion.rs`.
  - `Comando::botones` (`crates/sim/src/comando.rs`:88) da los botones del esquema 1, pero no los ejes.
  - `con_mando` es privado: `crates/app/src/lib.rs`:2307.
  - Pruebas con disco en `crates/game/tests/disco.rs` y `crates/sim/tests/disco.rs`. `replay todas` está en
    `tools/replay`.
  - El workspace incluye `crates/*` y `tools/*`.
- **Funciones que entran:** las 1 601 de los módulos de `auditoria_openpatterson/v2/inventario_HEAD`, y las 608 NA se
  confirman.

## Dónde se trabaja

- **`tools/nativo/` (repo):**
  - **Fuera del workspace** (`exclude` en el `Cargo.toml` raíz), con su propio `Cargo.lock` y su
    `.cargo/config.toml` con `target = "i686-pc-windows-msvc"`, para que `cargo test`, clippy y wasm32 del resto no
    cambien.
  - Lee el decomp de `OPENPATTERSON_DECOMP` y el disco de `OPENPATTERSON_DISC`. Sin ellos, no compila el C y las
    pruebas se saltan.
  - En el repo **no entra nada del juego:** ni C del decomp copiado, ni binarios, ni datos.
- **`tools/oraculo/` (repo, dentro del workspace):** el lado del port, que lee lo que saca el nativo y compara.
- **`C:\Users\Pablo\Documents\Proyectos\oraculo_moh\`:** el `target` del nativo, las trazas, los vectores y los
  volcados.
- **`auditoria_openpatterson\revision\`:** `prompts/`, `informes/`, `funciones.csv`, `estado.md`.
- **Commits:** en local, en el formato «área: Resumen», sin Co-Authored-By y sin push. Las ventanas y consolas, sin
  robar el foco.

## Fase N1: el nativo (sesión N1)

1. **Compilación** (`tools/nativo/build.rs`):
   - clang compila las unidades C del SLUS y de LEVEL según `units.json`, con
     `--target=i686-pc-windows-msvc -DPORTABLE -std=gnu89 -ffreestanding -nostdinc -O1 -fwrapv -fno-strict-aliasing
     -fno-omit-frame-pointer -fno-delete-null-pointer-checks`;
   - **sin tocar el decomp:** cabeceras propias delante en la ruta de búsqueda (`gte.h` con cada macro como llamada
     al GTE en software, `include_asm.h`, `pad.h`, `gpu.h`) y `-include nativo.h` forzado;
   - **las sentencias `__asm__` sueltas y las funciones de clase `asm`** (el dibujo del SLUS) se pasan a C con
     parches en `tools/nativo/parches/`, aplicados a copias en `OUT_DIR`. Cada parche dice qué instrucciones traduce,
     y las del GTE se prueban contra el GTE en software;
   - las llamadas al SDK salen de `docs/plataforma.csv`, y el arnés implementa esas 215 (o las deja en un stub
     declarado).
   
   Los tres overlays se compilan como **programas separados** (`nativo_level`, después `nativo_level2p` y
   `nativo_shell`), cada uno con el C del SLUS, para que no choquen sus símbolos.
2. **Memoria:**
   - punteros de 32 bits, como en la PS1, así que valen los desplazamientos de `level.h` y los archivos del disco con
     punteros dentro;
   - exe con `/LARGEADDRESSAWARE`, que en Windows de 64 bits da los 4 GB;
   - con `VirtualAlloc`, **la RAM de la PS1 se reserva en 0x80000000** (2 MB, o lo que pida el montón) y el
     scratchpad en 0x1F800000. Así valen tal cual el `SCRATCHPAD(off)` de `level.h` y la prueba del signo de KSEG0;
   - el montón del juego va en esa RAM;
   - `SetSp` no mueve la pila;
   - las lecturas por debajo de 0x10000 (punteros nulos más un desplazamiento, como `Obj_Create`) las atiende un
     manejador de excepciones que devuelve ceros y las apunta.
3. **El arnés, en Rust** (SDK y hardware como `extern "C"`):
   - **GTE propio:** escrito a partir de la especificación (psx-spx y `docs/motor`), sin mirar `crates/sim/src/gte.rs`
     ni `crates/libgte`;
   - **libgte de matemáticas:** `rsin`, `rcos`, `ratan2`, `SquareRoot0/12`, con las tablas leídas del SLUS del disco;
   - **`rand` y libc:** LCG de PSY-Q, y `memcpy`/`memset`/`str*` como en la consola;
   - **GPU:** no dibuja; guarda las primitivas de cada `DrawOTag` (recorre la OT) y lleva una VRAM de 1024×512 para
     `LoadImage`, `MoveImage` y `StoreImage`;
   - **SPU y libsnd:** guarda cada orden y lleva el estado de las voces que el juego consulta, con un modelo de
     duración declarado;
   - **CD y libds:** lector ISO9660 y MODE2 propio sobre el `.bin`;
   - **streaming y MDEC:** los vídeos dan «terminado»;
   - **tarjeta de memoria:** vacía o en memoria;
   - **mando:** botones y ejes por VSync, leídos de un archivo de entrada;
   - **VSync:** contador determinista, con 2 VSync por paso lógico como en LEVEL y sin pasos atrasados; las
     llamadas de VSync se hacen en puntos fijos.
4. **Arranque directo de un nivel:** misión, nivel, dificultad, opciones y semilla de `rand`, poniendo las globales
   que pondría la shell y entrando en LEVEL.
5. **Comprobación:**
   - 1_1 corre 10 000 pasos sin entrada sin romperse;
   - dos ejecuciones dan el mismo volcado;
   - la salud y la posición inicial del jugador cuadran con `docs/motor`.

## Fase N2: las herramientas del nativo (sesión N2)

1. **Generadores desde clang:**
   - `-Xclang -ast-dump=json` y `-fdump-record-layouts` sobre el decomp, en el objetivo i686, dan la firma de cada
     función y la **disposición de cada estructura** (campo, desplazamiento y tipo);
   - de ahí se generan los serializadores por nombre de campo y la tabla nombre ↔ puntero de cada función y global,
     en C, compilada en el mismo programa.
   
   Así no se escriben desplazamientos a mano.
2. **Volcado por paso lógico:**
   - qué entra: `g_TickCount`, la semilla de `rand`, el jugador (`Obj` y `PlayerCtl` enteros, por campo), la lista de
     objetos, los guiones, los objetivos y el estado del nivel;
   - formato: texto o JSON con nombres de campo, en `oraculo_moh/trazas/`.
3. **Registro de llamadas:** `-finstrument-functions` con `__cyg_profile_func_enter/exit` da qué funciones corren en
   cada paso y cuántas veces (cobertura).
4. **Vectores por función:** para las funciones de la tanda, hasta N llamadas variadas. De cada una se guarda:
   - los argumentos, leídos del marco de la pila con la firma generada;
   - las estructuras a las que apuntan;
   - la memoria del juego antes y después (globales, montón y scratchpad, como diferencia), traducida a
     «objeto/campo»;
   - el valor devuelto.
5. **Versión con UBSan:** `-fsanitize=undefined` saca el comportamiento indefinido del decomp. Cada caso se apunta con
   su decisión (qué valor se da como bueno).
6. **Validar el GTE propio:** se compara con `crates/sim/src/gte.rs` del port con entradas al azar. Si no coinciden,
   se decide con la especificación cuál está mal. Si el que falla es el del port, es un hallazgo para la tanda de M13.
7. **Visor mínimo:** dibuja a PNG las primitivas de un paso (planas y con textura, sin efectos) para comprobar a ojo
   que la escena tiene sentido.

## Fase K: clasificar las 1 601 funciones (sesión K, de solo lectura, a la vez que N1)

Resultado: `revision/funciones.csv`, con una fila por función. Columnas:
- id;
- equivalente en el port (fn y archivo:línea, o varias);
- método de verificación:
  - **V (vector):** la fn del port se puede llamar con el mismo estado;
  - **T (traza):** lógica con estado y reparto distinto; se compara paso a paso;
  - **P (primitivas y sonido);**
- programa (`nativo_level`, `nativo_level2p` o `nativo_shell`).

Se comprueban las 1 601 filas y las 608 NA.

## Fase O2: el lado del port (sesión O2, después de N2)

1. **Mando:**
   - `con_mando` pasa a ser una función pura, `fn(botones, ejes) -> Comando`;
   - su inversa completa (botones, cruceta y ejes analógicos) sirve para convertir cada `.opgrab` en la entrada del
     nativo.
   
   Así las 20 grabaciones del repo y las que haga el usuario jugando el port sirven para los dos.
2. **El volcado del port:** los mismos campos y nombres que el del nativo, por paso.
3. **`tools/oraculo` compara:**
   - el primer paso y el primer campo distintos;
   - qué funciones corrieron en ese paso según el nativo;
   - los objetos se emparejan por clase y orden de alta, y si no cuadra, por posición; lo que no se pueda emparejar
     se informa aparte.
4. **`replay oraculo`:** las trazas del nativo (solo números) se guardan en `grabaciones/oraculo/` y `replay oraculo`
   compara el port con ellas. La regresión pasa a medirse contra el nativo.
5. **Escenarios:**
   - una grabación por nivel de la campaña, de LEVEL2P y de la shell;
   - las que hagan falta para que corran todas las funciones (la cobertura dice cuáles faltan).
   
   Una función que no corra nunca queda apuntada como inalcanzable, con su motivo.
6. **Después:** N3 hace `nativo_level2p` y `nativo_shell` igual que N1, y la shell se compara por estado de menús.

## Fase T: comparar y arreglar, por tandas de módulos

Hay tres formas de comparar:
- **V:** adaptadores en `tools/oraculo` (`Obj` ↔ `Entidad`, `PlayerCtl` ↔ jugador, guiones…) que montan el estado
  del port con el vector, llaman a la fn del port y comparan. Cada función tiene una prueba.
- **T:** `replay oraculo` y la cobertura del paso en el que difieren.
- **P:** con el mismo estado en los dos, las primitivas guardadas por el nativo (posición en pantalla, UV, color,
  semitransparencia, orden) frente a las del port, y las órdenes de la SPU frente a las del port.

**Tandas** de 30-50 funciones, de lo básico hacia arriba:
1. M13: punto fijo, `inlines.h`, objetos y bucle.
2. M02: colisión.
3. M01: jugador.
4. M04: animación.
5. M03: enemigos.
6. M05: guiones y objetos.
7. M06: efectos y sonido.
8. M07: cámara y dibujo.
9. M08 y M09: LEVEL2P.
10. M10-M12: shell.

**Cada tanda:**
1. **Sesión que compara y arregla:**
   - escribe los adaptadores y las pruebas;
   - arregla en commits pequeños, con la prueba del nativo en verde;
   - si la diferencia está en el nativo (arnés o GTE), lo arregla allí y lo explica;
   - verificación: fmt, clippy (también wasm32), `cargo test --release` con disco, `replay todas` y
     `replay oraculo`;
   - informe en `revision/informes/Tn.md`.
2. **Sesión revisora**, nueva y de solo lectura:
   - comprueba en un worktree aparte que las pruebas fallaban antes del arreglo;
   - lee el diff frente al decomp;
   - revisa al azar el 10 % de las funciones dadas por iguales;
   - si encuentra un error, la tanda se rehace.
3. **El usuario prueba jugando** con la lista del informe.

## Orquestación (la sesión orquestadora)

- **Arranque:**
  1. crea `revision/` y escribe cada prompt a partir de este plan: contexto, alcance, reglas, verificación y
     entrega;
  2. lanza las sesiones con `start_session`: user_asked, context fresh, sin worktree, wake_when_done.
- **Orden:**
  - ranura 1: N1 → N2 → O2 → N3;
  - ranura 2: K → las tandas, alternando la sesión que arregla y la revisora. La T1 empieza cuando N2 y O2 dan
    vectores.
  
  Como mucho dos sesiones a la vez, y solo una escribe en el repo a la vez: mientras K lee, N1 escribe.
- **Con cada aviso:**
  - comprueba el informe, los commits y las pruebas;
  - actualiza `funciones.csv` y `estado.md`;
  - lanza lo siguiente;
  - le dice al usuario qué probar jugando.
- **Problemas:** si una sesión se para sin informe, se la reanuda con SendMessage. La orquestadora no escribe en el
  repo.

## Verificación

- **El nativo:**
  - dos ejecuciones dan el mismo volcado, y el registro de llamadas no lo cambia;
  - UBSan apuntado;
  - el GTE propio coincide con el del port o la diferencia está explicada;
  - el PNG de 1_1 se reconoce.
- **Cobertura:** `revision/cobertura_oraculo.py` termina en `RESULTADO: OK` cuando:
  - las 1 601 funciones tienen método, ejecución registrada, resultado y prueba, o una excepción con motivo que ha
    revisado otra sesión;
  - las 608 NA están confirmadas.
- **Por tanda:** las pruebas pasan; fallaban antes del arreglo; la muestra del 10 % está limpia; el usuario lo ha
  probado jugando.

## Riesgos

- **Es un proyecto de semanas.** N1 es la pieza más grande (el arnés y el GTE), y las tandas, por los adaptadores.
- **El nativo puede tener fallos propios** (GTE, el modelo de la SPU, comportamiento indefinido):
  - la revisora comprueba también el lado del nativo;
  - cuando el nativo y el port no coinciden, se decide leyendo el decomp, no dando por bueno al nativo.
- **Lo que el compilador moderno cambia** (variables sin inicializar, orden de evaluación) lo destapa UBSan y se
  apunta.
