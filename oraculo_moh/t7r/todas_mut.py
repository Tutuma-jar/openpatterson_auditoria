import os, subprocess
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T7R'
O = os.path.dirname(os.path.abspath(__file__))
D = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
ENV = dict(os.environ, CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision')
P = 'crates/sim/src/proyectil.rs'
M = [('r13', P, '((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)', '(p[k].0.wrapping_sub(q[k].0) >> 16) as i16'),
     ('r17', P, 'if !humo.paso(p.pos, &mut self.rand) {', 'if !humo.paso(p.pos + p.vel, &mut self.rand) {')]
for mid, f, a, b in M:
    path = os.path.join(W, f); src = open(path, encoding='utf-8', newline='').read()
    assert src.count(a) == 1
    open(path, 'w', encoding='utf-8', newline='').write(src.replace(a, b))
    r = subprocess.run(['cargo', 'run', '--release', '-p', 'replay', '--', 'todas', D, 'grabaciones'], cwd=W, env=ENV,
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    open(os.path.join(O, 'mut', mid + '_todas.log'), 'w', encoding='utf-8').write(r.stdout + r.stderr)
    open(path, 'w', encoding='utf-8', newline='').write(src)
