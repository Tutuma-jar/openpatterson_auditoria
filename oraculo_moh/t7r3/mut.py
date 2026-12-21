# Mutaciones de T7R (3.ª revisión) sobre 7adf8a5, en el worktree T7R_check. Cada una: t7_m06 y, si se pide, las pruebas de
# app (lib) y replay todas.
import os, subprocess
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T7R_check'
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut')
D = r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7',
           OPENPATTERSON_DISC=D)
E = 'crates/app/src/estallidos.rs'; P = 'crates/sim/src/proyectil.rs'; C = 'crates/app/src/chispas.rs'
F = 'crates/app/src/fundido.rs'; EF = 'crates/app/src/efectos.rs'; L = 'crates/app/src/lib.rs'
J = 'crates/sim/src/jugador.rs'; SS = 'crates/sim/src/sonido.rs'
T7, APP, TODAS = 't7', 'app', 'todas'
M = [
 ('x04', 'ScreenFade_Update (contador de 2 en 2)', J, '    if f > 0 { f.saturating_add(1) } else { 0 }', '    if f > 0 { f.saturating_add(2) } else { 0 }', [T7]),
 ('p04', 'Player_UpdateDead (empieza siempre)', J, 'self.fundido = avanzar_fundido_muerte(self.fundido, empieza);', 'self.fundido = avanzar_fundido_muerte(self.fundido, true);', [T7, TODAS]),
 ('y1', 'ScreenFade_Update (espera)', J, 'const DIBUJA: u16 = 2 + 0x32;', 'const DIBUJA: u16 = 2 + 0x31;', [T7]),
 ('y2', 'ScreenFade_Update (color inicial)', J, '} else if fundido < PASOS_MUERTE {\n        Some(0)', '} else if fundido < PASOS_MUERTE {\n        Some(1)', [T7]),
 ('y3', 'ScreenFade_Update (se borra)', J, 'if fundido < DIBUJA || fundido >= fin_fundido_muerte(con_camara) {', 'if fundido < DIBUJA || fundido > fin_fundido_muerte(con_camara) {', [T7]),
 ('y4', 'ScreenFade_Create (valor al crearse)', J, 'let f = if fundido == 0 && empieza { 1 } else { fundido };', 'let f = if fundido == 0 && empieza { 2 } else { fundido };', [T7]),
 ('y5', 'ScreenFade_Update (color final, sin cámara)', J, '    } else {\n        Some(0xFF)\n    }', '    } else {\n        Some(0xFE)\n    }', [T7]),
]
def corre(args):
    r = subprocess.run(args, cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, r.stdout + r.stderr
res = open(os.path.join(O, 'resumen.txt'), 'w', encoding='utf-8')
for mid, fn, f, a, b, qué in M:
    path = os.path.join(W, f)
    src = open(path, encoding='utf-8', newline='').read()
    if '\r\n' in src:
        a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    n = src.count(a)
    if n != 1:
        res.write(f'{mid} {fn}: patrón {n} veces, no aplicada\n'); res.flush(); continue
    open(path, 'w', encoding='utf-8', newline='').write(src.replace(a, b))
    partes = []
    try:
        for q in qué:
            if q == T7:
                rc, out = corre(['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't7_m06', '--', '--test-threads', '4'])
            elif q == APP:
                rc, out = corre(['cargo', 'test', '--release', '-p', 'app', '--lib'])
            else:
                rc, out = corre(['cargo', 'run', '--release', '-p', 'replay', '--', 'todas', D, 'grabaciones'])
            open(os.path.join(O, f'{mid}_{q}.log'), 'w', encoding='utf-8').write(out)
            fallan = [l.split()[1] for l in out.splitlines() if l.startswith('test ') and l.endswith('FAILED')]
            if q == TODAS:
                partes.append(f'todas rc={rc}')
            elif 'error[' in out and not fallan:
                partes.append(f'{q}: NO COMPILA')
            else:
                partes.append(f'{q}: ' + (', '.join(fallan) if fallan else 'nada'))
    finally:
        open(path, 'w', encoding='utf-8', newline='').write(src)
    res.write(f'{mid} {fn}: ' + ' | '.join(partes) + '\n'); res.flush()
res.write('FIN\n')
