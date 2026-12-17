"""Genera los prompts de la auditoría de verificación (v2) a partir de los síntomas vistos jugando."""
import os, sys

OUT = sys.argv[1]
AUD = 'C:/Users/Pablo/Documents/Proyectos/auditoria_openpatterson'
REPO = 'C:/Users/Pablo/Documents/Proyectos/openpatterson_rust'
DECOMP = 'C:/Users/Pablo/Documents/Proyectos/moh99_decomp'

CABECERA = f"""Contexto: openpatterson_rust ({REPO}, esta carpeta) es un port en Rust de Medal of Honor de PS1. Su decomp
está en local en {DECOMP} (src/level, src/level2p, src/shell, src/main, include, docs/motor): léelo en local, nunca en
la web.

Esta es la auditoría de verificación (v2). La primera auditoría (v1) se hizo sobre el commit 27c43e0, repartida en 16
módulos. Sus informes están en {AUD}/informes/M01.md … M16.md. Después se implementaron sus arreglos en 79 commits
(`git log 27c43e0..db5403e`: unas 12 700 líneas nuevas en crates y tools; docs/divergencias.md creció 364 líneas, y las
funciones del decomp con estado «divergencia declarada» pasaron de 44 a 112). La v2 la forman 14 sesiones de solo
lectura: V1-V7 diagnostican los síntomas vistos jugando y C1-C7 revisan la cobertura de funciones; van de dos en dos.

Inventario y mapa decomp → port de la versión actual: {AUD}/v2/inventario_HEAD (decomp_funciones.csv con la columna
equivalente_port, port_fn.csv; commit.txt dice el commit). Los de v1 están en {AUD} (decomp_funciones.csv,
modulos/Mxx_funciones.csv).

Reglas de la sesión: SOLO LECTURA. No edites el repositorio, no hagas commits ni ramas y no arregles nada: hay otras
sesiones trabajando en esta carpeta. Si compilas o ejecutas algo, usa
CARGO_TARGET_DIR={AUD}/v2/target: ya está compilado (release y pruebas) y lo comparte otra sesión; si cargo espera a un
bloqueo, es normal. Deja las capturas, trazas y grabaciones en tu carpeta temporal, nunca en el repositorio. Imagen del disco: OPENPATTERSON_DISC=C:/Users/Pablo/Documents/Proyectos/Medal of
Honor (USA)/Medal of Honor (USA).cue. Para ver algo sin jugar a mano: `--background`, `--nivel`, `--vista`, `--pasos` y
`--captura` del visor, y las grabaciones con `--reproducir`/`--traza` y tools/replay (README.md, «Parámetros del
visor»). docs/divergencias.md lista lo distinto a propósito: si un síntoma sale de un punto declarado, dilo y di si la
declaración está justificada o si hay que volver al original."""

METODO = """## Método obligatorio

Para cada síntoma:
1. Localiza el comportamiento en el original: funciones, archivo:línea, constantes y orden. Lee enteras las funciones
   implicadas; sigue las llamadas lo que haga falta.
2. Localiza el del port (archivo:línea, fn) y compáralo con el original: constantes, orden, ramas, unidades (16.16,
   4.12, pasos frente a fotogramas) y efectos sobre otros objetos.
3. Di si es una regresión de los arreglos de v1 o si ya estaba: `git log -L`, `git log -S` o `git blame` sobre
   27c43e0..HEAD, con el commit que lo introdujo. Mira si el informe de v1 de ese módulo ya lo recogía y qué decía.
4. Comprueba la causa con una prueba, una traza, una captura o una grabación cuando se pueda. Si no se puede, di qué
   falta y cómo se comprobaría.
5. Las pistas son hipótesis: confírmalas o descártalas, no las des por buenas. Si un síntoma no es un fallo
   (el original hace lo mismo), demuéstralo con archivo:línea del decomp."""

