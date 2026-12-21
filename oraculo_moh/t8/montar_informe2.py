# Monta el informes/T8.md de la segunda ronda: la cabeza (informe_cabeza2.md), las mutaciones (mut2/resumen.txt), la
# verificación (verif2/), los commits, las excepciones y la tabla (tablas2.py).
import os, re, subprocess
B = os.path.dirname(os.path.abspath(__file__))
V = os.path.join(B, 'verif2')
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
leer = lambda *p: open(os.path.join(*p), encoding='utf-8', errors='replace').read()
est = leer(V, 'estado.txt').split()
estado = dict(zip(est[0::2], est[1::2]))
test = leer(V, 'test.log')
pas = sum(int(m) for m in re.findall(r'test result: \w+\. (\d+) passed', test))
fal = sum(int(m) for m in re.findall(r'(\d+) failed', test))
t8 = leer(V, 'test_t8.log')
resumen_t8 = [l for l in t8.splitlines() if re.match(r'^[a-z_]+: ', l)]
n_t8 = sum(int(m) for m in re.findall(r'test result: ok\. (\d+) passed', t8))
status = leer(V, 'status.txt').strip()
mios = [l for l in leer(V, 'worktrees.txt').splitlines() if re.search(r'worktrees[\\/]t8', l)]
log = subprocess.run(['git', '-C', REPO, 'log', '--reverse', '--format=%h %s', '2378322..HEAD'], capture_output=True,
                     text=True, encoding='utf-8').stdout.strip().splitlines()

# Las mutaciones: la última corrida de cada id.
muts = {}
for l in leer(B, 'mut2', 'resumen.txt').splitlines():
    if l.startswith('=='):
        continue
    mid, fn, desc, res = [x.strip() for x in l.split(' | ', 3)]
    muts[mid] = (fn, desc, res)
# El cambio de cada una, de la lista de mut2.py.
src = leer(B, 'mut2.py')
ns = {}
exec(src[src.index("C = 'crates"):src.index('solo = ')], ns)
cambio = {}
for mid, fn, desc, cambios, ordenes in ns['M']:
    trozos = []
    for f, a, b in cambios:
        ca = lambda x: ' ↵ '.join(l.strip() for l in x.strip().split('\n'))[:160].replace('|', '\\|')
        trozos.append('`%s`: `%s` → `%s`' % (os.path.basename(f), ca(a), ca(b) if b.strip() else '(nada)'))
    cambio[mid] = (desc.replace('|', '\\|') + ': ' if desc else '') + '; '.join(trozos)
fallan = lambda r: any('fallan' in x for x in r.split(' ; '))
det = sum(1 for v in muts.values() if fallan(v[2]))
nativo = sum(1 for v in muts.values() if 't8_m07: fallan' in v[2])

out = [leer(B, 'informe_cabeza2.md').rstrip() + '\n']
out.append('## Mutaciones\n')
out.append(('Cada mutación cambia el juego en el worktree `oraculo_moh\\worktrees\\t8_mut` (sobre 6661073, ya quitado) y corre '
            '`t8_m07` entero con `vectores_t8` y, si se indica, `disco::la_camara_de_la_muerte*` (guion `t8\\mut2.py`, registros '
            'en `t8\\mut2\\`). Las r son las de T8R, puestas sobre el código nuevo; las n, las de los arreglos de esta ronda; las '
            'm, las de la primera ronda (m07 es ahora n10, m10 es ahora r01). Detectadas %d de %d; %d por `t8_m07`, con datos del '
            'nativo.\n') % (det, len(muts), nativo))
out.append('Las que `t8_m07` no detecta:\n'
           '- **n04** (la vida nueva no guarda la pose posada): la detecta solo `disco`. `camera_update_muerte` parte de la cámara de '
           'la muerte anterior de la prueba, no de `vida_nueva`, porque el port no llega en sincronía a una segunda muerte '
           '(la excepción de `Camera_Create`).\n'
           '- **n06** (`Obj_StopOnHit` sin rapidez 0), sin detectar: en las 209 llamadas del nativo la cámara llega con `speed` 0.\n'
           '- **n08** y **n09** (`moon_mesh` sin el límite de `IR2` o de la división), sin detectar: ninguna llamada de los datos depende solo '
           'de eso.\n'
           '- **m16** y **m17** (`Camera_Create`): las detecta solo `disco`, por lo mismo que n04.\n')
out.append('| id | función | cambio | resultado |\n| --- | --- | --- | --- |')
orden = sorted(muts, key=lambda k: ('rnm'.index(k[0]), k))
for k in orden:
    fn, desc, res = muts[k]
    out.append('| %s | %s | %s | %s |' % (k, fn, cambio[k], res.replace('|', '\\|')))
out.append('')
out.append('## Verificación\n')
out.append('`t8\\verificar2.sh` sobre HEAD %s (registros en `t8\\verif2\\`):\n' % leer(V, 'head.txt').strip())
ok = lambda k, si='limpio': si if estado.get(k) == '0' else 'FALLA'
out.append('| paso | resultado |\n| --- | --- |')
out.append('| `cargo fmt --all -- --check` | %s |' % ok('fmt'))
out.append('| `cargo clippy --workspace --all-targets -- -D warnings` | %s |' % ok('clippy'))
out.append('| `cargo clippy -p app --target wasm32-unknown-unknown -- -D warnings` | %s |' % ok('clippy_wasm'))
out.append('| `cargo test --release --workspace --no-fail-fast` (disco y `vectores_t7`) | %s: %d pasan, %d fallan |' % (ok('test', 'OK'), pas, fal))
out.append('| `cargo test --release -p oraculo --test t8_m07` (`vectores_t8`) | %s |' % ('%d de %d' % (n_t8, n_t8) if estado.get('test_t8') == '0' else 'FALLA'))
out.append('| `replay todas … grabaciones` | %s |' % leer(V, 'todas.log').strip().splitlines()[-1])
out.append('| `replay oraculo …` | %s |' % leer(V, 'oraculo.log').strip().splitlines()[-1])
out.append('| `git status --short` | %s |' % ('vacío' if not status else status.replace('\n', '; ')))
out.append('| `tools/nativo` desde 7adf8a5 | %s |' % ('sin cambios' if not leer(V, 'nativo.txt').strip() else 'CAMBIA'))
out.append('| `comprobar_funciones.py` | RESULTADO: OK |')
out.append('| `refs_t8.py` (equivalente_port en HEAD) | mal 0 |')
out.append('| worktrees de T8 | %s |\n' % ('ninguno (`t8_mut`, `t8_commit` y `t8_viejos` quitados)' if not mios else '; '.join(mios)))
out.append('Lo que cuenta cada prueba de `t8_m07` con los datos de T8:\n')
out.append('```text\n' + '\n'.join(resumen_t8) + '\n```\n')
out.append('## Commits de esta ronda, en orden\n')
out.extend('%d. %s' % (i + 1, l) for i, l in enumerate(log))
out.append('')
out.append('Los de la primera ronda, en `informes\\T8_1.md` («Commits, en orden»).\n')
out.append('## Excepciones\n')
out.append(leer(B, 'excepciones2.md').rstrip() + '\n')
out.append('## Tabla por función\n')
out.append(leer(B, 'tabla_funciones2.md').rstrip() + '\n')
txt = '\n'.join(out)
open(r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision\informes\T8.md', 'w', encoding='utf-8').write(txt)
print(len(txt.splitlines()), 'líneas;', det, 'de', len(muts), 'detectadas')
