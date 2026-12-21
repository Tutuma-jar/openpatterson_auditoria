# Mutaciones de T8R sobre 2378322, en worktrees/T8R_mut. Una línea por mutación en mut/resumen.txt.
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T8R_mut'
D8 = os.path.dirname(os.path.abspath(__file__))
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
C = 'crates/sim/src/camara.rs'
E = 'crates/sim/src/escenario.rs'
T8 = ['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't8_m07']
DA = ['cargo', 'test', '--release', '-p', 'game', '--test', 'disco', '--', 'la_camara_de_la_muerte']
M = [
 ('r01', 'A3 al revés: el código de antes (ojo y mira con la altura del ojo, player.c:685-701)',
  [(C, '        let [ojo, mira, lado] = desplazamientos_iniciales();',
       '        let ojo = [0, j.ojo << 16, 0];\n        let mira = [0, ((ojo[1] >> 16) + 2) << 16, 0xC8 << 16];\n        let lado = [0xC8 << 16, -0xF0 << 16, 0];')], [T8, DA]),
 ('r02', 'A2: primer paso con la matriz propia (sin matriz_previa)',
  [(C, '        let (mt, t) = self.matriz_previa.take().unwrap_or_else(|| {',
       '        let (mt, t) = self.matriz_previa.take().filter(|_| false).unwrap_or_else(|| {')], [T8]),
 ('r03', 'A2: matriz_previa sin la altura del ojo ni el temblor',
  [(C, '                [p[0], p[1] + j.ojo + i32::from(j.temblor), p[2]],', '                [p[0], p[1], p[2]],')], [T8]),
 ('r05', 'Camera_PoseModel: la articulación del fotograma siguiente',
  [(E, '            .get(usize::try_from(a.pose.fotograma).ok()?)', '            .get(usize::try_from(a.pose.fotograma + 1).ok()?)')], [T8]),
 ('r06', 'Camera_FromAnim: las metas después de avanzar la animación',
  [(C, '        if let Some(j) = modelo.junta_en(&self.anim) {\n            [self.meta_ojo, self.meta_mira, self.meta_lado] = metas(modelo, j);\n        }\n        self.anim.disparadores(m, &mut env, rand);',
       '        self.anim.disparadores(m, &mut env, rand);'),
   (C, '        self.anim.peticion = 0;\n        self.mov = env.mov;',
       '        self.anim.peticion = 0;\n        if let Some(j) = modelo.junta_en(&self.anim) {\n            [self.meta_ojo, self.meta_mira, self.meta_lado] = metas(modelo, j);\n        }\n        self.mov = env.mov;')], [T8]),
 ('r08', 'Camera_UpdateLookAt: el punto de al lado con lookOff',
  [(C, '    [ojo, al_mundo(offs[1]), al_mundo(offs[2])]', '    [ojo, al_mundo(offs[1]), al_mundo(offs[1])]')], [T8]),
 ('r09', 'Stars_Init: el ángulo con >> 4',
  [('crates/sim/src/cielo.rs', 'let a = ((rand.rand() >> 3) & 0xFFFF) as i32;', 'let a = ((rand.rand() >> 4) & 0xFFFF) as i32;')], [T8]),
 ('r10', 'Camera_StepOffsets en CamaraMuerte::paso: la mirada va a la meta del lado',
  [(C, '        acercar(&mut self.mira, self.meta_mira);', '        acercar(&mut self.mira, self.meta_lado);')], [T8]),
 ('r11', 'Moon_Draw: sin el corte de la pantalla (la luna se dibuja aunque la GTE sature)',
  [('crates/render/src/cielo.rs', '        (hondo > 0.0 && dentro).then_some((sx, sy))', '        (hondo > 0.0 || dentro).then_some((sx, sy))')], [T8]),
 ('r12', 'Moon_Draw: el corte a 4096 en vez de 1024',
  [('crates/render/src/cielo.rs', '        let dentro = (-1024.0 - 256.0..=1023.0 - 256.0).contains(&px)', '        let dentro = (-4096.0 - 256.0..=4095.0 - 256.0).contains(&px)')], [T8]),
]
solo = set(sys.argv[1:])
res = open(os.path.join(D8, 'mut', 'resumen.txt'), 'a', encoding='utf-8')
for mid, desc, cambios, ordenes in M:
    if solo and mid not in solo:
        continue
    subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', '2378322', '-q'], check=True)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8', newline='').read()
        crlf = '\r\n' in s
        a2, b2 = (a.replace('\n', '\r\n'), b.replace('\n', '\r\n')) if crlf else (a, b)
        assert s.count(a2) == 1, (mid, f, s.count(a2))
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    salida = []
    log = open(os.path.join(D8, 'mut', mid + '.log'), 'w', encoding='utf-8')
    for o in ordenes:
        r = subprocess.run(o, cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        log.write(' '.join(o) + '\n' + r.stdout + r.stderr + '\n')
        fallan = [l.split()[1] for l in r.stdout.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        salida.append(f"{o[6] if len(o) > 6 else o}: rc {r.returncode}, fallan {fallan}")
    res.write(f"{mid} | {desc} | {' ; '.join(salida)}\n"); res.flush()
    print(mid, salida, flush=True)
subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', '2378322', '-q'], check=True)
