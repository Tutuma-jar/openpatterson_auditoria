# Mutaciones de T8R (2.ª vuelta) sobre 6661073, en worktrees/T8R_mut. Una línea por mutación en mut2/resumen.txt.
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T8R_mut'
BASE = '6661073'
D8 = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
C = 'crates/sim/src/camara.rs'
J = 'crates/sim/src/jugador.rs'
E = 'crates/sim/src/escenario.rs'
L = 'crates/render/src/cielo.rs'
T8 = ['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't8_m07', '--no-fail-fast']
DA = ['cargo', 'test', '--release', '-p', 'game', '--test', 'disco', '--', 'la_camara_de_la_muerte']
SH = ['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't8_m07', '--', 'camera_shake']
M = [
 ('r01', 'E1 al revés: A3 otra vez (desplazamientos de Camera_ResetOffsets al morir)',
  [(C, 'let [ojo, mira, lado] = desplazamientos_al_morir(j.ojo);', 'let [ojo, mira, lado] = desplazamientos_iniciales();')], [T8, DA]),
 ('q01', 'A6: la cámara de la muerte no tiembla',
  [(C, '        self.temblar(sacudida);\n        self.mover(esc, modelo);', '        let _ = sacudida;\n        self.mover(esc, modelo);')], [T8]),
 ('q02', 'A7: posa también sin animación (anim < 0)',
  [(C, '        if self.anim.pose.anim >= 0 {\n            self.posada', '        if self.anim.pose.anim >= -1 {\n            self.posada')], [T8]),
 ('q03', 'A7: Jugador al revivir no guarda la pose posada (jugador.rs)',
  [(J, '            pose_camara: self.camara.as_ref().map_or(self.pose_camara, |c| c.posada),\n', '')], [T8, DA]),
 ('q05', 'E1: la mirada no se mueve con el ojo',
  [(C, '    m[1] = m[1].wrapping_add(ojo.wrapping_sub(OJO_INICIAL) << 16);\n', '')], [T8, DA]),
 ('q06', 'E1: el punto de al lado también a la altura del ojo',
  [(C, '    [o, m, l]\n}', '    [o, m, [l[0], o[1], l[2]]]\n}')], [T8, DA]),
 ('q07', 'A9: IR1 sin la escala de la vista',
  [(L, '            2.0 * camera.escala * p.dot(derecha),', '            2.0 * p.dot(derecha),')], [T8]),
 ('q08', 'Moon_Draw: el corte de abajo 20 píxeles más arriba',
  [(L, '            && (-1024.0 - 120.0..1024.0 - 120.0).contains(&py);', '            && (-1024.0 - 120.0..1024.0 - 140.0).contains(&py);')], [T8]),
 ('q09', 'Camera_PoseModel: el fotograma 0 toma el 1',
  [(E, '            .get(usize::try_from(fotograma).ok()?)', '            .get(usize::try_from(fotograma.max(1)).ok()?)')], [T8]),
 ('q10', 'A2: matriz_previa con el temblor restado',
  [(C, '                [p[0], p[1] + j.ojo + i32::from(j.temblor), p[2]],', '                [p[0], p[1] + j.ojo - i32::from(j.temblor), p[2]],')], [T8]),
 ('q11', 'A6 en Jugador: la amplitud aunque no queden pasos',
  [(J, '            let amplitud = self.amplitud();', '            let amplitud = self.sacudida;')], [T8, DA]),
  ('q12', 'A6 en Jugador: la cámara de la muerte recibe amplitud 0',
  [(J, '            let amplitud = self.amplitud();', '            let amplitud = 0;')], [T8, DA, ['cargo', 'test', '--release', '-p', 'game', '--test', 'disco', '--', 'grabaciones_de_regresion']]),
]
solo = set(sys.argv[1:])
os.makedirs(os.path.join(D8, 'mut2'), exist_ok=True)
res = open(os.path.join(D8, 'mut2', 'resumen.txt'), 'a', encoding='utf-8')
for mid, desc, cambios, ordenes in M:
    if solo and mid not in solo:
        continue
    subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', BASE, '-q'], check=True)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8', newline='').read()
        crlf = '\r\n' in s
        a2, b2 = (a.replace('\n', '\r\n'), b.replace('\n', '\r\n')) if crlf else (a, b)
        assert s.count(a2) == 1, (mid, f, s.count(a2))
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    salida = []
    log = open(os.path.join(D8, 'mut2', mid + '.log'), 'w', encoding='utf-8')
    for o in ordenes:
        r = subprocess.run(o, cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        log.write(' '.join(o) + '\n' + r.stdout + r.stderr + '\n')
        fallan = [l.split()[1] for l in r.stdout.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        salida.append(f"{o[6]}: rc {r.returncode}, fallan {fallan}")
    res.write(f"{mid} | {desc} | {' ; '.join(salida)}\n"); res.flush()
    print(mid, salida, flush=True)
subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', BASE, '-q'], check=True)