ENTREGA = """## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {ruta} (fuera del repositorio).

A. Una sección por síntoma: qué hace el original (archivo:línea), qué hace el port (archivo:línea), causa raíz,
   regresión de v1 (commit) o anterior, cómo lo comprobaste, arreglo propuesto, tamaño S/M/L, capa («sim» si cambia
   la simulación: cambian las trazas de grabaciones/; «dibujo» si es render/app; «app/shell») y ✔ si está comprobado en
   los dos lados.
B. Otras diferencias que encuentres de camino, con el mismo formato.
C. Arreglos de más a menos visible, con las dependencias entre ellos (qué arreglo arregla varios síntomas).
D. Lo que no pudiste cubrir y por qué.

No arregles nada."""

SESIONES = [
    ('V1', 'Shell, carga de misión y pausa', [
        ('V1.1', 'No hay personajes animados en los menús de la shell.',
         'Los actores de la shell (`src/shell/actor_track.c`: `ActorTrack_*`, `Model_ApplyPose`; `src/shell/model.c`: '
         '`Model_Load`, `Model_Draw`, `Model_StepLightBlend`) no están portados: el informe v1 M10 los da como '
         'divergencia declarada. Di qué falta exactamente, en qué pantallas salen, qué datos del disco usan '
         '(`.sst`, ver `crates/assets/src/sst.rs`) y cuánto costaría portarlos.'),
        ('V1.2', 'Al cargar una misión, los bordes de la pantalla ancha no se ponen negros, y se ve el nivel antes de que '
         'aparezca el jugador.',
         'En el original, el fundido de entrada (`src/level/fade.c`: `ScreenFade_Create`, `ScreenFade_Update`, '
         '`ScreenFade_Draw`; dos `POLY_FT4` en modo resta, de 0xFF a 0) y el orden de `Level_Run`/`InitNewLife` en '
         '`src/level/main_loop.c` (docs/motor/arranque.md). En el port: `crates/app/src/lib.rs` y el fundido de '
         '`crates/app`. Mira cómo cubre el fundido la pantalla ancha (docs/divergencias.md, «Pantalla ancha»), qué '
         'se dibuja antes del primer paso del jugador y si la imagen de carga (`Screen_ShowImage`, '
         '`src/level/screen.c`) se ve.'),
        ('V1.3', 'El menú de pausa, con su fondo amarillo, no cubre toda la pantalla.',
         'En el original: `Pause_Update` (`src/level/main_loop.c`, docs/motor/arranque.md «Pausa») y los paneles '
         '(`src/level/panel.c`). En el port: `crates/app/src/pausa.rs`. Mira el tamaño del panel frente a la pantalla '
         'ancha: si el original lo pone a pantalla completa en 512×240, el port debe estirarlo o centrarlo como diga '
         'docs/divergencias.md.'),
    ], 'Además, revisa el diff 27c43e0..HEAD de `crates/app/src/pausa.rs`, del fundido y de la carga del nivel.'),
    ('V2', 'Explosiones y destrucción en cadena', [
        ('V2.1', 'La explosión de las granadas hace un destello más brillante al terminar su animación.',
         'En el original: `src/level/explosion.c` (`Explosion_Draw`:48, `Explosion_UpdateParts`:125, '
         '`Explosion_Update`:199, `Explosion_Create`:351), la luz dinámica y `ScreenFlash_*` de `src/level/fade.c`. '
         'En el port: `crates/app/src/estallidos.rs`, `crates/app/src/efectos.rs` y lo que dibuje la luz de la '
         'explosión. Mira el último fotograma del fuego, la semitransparencia (modo y color) y la luz al apagarse.'),
        ('V2.2', 'El daño de las explosiones dura más de lo que debería.',
         'docs/motor/efectos.md, «La explosión hace daño»: `Explosion_Create` le da una pieza `PART_HIT5` de radio '
         '`spread · radiusMul`, y en LEVEL deja de chocar cuando no queda fuego vivo (`SprGroup.live` a 0: '
         '`boundRadius` y `numParts` a 0). En el port: `paso_explosiones` (`crates/sim/src/proyectil.rs`:1908) y '
         'alrededores. Mide en pasos cuánto daña cada una en los dos lados.'),
        ('V2.3', 'No todas las cajas que deberían explotar lo hacen.', None),
        ('V2.4', 'Hay puertas que se destruyen con la explosión de unas cajas (seguramente con guion) y no se destruyen.',
         None),
        ('V2.5', 'BLOQUEANTE. En una misión hay depósitos de combustible que deben destruirse con la explosión de otras '
         'cosas de alrededor, y no lo hacen. Como no se destruyen, el objetivo no se da por cumplido y el nivel no se '
         'puede terminar.',
         'Es el síntoma más grave de la auditoría: empieza por él. Di en qué misión y nivel está, qué objeto es cada '
         'depósito, qué guion lleva y cómo marca el objetivo (variables o banderas del guion, `MSG_*`, lo que lea la '
         'condición de fin de nivel). Sigue la cadena hasta el objetivo cumplido en los dos lados.'),
    ], 'V2.3, V2.4 y V2.5 tienen seguramente la misma causa. En el original, la explosión choca con los objetos del '
       'escenario (su `collideMask` incluye objetos y escena), y `Prop_OnTouch` (`src/level/prop.c`:31) manda '
       '`MSG_HURT` al guion del objeto (`prop.c`:86); el guion decide si estalla, abre la puerta o lanza otra explosión '
       '(`SpawnEffect` en `src/level/script.c`, docs/motor/guiones.md y efectos.md). En el port: '
       '`mensaje_directo(..., msg::HURT)` en `crates/sim/src/proyectil.rs`:2105 y :2249, y `crates/sim/src/guion.rs`. '
       'Busca qué objetos concretos fallan (nivel y objeto: usa el registro y los guiones del disco), y sigue la cadena '
       'entera: la explosión toca el objeto → mensaje → guion → efecto → siguiente objeto. Además, revisa el diff '
       '27c43e0..HEAD de las explosiones y de los mensajes de daño.'),
    ('V3', 'Impactos de bala: enemigos, rejillas y cajas', [
        ('V3.1', 'A veces los disparos atraviesan a los enemigos y no les hacen daño.', None),
        ('V3.2', 'Las rejillas de ventilación destructibles (en los pasos donde se avanza arrastrándose): las balas las '
         'atraviesan y no se rompen hasta que cambias de ángulo.', None),
        ('V3.3', 'Las cajas no tienen la animación de cuando se rompen.',
         'En el original: `BoxProp_Create`:616, `BoxProp_Draw`:606, `AnimProp_*`:507-513 y `Prop_OnTouch`:31 de '
         '`src/level/prop.c`, `Debris_Create` (`src/level/debris.c`:233) y lo que haga el guion del objeto al recibir '
         '`MSG_HURT` (programa de animación del `.bsd`, docs/motor/animacion.md). Di si el port no anima la rotura, '
         'no suelta los trozos o no recibe el golpe.'),
        ('V3.4', 'Hay cajas que se destruyen con un solo tiro.',
         'Compara la vida o el umbral de daño de cada clase de caja (guion del objeto, contador de golpes, `MSG_HURT`) '
         'y el daño por bala (`Obj_Hurt`, clase y daño de las piezas). Puede ir con V3.3 y con V2.3: di si las cajas '
         'que se rompen de un tiro son las mismas que deberían estallar o tener otra rotura.'),
    ], 'V3.1 y V3.2 tienen pinta de compartir causa. Hipótesis que hay que comprobar: los commits a060941 y 4127647 '
       'sacan las balas del jugador de la boca del arma; si la boca queda dentro o más allá del objeto (arrastrándose '
       'pegado a la rejilla, o con el enemigo muy cerca), la recta de la bala empieza detrás y no lo toca. Compara con '
       'el original: `Player_Fire`, `Weapon_GetBarrelPoints` y el origen de la recta (`src/level/player.c`, '
       '`projectile.c`), `Obj_TraceLine`, `Obj_RayParts`, `Obj_CollideAll`, `Obj_Hurt` y `Obj_DefaultOnDamage` '
       '(`src/level/obj_collide.c`), y `Projectile_OnTouch`. Revisa también 7ac9b50, f704f0b, d346c29 y 9a042bc, y el '
       'informe v1 M02 (S2). Para la rejilla mira por qué depende del ángulo: planos de la caja, orden de las caras, '
       'radio de límites o recorte. Además, revisa el diff 27c43e0..HEAD de las balas y los choques.'),
    ('V4', 'Arma en primera persona, apuntar y armas de los soldados', [
        ('V4.1', 'Al apuntar, el arma desaparece y tampoco se ven las trazadoras.',
         'En el original: `Player_UpdateAim`, `Player_Draw`, `Player_DrawScope` y `Player_DrawAimCross` '
         '(`src/level/player.c`), el zoom (`View.dist`, docs/motor/camara.md) y `Projectile_SetTracer`/'
         '`Projectile_DrawTracer` (`src/level/projectile.c`:679 y :1145). Di con archivo:línea si el original oculta '
         'el arma al apuntar con cada tipo de arma (con y sin mira telescópica) y si dibuja las trazadoras en ese modo. '
         'En el port: commits 376fa2d, ac1ecd8, 8464c0a y 4127647; `crates/app` y `crates/render` (arma en primera '
         'persona y trazadoras de `crates/app/src/efectos.rs`).'),
        ('V4.2', 'A veces las armas de los enemigos salen volando cuando mueren.',
         'En el original: `src/level/enemy_attach.c` (`Attachment_Fall`:179, `Attachment_Launch`:263, '
         '`Enemy_FreeAttachments`:44, `Enemy_SetAttachments`:621) y quién lo llama al morir. En el port: commits '
         '4f03237 («Suelta el arma del soldado con su modelo») y 615a6d9. Compara velocidades, gravedad, rebote, azar y '
         'en qué casos sale disparada; di si «a veces» depende del azar, de la animación de muerte o de la explosión.'),
    ], 'Además, revisa el diff 27c43e0..HEAD del arma en primera persona, de la mira y de lo que sueltan los soldados.'),
    ('V6', 'Jugador: conductos y techos', [
        ('V6.1', 'Puedo ponerme de pie dentro de los conductos por los que hay que ir arrastrándose.',
         'En el original: `Player_Crouch`:96 y `Player_Stand`:47 de `src/level/player.c` (si comprueba el techo antes '
         'de levantarse, y con qué altura) y lo que obliga a ir agachado. En el port: `levantarse` y el agacharse de '
         '`crates/sim/src/jugador.rs`.'),
        ('V6.2', 'Me meto dentro de los techos (la cámara o el jugador atraviesan el techo).',
         'En el original: el choque con el techo y la altura de la cabeza (`src/level/collide.c`, `walls.c`, '
         '`floor.c`; docs/motor/colision.md y jugador.md) y la altura del ojo (`eyeHeight`, docs/motor/camara.md). Di si '
         'pasa al saltar, al levantarse o al subir rampas.'),
    ], 'Los dos parecen la misma falta: no se mira el techo. Revisa si es una regresión de los commits del suelo y la '
       'colisión (24e1ce2 «Busca el suelo de colisión como Coll_WorldFloorAt», 4ea89a7) o si ya estaba en 27c43e0, y '
       'qué decía el informe v1 M01 y M02. Además, revisa el diff 27c43e0..HEAD de la colisión del jugador.'),
    ('V7', 'Soldados: atascos y armas montadas', [
        ('V7.1', 'Los soldados se atascan.',
         'En el original: el movimiento y la elección de destino de los soldados (`src/level/enemy.c`, `ai_sight.c`, '
         'docs/motor/ia.md y enemigos.md) y su choque con paredes y objetos. En el port: commits 24e1ce2 («hace que la IA '
         'sondee las paredes»), 2ed7e93 («Pide el destino nuevo solo al programa de los soldados»), 37d4afd '
         '(`Obj_DistXZ`) y d346c29 (soldados contra las cajas de los objetos). Di dónde y por qué se atascan.'),
        ('V7.2', 'Los soldados no pueden usar las armas montadas.',
         'En el original: cómo usa un soldado un arma fija (`FixedGun_Update`:236, `FixedGun_OnTouch`:422 y '
         '`FixedGun_Create`:432 de `src/level/prop.c`, el guion o el programa de animación del soldado que la monta). '
         'En el port: `crates/sim/src/arma_fija.rs` y las divergencias de «La ametralladora fija».'),
        ('V7.3', 'Cuando disparo a un soldado que está en la animación de usar el arma montada, recibe el primer daño, '
         'pero después las balas lo atraviesan y no puede morir: es invencible y me puede hacer daño.',
         'Mira qué piezas de choque tiene el soldado en esa animación y cómo cambian tras el primer golpe: clase y daño '
         'de las piezas (orden 12, `Obj_SetPartKinds` en `src/level/obj_collide.c`), `Enemy_OnTouch`, '
         '`Obj_DefaultOnDamage` y la reacción al golpe del programa de animación. Puede compartir causa con V3.1.'),
    ], 'V7.2 y V7.3 seguramente van juntas: el soldado no queda bien enganchado al arma fija. Lee el informe v1 M05 '
       '(FixedGun_*) y M03. Además, revisa el diff 27c43e0..HEAD de la IA de los soldados y del arma fija.'),
]

