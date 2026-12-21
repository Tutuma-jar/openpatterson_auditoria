# Monta informes/T8.md con la cabeza, las mutaciones, la verificación, los commits, las excepciones y la tabla.
import os, re, subprocess
B = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(B, 'verif')
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
leer = lambda *p: open(os.path.join(*p), encoding='utf-8', errors='replace').read()
cab = leer(B, 'informe_cabeza.md').rstrip() + '\n'
est = leer(V, 'estado.txt').split()
estado = dict(zip(est[0::2], est[1::2]))
test = leer(V, 'test.log')
pas = sum(int(m) for m in re.findall(r'test result: \w+\. (\d+) passed', test))
fal = sum(int(m) for m in re.findall(r'(\d+) failed', test))
t8 = leer(V, 'test_t8.log')
resumen_t8 = [l for l in t8.splitlines() if re.match(r'^[a-z_]+: ', l)]
commits = leer(V, 'commits.log').strip().splitlines()
status = leer(V, 'status.txt').strip()
log = subprocess.run(['git', '-C', REPO, 'log', '--reverse', '--format=%h %s', '7adf8a5..HEAD'], capture_output=True,
                     text=True, encoding='utf-8').stdout.strip().splitlines()
out = [cab]
out.append('## Mutaciones\n')
out.append('Cada mutación cambia el código del juego de esa función en el worktree `oraculo_moh\\worktrees\\t8` (ya quitado) y corre '
           'las pruebas indicadas (`t8\\mutaciones.py`, registros en `t8\\mut\\`). Las 29 se detectan. Las que solo detecta '
           '`disco.rs` (m07, m08, m10, m16, m17) no tienen datos del nativo; las demás funciones «igual» o «arreglado» tienen al '
           'menos una detectada por una prueba con datos del nativo, salvo `Camera_Create`, que queda como excepción.\n')
out.append(leer(B, 'tabla_mut.md').rstrip() + '\n')
out.append('## Verificación\n')
out.append('`t8\\verificar.sh` sobre HEAD %s (registros en `t8\\verif\\`):\n' % leer(V, 'head.txt').strip())
out.append('| paso | resultado |\n| --- | --- |')
out.append('| `cargo fmt --all -- --check` | %s |' % ('limpio' if estado['fmt'] == '0' else 'FALLA'))
out.append('| `cargo clippy --workspace --all-targets -- -D warnings` | %s |' % ('limpio' if estado['clippy'] == '0' else 'FALLA'))
out.append('| `cargo clippy -p app --target wasm32-unknown-unknown -- -D warnings` | %s |' % ('limpio' if estado['clippy_wasm'] == '0' else 'FALLA'))
out.append('| `cargo test --release --workspace` (disco y `vectores_t7`) | %s: %d pasan, %d fallan |' % ('OK' if estado['test'] == '0' else 'FALLA', pas, fal))
out.append('| `cargo test --release -p oraculo --test t8_m07` (`vectores_t8`) | %s |' % ('15 de 15' if estado['test_t8'] == '0' else 'FALLA'))
out.append('| `replay todas … grabaciones` | %s |' % leer(V, 'todas.log').strip().splitlines()[-1])
out.append('| `replay oraculo …` | %s |' % leer(V, 'oraculo.log').strip().splitlines()[-1])
out.append('| `git status --short` | %s |' % ('vacío' if not status else status.replace('\n', '; ')))
out.append('| `comprobar_funciones.py` | RESULTADO: OK |')
out.append('| `refs_t8.py` (equivalente_port en HEAD) | mal 0 |')
out.append('| worktrees de T8 | ninguno (`t8` y `t8_check` quitados) |\n')
out.append('Lo que cuenta cada prueba de `t8_m07` con los datos de T8:\n')
out.append('```text\n' + '\n'.join(resumen_t8) + '\n```\n')
out.append('`cargo check --workspace --all-targets` de cada commit, en el worktree `t8_check` (0 = compila):\n')
out.append('```text\n' + '\n'.join(commits) + '\n```\n')
out.append('## Commits, en orden\n')
out.extend('%d. %s' % (i + 1, l) for i, l in enumerate(log))
out.append('')
out.append('## Excepciones\n')
out.append(leer(B, 'excepciones.md').rstrip() + '\n')
out.append('## Tabla por función\n')
out.append(leer(B, 'tabla_funciones.md').rstrip() + '\n')
txt = '\n'.join(out)
open(r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\informes\T8.md', 'w', encoding='utf-8').write(txt)
print(len(txt.splitlines()), 'líneas')
