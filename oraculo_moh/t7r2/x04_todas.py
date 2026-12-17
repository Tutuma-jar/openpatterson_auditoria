import os, subprocess
W = r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\worktrees\T7R'
D = r'C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
ENV = dict(os.environ, CARGO_TARGET_DIR=r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target_revision')
f = os.path.join(W, 'crates/sim/src/jugador.rs')
a = '            if self.fundido > 0 {\n                self.fundido = self.fundido.saturating_add(1);'
b = a.replace('saturating_add(1)', 'saturating_add(2)')
src = open(f, encoding='utf-8', newline='').read()
if '\r\n' in src: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
assert src.count(a) == 1
open(f, 'w', encoding='utf-8', newline='').write(src.replace(a, b))
try:
    r = subprocess.run(['cargo', 'run', '--release', '-p', 'replay', '--', 'todas', D, 'grabaciones'], cwd=W, env=ENV,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    open(r'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t7r2\mut\x04_todas.log', 'w', encoding='utf-8').write(r.stdout + r.stderr)
finally:
    open(f, 'w', encoding='utf-8', newline='').write(src)