V5 = f"""# Auditoría v2 V5: Divergencias nuevas

{CABECERA}

## Tu alcance

Las divergencias añadidas o cambiadas en docs/divergencias.md desde la primera auditoría:
`git diff 27c43e0..HEAD -- docs/divergencias.md` (+364 −90 líneas; cada commit «docs: Declara las divergencias que
quedan de la auditoría Mxx» añadió las de su módulo). Las funciones del decomp que se dan por divergencia declarada
pasaron de 44 a 112. Declarar es la salida fácil cuando un arreglo cuesta, así que hay que comprobar cada punto.

## Método obligatorio

1. Inventario: una fila por punto añadido o cambiado, con el commit que lo declaró y la diferencia del informe v1
   (`informes/Mxx.md`, n.º) de la que sale.
2. Para cada uno:
   - Lee el original (archivo:línea) y el port (archivo:línea).
   - Comprueba que el port hace lo que dice el texto.
   - Clasifícalo:
     a) imposible o sin sentido en el port (plataforma, red, formato, ventana);
     b) mejora deliberada que no cambia el juego;
     c) cambia el juego y debería volver al original;
     d) el texto no coincide con lo que hace el port.
3. Crúzalo con los síntomas vistos jugando: menús sin personajes animados; bordes de la pantalla ancha y nivel visible
   antes del jugador; pausa que no cubre la pantalla; destello de la granada; daño de las explosiones que dura de más;
   cajas, puertas y depósitos que no estallan (los depósitos bloquean el fin de nivel); balas que atraviesan enemigos
   y rejillas; cajas sin animación de rotura y cajas que se rompen de un tiro; el arma que desaparece al apuntar y las
   trazadoras; las armas de los soldados que salen volando; ponerse de pie en los conductos y meterse en los techos;
   soldados que se atascan, que no usan las armas montadas o que se vuelven invencibles en la animación de montarlas.
   Di si alguno sale de un punto declarado.

## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {AUD}/v2/informes/V5.md (fuera del repositorio).

A. Tabla: n.º | punto de divergencias.md (línea) | commit | origen v1 | clase a-d | justificado sí/no | ✔ si
   comprobado en los dos lados. Al final, el recuento por clase.
B. Las de clase c y d, con: qué hace el original, qué hace el port, cómo se nota, arreglo, tamaño S/M/L y capa.
C. Síntomas que salen de una divergencia declarada.
D. Lo que no pudiste cubrir y por qué.

No arregles nada.
"""


