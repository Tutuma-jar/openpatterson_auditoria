# Mutaciones de la segunda ronda de T8 (REHAZ T8): las de T8R (oraculo_moh/t8r/mut.py) puestas sobre el código nuevo, las de
# la primera ronda (mutaciones.py) y las de los arreglos nuevos. Cada una cambia el juego en worktrees/t8_mut (sobre el
# commit BASE) y corre t8_m07 entero (vectores_t8) y, si se pide, disco. Salida: mut2/<id>.log y mut2/resumen.txt.
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t8_mut'
T8 = os.path.dirname(os.path.abspath(__file__))
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
BASE = sys.argv[1]
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t8w',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
C = 'crates/sim/src/camara.rs'
J = 'crates/sim/src/jugador.rs'
R = 'crates/render/src/cielo.rs'
E = 'crates/sim/src/escenario.rs'
GE = 'crates/game/src/escenario.rs'
P = 'crates/game/src/partida.rs'
A = 'crates/app/src/lib.rs'
F = 'crates/app/src/efectos.rs'
T = ['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't8_m07']
D = ['cargo', 'test', '--release', '-p', 'game', '--test', 'disco', '--', 'la_camara_de_la_muerte']
M = [
 # T8R
 ('r01', 'Camera_ResetOffsets', 'A3 otra vez (E1 al revés): la cámara de la muerte con los desplazamientos de Camera_ResetOffsets',
  [(C, 'desplazamientos_al_morir(j.ojo);', 'desplazamientos_iniciales();')], [T, D]),
 ('r02', 'Camera_Update', 'primer paso con la matriz propia (sin matriz_previa)',
  [(C, 'self.matriz_previa.take().unwrap_or_else(', 'self.matriz_previa.take().filter(|_| false).unwrap_or_else(')], [T]),
 ('r03', 'Camera_Update', 'matriz_previa sin la altura del ojo ni el temblor',
  [(C, '[p[0], p[1] + j.ojo + i32::from(j.temblor), p[2]],', '[p[0], p[1], p[2]],')], [T]),
 ('r05', 'Camera_PoseModel', 'la articulación del fotograma siguiente',
  [(E, '.get(usize::try_from(fotograma).ok()?)', '.get(usize::try_from(fotograma + 1).ok()?)')], [T]),
 ('r06', 'Camera_FromAnim', 'las metas después de avanzar la animación',
  [(C, '        if let Some(j) = self.posada.and_then(|(a, f)| modelo.junta(a, f)) {\n            [self.meta_ojo, self.meta_mira, self.meta_lado] = metas(modelo, j);\n        }\n        self.anim.disparadores',
       '        self.anim.disparadores'),
   (C, '        self.mov = env.mov;\n        self.vel = env.vel;',
       '        if let Some(j) = self.posada.and_then(|(a, f)| modelo.junta(a, f)) {\n            [self.meta_ojo, self.meta_mira, self.meta_lado] = metas(modelo, j);\n        }\n        self.mov = env.mov;\n        self.vel = env.vel;')], [T]),
 ('r08', 'Camera_UpdateLookAt', 'el punto de al lado con lookOff',
  [(C, '[ojo, al_mundo(offs[1]), al_mundo(offs[2])]', '[ojo, al_mundo(offs[1]), al_mundo(offs[1])]')], [T]),
 ('r09', 'Stars_Init', 'el ángulo con >> 4',
  [('crates/sim/src/cielo.rs', 'let a = ((rand.rand() >> 3) & 0xFFFF) as i32;', 'let a = ((rand.rand() >> 4) & 0xFFFF) as i32;')], [T]),
 ('r10', 'Camera_StepOffsets', 'en CamaraMuerte::paso la mirada va a la meta del lado',
  [(C, 'acercar(&mut self.mira, self.meta_mira);', 'acercar(&mut self.mira, self.meta_lado);')], [T]),
 ('r11', 'Moon_Draw', 'la luna se dibuja aunque la GTE se salga (|| en vez de &&)',
  [(R, '(cabe && dentro).then_some', '(cabe || dentro).then_some')], [T]),
 ('r12', 'Moon_Draw', 'el corte de la pantalla a 4096 en x',
  [(R, 'let dentro = (-1024.0 - 256.0..1024.0 - 256.0)', 'let dentro = (-4096.0 - 256.0..4096.0 - 256.0)')], [T]),
 # Arreglos nuevos
 ('n01', 'Camera_Update', 'A6 al revés: la sacudida después de moverse',
  [(C, '        self.temblar(sacudida);\n        self.mover(esc, modelo);', '        self.mover(esc, modelo);\n        self.temblar(sacudida);')], [T]),
 ('n02', 'Camera_FromAnim', 'A7 al revés: las metas de la pose del animador (sin la posada que sigue)',
  [(C, 'self.posada.and_then(|(a, f)| modelo.junta(a, f))', 'modelo.junta_en(&self.anim)')], [T]),
 ('n03', 'Camera_Create', 'A7: la pose posada no pasa de una muerte a la siguiente',
  [(C, 'posada: j.pose_camara,', 'posada: None,')], [T]),
 ('n04', 'Camera_Create', 'A7: la vida nueva no guarda la pose posada',
  [(P, '        j.pose_camara = k.camara.as_ref().map_or(k.pose_camara, |c| c.posada);\n', '')], [T, D]),
 ('n05', 'Camera_Update', 'A8 al revés: la cámara de la muerte choca con la altura de pie',
  [(C, '            self.altura,\n        );', '            crate::jugador::ALTURA,\n        );')], [T]),
 ('n06', 'Obj_StopOnHit', 'al posarse no se para',
  [(C, '                    self.rapidez = 0;\n                    self.anim.estado |= ST_TOPA;', '                    self.anim.estado |= ST_TOPA;')], [T]),
 ('n07', 'Moon_Draw', 'sin el límite de IR1',
  [(R, 'i16.contains(&ir1) && ', '')], [T]),
 ('n08', 'Moon_Draw', 'sin el límite de IR2',
  [(R, 'i16.contains(&ir2) && ', '')], [T]),
 ('n09', 'Moon_Draw', 'sin el límite de la división (SZ > H/2)',
  [(R, '(201.0..65536.0).contains(&sz)', '(1.0..65536.0).contains(&sz)')], [T]),
 ('n10', 'Camera_Update', 'el primer paso animado en el mismo paso de Player_Die',
  [(J, '                if self.muerte > 1 {', '                if self.muerte >= 1 {')], [T, D]),
 # Primera ronda
 ('m01', 'Camera_BuildMatrix', '', [(C, 'up.map(|c| s16((c * 5 / 8) << 1)),', 'up.map(|c| s16((c * 5 >> 3) << 1)),')], [T]),
 ('m02', 'Camera_BuildMatrix', '', [(C, '    let r = exterior12(up, dn);', '    let r = crate::trig::vector_normal(exterior12(up, dn)).0;')], [T]),
 ('m03', 'Camera_BuildMatrix', '', [(A, '        escala: vista.escala(),', '        escala: 1.0,')], [T]),
 ('m04', 'Camera_StepOffsets', '', [(C, '>> DESPLAZAMIENTO);', '>> (DESPLAZAMIENTO - 1));')], [T]),
 ('m05', 'Camera_Follow', '', [(C, '        ojo[1] = (suelo_y >> 16) - OJO_MIN;', '        ojo[1] = (suelo_y >> 16) - OJO_MIN + 1;')], [T]),
 ('m06', 'Camera_UpdateLookAt', '', [(C, 'let w = girar(m, v.map(|c| (c >> 16) as i16));', 'let w = girar(m, v.map(|c| ((c >> 16) + 1) as i16));')], [T]),
 ('m08', 'Camera_Update', '', [(C, '                rot_yxz(j.rot_camara.map(|r| r >> 16)),', '                rot_yxz([0; 3]),')], [T, D]),
 ('m09', 'Camera_ResetOffsets', '', [(C, '    const MIRA: i32 = OJO_INICIAL + 2;', '    const MIRA: i32 = OJO_INICIAL + 3;')], [T]),
 ('m11', 'Camera_FromAnim', '', [(C, 'j.punto(modelo.puntos[1]).map(|c| c << 16),', 'j.punto(modelo.puntos[0]).map(|c| c << 16),')], [T]),
 ('m12', 'Camera_PoseModel', '', [(GE, '                            pos: p,', '                            pos: p.map(|c| c + 1),')], [T]),
 ('m13', 'Camera_Shake', '', [('crates/sim/src/proyectil.rs', 'pub const SACUDIDA: (i16, u8) = (0x14, 0xA);', 'pub const SACUDIDA: (i16, u8) = (0x15, 0xA);')], [T]),
 ('m14', 'Camera_Update', '', [(J, 'self.sacudida = -(self.sacudida >> 1);', 'self.sacudida = -(self.sacudida / 2);')], [T]),
 ('m15', 'Camera_Init', '', [(A, '    if view_dist <= 0 { 0x1194 } else { view_dist }', '    if view_dist <= 0 { 0x1194 } else { view_dist + 1 }')], [T]),
 ('m16', 'Camera_Create', '', [(P, '            .map(|c| Box::new(c.anim.clone()))', '            .and(None)')], [D]),
 ('m17', 'Camera_Create', '', [(P, 'map_or(k.rot_camara, |c| c.rot);', 'map_or(k.rot_camara, |_| [0; 3]);')], [D]),
 ('m18', 'Stars_Init', '', [('crates/sim/src/cielo.rs', 'let alto = (rand.rand() * 0x5FFF) >> 15;', 'let alto = (rand.rand() * 0x5FFE) >> 15;')], [T]),
 ('m19', 'Sky_FillGradient', '', [(R, '        4 => shr(diff, 2),', '        4 => shr(diff, 3),')], [T]),
 ('m20', 'Sky_FillGradient', '', [(R, '    let y = (v + 1) >> 5;', '    let y = (v + 2) >> 5;')], [T]),
 ('m21', 'Sky_FillGradientAlt', '', [(R, 'self.nivel = self.nivel.saturating_sub(0x10);', 'self.nivel = self.nivel.saturating_sub(0x11);')], [T]),
 ('m22', 'Moon_Draw', '', [(R, '            && (-1024.0 - 120.0..1024.0 - 120.0).contains(&py);', '            && py.abs() < 1024.0 - 120.0;')], [T]),
 ('m23', 'Moon_InitPrims', '', [(R, '    let d = (i32::from(z) << 5) / 200;', '    let d = (i32::from(z) << 6) / 200;')], [T]),
 ('m24', 'ObjDef_InitFromTSP', '', [('crates/assets/src/tsp.rs', '(h(0)? as i16, h(1)? as i16, h(2)? as i16, h(3)? as i16)', '(h(0)? as i16, h(1)? as i16, h(3)? as i16, h(2)? as i16)')], [T]),
 ('m25', 'Compartment_LoadNow', '', [('crates/game/src/nivel.rs', '    for n in 1..=scene.num_files.max(0) {', '    for n in (1..=scene.num_files.max(0)).rev() {')], [T]),
 ('m26', 'Flash_Init', '', [(GE, '                fogonazo_pos: w.flash_pos,', '                fogonazo_pos: [w.flash_pos[0], w.flash_pos[2], w.flash_pos[1]],')], [T]),
 ('m27', 'Flash_Init', '', [(GE, '                fogonazo_hueso: w.flash_joint,', '                fogonazo_hueso: w.tip_joint as u16,')], [T]),
 ('m28', 'Decal_InitPrim', '', [(F, 'const MARCA_LADO: [u8; 2] = [7 << 2, 0x1F];', 'const MARCA_LADO: [u8; 2] = [7 << 2, 0x20];')], [T]),
 ('m29', 'Decal_InitPrim', '', [(F, 'const MARCA_GRIS: u8 = 0x50;', 'const MARCA_GRIS: u8 = 0x60;')], [T]),
]
solo = set(sys.argv[2:])
os.makedirs(os.path.join(T8, 'mut2'), exist_ok=True)
subprocess.run(['git', '-C', REPO, 'worktree', 'remove', '--force', W], capture_output=True)
subprocess.run(['git', '-C', REPO, 'worktree', 'add', '--detach', W, BASE], check=True, capture_output=True)
res = open(os.path.join(T8, 'mut2', 'resumen.txt'), 'a', encoding='utf-8')
res.write('== base %s\n' % BASE)
for mid, fn, desc, cambios, ordenes in M:
    if solo and mid not in solo:
        continue
    subprocess.run(['git', '-C', W, 'checkout', '-f', '-q', '--detach', BASE], check=True)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8', newline='').read()
        crlf = '\r\n' in s
        a2, b2 = (a.replace('\n', '\r\n'), b.replace('\n', '\r\n')) if crlf else (a, b)
        assert s.count(a2) == 1, (mid, f, s.count(a2))
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    salida = []
    log = open(os.path.join(T8, 'mut2', mid + '.log'), 'w', encoding='utf-8')
    for o in ordenes:
        r = subprocess.run(o, cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        log.write(' '.join(o) + '\n' + r.stdout + r.stderr + '\n')
        fallan = [l.split()[1] for l in r.stdout.splitlines() if l.startswith('test ') and l.rstrip().endswith('FAILED')]
        no_compila = 'error[' in r.stderr or 'error: could not compile' in r.stderr
        salida.append('%s: %s' % (o[6], 'NO COMPILA' if no_compila else ('fallan ' + ', '.join(fallan) if fallan else 'pasa')))
    res.write('%s | %s | %s | %s\n' % (mid, fn, desc, ' ; '.join(salida))); res.flush()
    print(mid, salida, flush=True)
subprocess.run(['git', '-C', W, 'checkout', '-f', '-q', '--detach', BASE], check=True)
subprocess.run(['git', '-C', REPO, 'worktree', 'remove', '--force', W], check=True)
subprocess.run(['git', '-C', REPO, 'worktree', 'prune'], check=True)
