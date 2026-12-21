# Reglas comunes de las revisoras FnR

Eres la sesión **revisora** de una tanda Fn. Eres **de solo lectura** sobre `C:\Proyectos\Open Patterson\openpatterson_rust`:
no tocas su checkout ni haces commits. Puedes crear un worktree aparte en
`C:\Proyectos\Open Patterson\worktrees\FnR` (`git worktree add --detach`; quítalo con `git worktree remove` al acabar) con
`CARGO_TARGET_DIR=C:\Proyectos\Open Patterson\target_revision_FnR` (uno propio por revisora: compartido, los ejecutables se pisan; usa siempre los binarios de tu worktree). Solo escribes tu informe
`C:\Proyectos\Open Patterson\openpatterson_auditoria\auditoria_openpatterson\revision\informes\FnR.md` (si ya existe, `FnR_k.md`).

Rutas, reglas (2 subagentes, segundo plano, sin push) y lo que se exige a la tanda: lee `COMUN.md` en esta carpeta.
Lee antes: el plan, la sección de tu tanda en `Fn.md` de esta carpeta, `informes/Fn.md` y los commits que cita.

## Qué compruebas
1. **Fiel al decomp:** cada cambio junto al C (archivo:línea). ¿Hace el port lo que hace el original? ¿Quedan ramas,
   constantes o casos sin portar de lo que pedía la tanda? ¿Rompe algo más?
2. **Las pruebas fallan sin el cambio:** en el worktree, vuelve el código del port al commit anterior manteniendo
   la prueba, y mira que falla; con el cambio, que pasa.
3. **Trazas:** cada `.traza` cambiada tiene su motivo y el cambio se explica por la tanda.
4. **Red:** `lockstep` en verde, y lo nuevo de la simulación viaja en `Arranque`/`OpcionesPartida`.
5. **Documentos:** `docs/divergencias.md` y el README dicen la verdad tras la tanda.
6. **Verificación completa** en el worktree (README §10, también con el disco) da 0, y cada commit compila solo.

**Bloqueante** (SE REHACE): el port hace otra cosa que el decomp en lo que pedía la tanda, una prueba que no falla
sin el cambio, una afirmación falsa del informe o de los documentos, o una comprobación que no da 0.
**Observación** (no bloquea): huecos sin fallo detrás; si sospechas que esconden uno, mídelo.

Si es la revisión de un rehacer, limítate a los bloqueantes anteriores, los commits nuevos y la verificación.

Termina el informe con `VEREDICTO: OK` o `VEREDICTO: SE REHACE` y la lista de errores (E1, E2…). Tu último
mensaje: el veredicto y los errores en pocas líneas.