def prompt(cod, nombre, sintomas, comun):
    ruta = f'{AUD}/v2/informes/{cod}.md'
    s = [f'# Auditoría v2 {cod}: {nombre}', '', CABECERA, '',
         'Tu sesión es de síntomas: da la causa raíz de cada uno de los de abajo, vistos jugando con db5403e.', '',
         '## Tus síntomas (vistos jugando)', '']
    for sid, texto, pista in sintomas:
        s.append(f'- **{sid}** {texto}')
        if pista:
            s.append(f'  Pistas: {pista}')
    s += ['', 'Pistas comunes: ' + comun, '', METODO, '', ENTREGA.format(ruta=ruta), '']
    return '\n'.join(s)


RESUMEN_SINTOMAS = """menús sin personajes animados; bordes de la pantalla ancha y nivel visible antes del jugador; pausa
que no cubre la pantalla; destello de la granada; daño de las explosiones que dura de más; cajas, puertas y depósitos
que no estallan (los depósitos bloquean el fin de nivel); balas que atraviesan enemigos y rejillas; cajas sin
animación de rotura y cajas que se rompen de un tiro; el arma que desaparece al apuntar y las trazadoras; las armas de
los soldados que salen volando; ponerse de pie en los conductos y meterse en los techos; soldados que se atascan, que
no usan las armas montadas o que se vuelven invencibles en la animación de montarlas"""

