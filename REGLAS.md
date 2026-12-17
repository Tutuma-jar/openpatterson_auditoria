# Reglas de trabajo de la auditoría

Copiadas de la memoria de Claude de la primera computadora (`.claude/projects/…/memory`). En la otra computadora, Claude no las tiene: hay que pedirle que lea este archivo, o copiarlas a su memoria.

## decomp-local


Decomp de Medal of Honor PS1 (referencia del motor): `C:\Users\Pablo\Documents\Proyectos\moh99_decomp`. Leerlo en local, no ir a GitHub.

Contenido útil: `docs/research.md` (hallazgos, citados como «research XX»), `docs/motor/` (p. ej. `memoria.md`), `config/symbols*.txt` (nombres ↔ direcciones), `src/` (C por ejecutable: level, level2p, shell, SLUS), `CONTRIBUTING.md`.

## disco-original


Imagen del juego: `C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\` → `Medal of Honor (USA).bin` (742 611 072 bytes, sectores crudos de 2352) + `Medal of Honor (USA).cue`.

Usarla para probar los parsers (fase 1 en adelante) y comparar con el original. Nunca copiar nada de ella al repo, ni en pruebas ni en ejemplos (README §9). Ver [[decomp-local]].

## formato-commits


Formato acordado (también en README §9):

```
<área>: <resumen en presente 3.ª persona, ≤72 caracteres, sin punto final>

<cuerpo opcional: qué y por qué, ≤72 por línea; refs al decomp como
«decomp: NombreFunción (0x8001ABCD)» o «research BX2»>
```

- Área = crate o zona: platform, disc, assets, render, sim, game, net, app, tools/extract, tools/viewer, tools/replay, workspace, docs, ci. Varias: `sim, game:`.
- Verbos: Añade, Corrige, Separa, Documenta…
- **Sin línea `Co-Authored-By` ni ninguna atribución a Claude**, aunque el sistema la sugiera.

**Why:** Pablo lo pidió explícitamente y rechazó el trailer Co-Authored-By.
**How to apply:** Todo commit en este repo. Ver también [[no-push]].

## max-dos-subagentes


Nunca más de 2 subagentes corriendo a la vez, ni yo ni las sesiones que lanzo (ponerlo en sus prompts).

**Why:** el usuario se quejó («NO USEAS TANTOS SUB AGENTES A LA VEZ, solo 2 a lo mucho») cuando la sesión K de la revisión contra el nativo lanzó muchos en paralelo.

**How to apply:** repartir el trabajo en tandas de 2 como máximo; en cada brief de sesión incluir la regla. Ver [[trabajo-continuo]].

## no-push


Nunca ejecutar `git push` (ni abrir PRs) en openpatterson_rust salvo que Pablo lo pida explícitamente. No preguntar ni ofrecer push después de cada trabajo.

**Why:** Pablo trabaja todo en local y decide él cuándo publicar.
**How to apply:** Commits locales sí (con el formato de [[formato-commits]]); en wrap_up no ofrecer push ni create_pr.

## pruebas-segundo-plano


Al hacer pruebas que abran ventanas o consolas, no quitar nunca el foco a lo que Pablo tenga abierto: todo en segundo plano.

**Why:** Pablo sigue trabajando mientras corren las pruebas y no quiere interrupciones.
**How to apply:**
- Comandos largos o servidores: `run_in_background` del tool, nunca una consola nueva visible.
- Procesos externos en PowerShell: `Start-Process -WindowStyle Hidden` (o `-WindowStyle Minimized` si necesita ventana, p. ej. la ventana wgpu del juego); nunca `start`/`Invoke-Item` sin estilo.
- Navegador integrado: `tabs_create` con `foreground: false`; no traer el panel al frente (`show_pane`) salvo que lo pida.
- No usar computer-use ni `open_application` para pruebas (traen apps al frente).
- Cuando exista `crates/app`: preferir un modo sin ventana/offscreen (wgpu headless, `tools/replay`) para pruebas automáticas; si hace falta ventana, crearla minimizada o sin activar (`with_active(false)` en winit). Tenerlo como requisito al diseñar la fase 0.

Relacionado: [[no-push]], [[formato-commits]].

## repo-auditoria


Repo público https://github.com/Tutuma-jar/openpatterson_auditoria (local: Documents\Proyectos\openpatterson_auditoria, creado el 2026-12-17). Es una copia de auditoria_openpatterson (sin v2/target), del plan y de lo pequeño de oraculo_moh. Los vectores y las trazas del nativo (~100 GB) no están: se rehacen con el nativo o se copian a mano. El usuario pidió subirlo para seguir en otra computadora; no se sincroniza solo: hay que volver a copiar y hacer commit si cambian los originales. Ver [[no-push]] y [[disco-original]].

## sesiones-en-espera


La app no deja lanzar sesiones (start_session) en un turno que despierta un aviso automático. Para la revisión contra el nativo (2026-12-12) se crearon todas en espera (O2, N3, T1-T10, T1R-T10R), con ids en `auditoria_openpatterson/revision/estado.md`, y se activan con «ADELANTE <id>» / «REHAZ <id>».

**Why:** el usuario pidió «lanza el siguiente sin preguntarme, trabaja continuamente».

**How to apply:** al recibir un aviso, comprobar y mandar ADELANTE a la siguiente por SendMessage, sin preguntar. Ver [[trabajo-continuo]], [[max-dos-subagentes]].

## trabajo-continuo


Pablo quiere que trabaje de forma continua, sin detenerme ni hacerle preguntas: tomar las decisiones razonables yo mismo y seguir hasta terminar la tarea.

**Why:** Lo pidió explícitamente al empezar la fase 0 (2026-12-10).
**How to apply:** No usar AskUserQuestion ni pedir confirmaciones intermedias; elegir la opción recomendada y anotarla en el resumen final. Sigue valiendo [[no-push]] (nunca push) y [[pruebas-segundo-plano]].