COBERTURA = [
    ('C1', 'Jugador, armas, proyectiles y colisión', 'M01, M02', ''),
    ('C2', 'Enemigos, IA y animación', 'M03, M04', ''),
    ('C3', 'Guiones, escena, objetos, efectos, sonido y HUD', 'M05, M06', ''),
    ('C4', 'Cámara, dibujo, bucle y transversales', 'M07, M13',
     'Además, entre tus fn tocadas hay algunas que solo citan funciones NA (`modulo_asignado` = NA): confirma que esas '
     'funciones siguen sin aplicar al port o di que hay que sacarlas de NA. Tuyos son también los transversales de v1 '
     'de M07 y M13 (tiempo e interpolación, azar, punto fijo, orden de actualización, orden de dibujo, cámara y arma): '
     'comprueba que los arreglos de v1 los dejaron bien.'),
    ('C5', 'LEVEL2P: jugador y partida', 'M08, M09',
     'Ojo: las fn del port que citan funciones con el mismo nombre en LEVEL y LEVEL2P (Player_*, etc.) se asignaron '
     'a C1. Aquí revisa además, en cada función de LEVEL2P, que el código común del port hace lo que hace la versión '
     '2P, y las ramas LEVEL2P de `inventario_HEAD/ramas_level2p.csv` que tocaron los arreglos.'),
    ('C6', 'Shell: base, menús y pantallas', 'M10, M11, M12',
     'Son muchas funciones y casi la mitad están «sin equivalente», sobre todo en menús. Agrúpalas por pantalla cuando '
     'el veredicto sea el mismo, pero da una fila por función.'),
]


def leer_csv(p):
    import csv
    with open(p, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh))


def prompt_cobertura(cod, nombre, modulos, extra):
    cob = f'{AUD}/v2/cobertura'
    fun = leer_csv(f'{cob}/{cod}_funciones.csv')
    toc = leer_csv(f'{cob}/{cod}_port_tocadas.csv')
    ltoc = sum(int(r['lineas']) for r in toc)
    por_archivo = {}
    for r in fun:
        por_archivo.setdefault(r['archivo'], []).append(r)
    lista = '\n'.join(f'  - {a} ({len(rs)} fn)' for a, rs in por_archivo.items())
    ruta = f'{AUD}/v2/informes/{cod}.md'
    informes_v1 = ', '.join(f'{AUD}/informes/{m.strip()}.md' for m in modulos.split(','))
    return f"""# Auditoría v2 {cod}: cobertura de {nombre}

{CABECERA}

Tu sesión es de cobertura: comprueba que en tu zona no hay funciones sin considerar, mal escritas ni que falten.

## Tu alcance

1. Funciones del decomp de los módulos v1 {modulos}: {len(fun)} filas en {cob}/{cod}_funciones.csv (columnas: id,
   archivo, línea, fin, líneas, función, tipo, config, módulo, estado mecánico en HEAD, motivo, provisional,
   equivalente_port, candidatos_port). Por archivo:
{lista}
2. Funciones del port tocadas desde 27c43e0 que citan esos módulos: {len(toc)} fn, {ltoc} líneas, en
   {cob}/{cod}_port_tocadas.csv (columnas: id, crate, archivo, línea, fin, líneas, líneas_cambiadas, fn, citas,
   módulo asignado). Son el código que escribieron las sesiones de arreglos y que nadie más ha revisado.
3. Informes de v1 de tus módulos: {informes_v1}.
{('' + chr(10) + extra + chr(10)) if extra else ''}
## Método obligatorio

1. Inventario del decomp: una fila por función del CSV, en su orden, con su estado actual (igual, difiere, falta, no
   aplica o divergencia declarada) y su equivalente (archivo:línea, fn).
   - Si v1 la dio por «difiere» o «falta», comprueba que el arreglo está y es correcto, leyendo los dos lados.
   - Si el estado mecánico es «por confirmar» o «sin equivalente», busca por tema (constantes, banderas, mensajes,
     órdenes) antes de decir «falta».
   - Si está declarada, comprueba que docs/divergencias.md lo dice y que el port hace lo que dice.
2. Fn del port tocadas: lee entera cada una y lo que cita del decomp, y compáralos: constantes, orden de las
   operaciones, ramas, casos límite, unidades (16.16, 4.12, pasos frente a fotogramas), azar y efectos sobre otros
   objetos. Veredicto: correcta, mal escrita (con la prueba: archivo:línea en los dos lados) o dudosa (qué falta para
   decidir).
3. No consideradas: equivalentes en el port que existen pero no citan su función del decomp; funciones del decomp que
   el port reparte o duplica en varios sitios; llamadas del original que el port se salta.
4. Cuando una duda se pueda resolver ejecutando, hazlo: una prueba, una traza, una captura o una grabación.
5. Crúzalo con los síntomas vistos jugando, que diagnostican V1-V7 (no los diagnostiques tú, pero di si algo de tu
   zona los explica): {RESUMEN_SINTOMAS}.

## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {ruta} (fuera del repositorio).

A. Inventario del decomp: id | función | equivalente (archivo:línea, fn) o «sin equivalente» | estado | n.º de
   diferencias. Al final, el recuento comprobado: filas = {len(fun)} y cuántas de cada estado.
B. Fn del port tocadas: id | fn | qué cita | veredicto | n.º de diferencias. Al final, el recuento: filas = {len(toc)}
   y cuántas correctas, mal escritas y dudosas.
C. Diferencias: n.º | función | qué hace el original (archivo:línea) | qué hace el port (archivo:línea) | cómo se nota
   jugando | tamaño S/M/L | capa («sim» si cambia la simulación: cambian las trazas de grabaciones/; «dibujo»;
   «app/shell») | ✔ si lo comprobaste leyendo los dos lados.
D. Funciones que faltan, con el efecto que tiene en el juego que falten.
E. Arreglos de más a menos visible, con ✔ en lo comprobado y la relación con los síntomas si la hay.
F. Lo que no pudiste cubrir y por qué.

No arregles nada.
"""


def prompt_inverso():
    cob = f'{AUD}/v2/cobertura'
    toc = leer_csv(f'{cob}/C7_port_tocadas.csv')
    ltoc = sum(int(r['lineas']) for r in toc)
    por_crate = {}
    for r in toc:
        por_crate[r['crate']] = por_crate.get(r['crate'], 0) + 1
    crates = ', '.join(f'{k} {v}' for k, v in sorted(por_crate.items(), key=lambda kv: -kv[1]))
    ruta = f'{AUD}/v2/informes/C7.md'
    return f"""# Auditoría v2 C7: cobertura inversa del código nuevo

{CABECERA}

Tu sesión es de cobertura en sentido inverso: el código que escribieron las sesiones de arreglos y que no cita ninguna
función del decomp.

## Tu alcance

Las fn del port (no pruebas) tocadas desde 27c43e0 que no citan ninguna función del decomp: {len(toc)} fn, {ltoc}
líneas, en {cob}/C7_port_tocadas.csv (columnas: id, crate, archivo, línea, fin, líneas, líneas_cambiadas, fn, citas,
módulo asignado). Por crate: {crates}. Los informes v1 del sentido inverso son {AUD}/informes/M14.md, M15.md y M16.md.

## Método obligatorio

1. Una fila por fn del CSV, en su orden, con una clase:
   a) auxiliar de algo que sí está en el original (di de qué función del decomp, archivo:línea);
   b) infraestructura sin equivalente posible (plataforma, red, disco, formatos, herramientas, serialización);
   c) divergencia declarada en docs/divergencias.md (cita el punto);
   d) comportamiento que el original no tiene o hace distinto y que no está declarado.
2. Las de clase a y d: lee la fn entera y lo que corresponda en el decomp (búscalo por tema: constantes, banderas,
   nombres de los comentarios del archivo) y compáralos. Veredicto: correcta, mal escrita o dudosa.
3. Las que deberían citar una función del decomp y no lo hacen: dilo, porque eso las deja fuera del mapa y de las
   auditorías.
4. Crúzalo con los síntomas vistos jugando, que diagnostican V1-V7 (no los diagnostiques tú, pero di si algo de tu
   zona los explica): {RESUMEN_SINTOMAS}.

## Entrega

Escribe el informe entero en tu respuesta final y guárdalo también en {ruta} (fuera del repositorio).

A. Inventario: id | fn | clase | función del decomp o punto de divergencias.md | veredicto. Al final, el recuento
   comprobado: filas = {len(toc)}, cuántas de cada clase y cuántas correctas, mal escritas y dudosas.
B. Diferencias, sobre todo de las clases a y d: n.º | fn del port (archivo:línea) | qué hace | qué haría el original
   (archivo:línea) o «nada» | cómo se nota | tamaño S/M/L | capa | ✔ si lo comprobaste en los dos lados.
C. Arreglos de más a menos visible. Propón también divergencias que habría que declarar y citas que habría que añadir.
D. Lo que no pudiste cubrir y por qué.

No arregles nada.
"""


os.makedirs(OUT, exist_ok=True)
for cod, nombre, sintomas, comun in SESIONES:
    open(os.path.join(OUT, cod + '.md'), 'w', encoding='utf-8').write(prompt(cod, nombre, sintomas, comun))
open(os.path.join(OUT, 'V5.md'), 'w', encoding='utf-8').write(V5)
for cod, nombre, modulos, extra in COBERTURA:
    open(os.path.join(OUT, cod + '.md'), 'w', encoding='utf-8').write(prompt_cobertura(cod, nombre, modulos, extra))
open(os.path.join(OUT, 'C7.md'), 'w', encoding='utf-8').write(prompt_inverso())
print('\n'.join(sorted(os.listdir(OUT))))
