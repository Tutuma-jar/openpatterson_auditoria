# Mutaciones de T8: cada una cambia el código del juego en el worktree worktrees/t8 (sobre HEAD de openpatterson_rust)
# y corre las pruebas que la deben detectar. Sale mut/<id>.log y una línea por mutación en mut/resumen.txt.
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t8'
T8 = os.path.dirname(os.path.abspath(__file__))
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t8w',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
C = 'crates/sim/src/camara.rs'
J = 'crates/sim/src/jugador.rs'
R = 'crates/render/src/cielo.rs'
O = ('oraculo', 't8_m07')
D = ('game', 'disco')
M = [
 ('m01', 'Camera_BuildMatrix', [(C, 'up.map(|c| s16((c * 5 / 8) << 1)),', 'up.map(|c| s16((c * 5 >> 3) << 1)),')], O, ['camera_build_matrix']),
 ('m02', 'Camera_BuildMatrix', [(C, '    let r = exterior12(up, dn);', '    let r = crate::trig::vector_normal(exterior12(up, dn)).0;')], O, ['camera_build_matrix']),
 ('m03', 'Camera_BuildMatrix', [('crates/app/src/lib.rs', '        escala: vista.escala(),', '        escala: 1.0,')], O, ['camara_de_la_muerte', 'moon_draw']),
 ('m04', 'Camera_StepOffsets', [(C, 'off[k] = off[k].wrapping_add(meta[k].wrapping_sub(off[k]) >> DESPLAZAMIENTO);', 'off[k] = off[k].wrapping_add(meta[k].wrapping_sub(off[k]) >> (DESPLAZAMIENTO - 1));')], O, ['camera_step_offsets']),
 ('m05', 'Camera_Follow', [(C, '        ojo[1] = (suelo_y >> 16) - OJO_MIN;', '        ojo[1] = (suelo_y >> 16) - OJO_MIN + 1;')], O, ['camera_vista_animada']),
 ('m06', 'Camera_UpdateLookAt', [(C, '        let w = girar(m, v.map(|c| (c >> 16) as i16));', '        let w = girar(m, v.map(|c| ((c >> 16) + 1) as i16));')], O, ['camera_vista_animada']),
 ('m07', 'Camera_Update', [(J, '                if self.muerte > 1 {', '                if self.muerte >= 1 {')], D, ['la_camara_de_la_muerte']),
 ('m08', 'Camera_Update', [(C, '                rot_yxz(j.rot_camara.map(|r| r >> 16)),', '                rot_yxz([0; 3]),')], D, ['la_camara_de_la_muerte']),
 ('m09', 'Camera_ResetOffsets', [(C, '    const MIRA: i32 = -0xEE;', '    const MIRA: i32 = -0xEF;')], O, ['camera_reset_offsets']),
 ('m10', 'Camera_ResetOffsets', [(C, '        let [ojo, mira, lado] = desplazamientos_iniciales();', '        let [mut ojo, mira, lado] = desplazamientos_iniciales();\n        ojo[1] = j.ojo << 16;')], D, ['la_camara_de_la_muerte_agachado']),
 ('m11', 'Camera_FromAnim', [(C, '        j.punto(modelo.puntos[1]).map(|c| c << 16),', '        j.punto(modelo.puntos[0]).map(|c| c << 16),')], O, ['camera_from_anim']),
 ('m12', 'Camera_PoseModel', [('crates/game/src/escenario.rs', '                            pos: p,', '                            pos: p.map(|c| c + 1),')], O, ['camera_from_anim']),
 ('m13', 'Camera_Shake', [('crates/sim/src/proyectil.rs', 'pub const SACUDIDA: (i16, u8) = (0x14, 0xA);', 'pub const SACUDIDA: (i16, u8) = (0x15, 0xA);')], O, ['camera_shake']),
 ('m14', 'Camera_Update', [(J, '            self.sacudida = -(self.sacudida >> 1);', '            self.sacudida = -(self.sacudida / 2);')], O, ['camera_shake']),
 ('m15', 'Camera_Init', [('crates/app/src/lib.rs', '    if view_dist <= 0 { 0x1194 } else { view_dist }', '    if view_dist <= 0 { 0x1194 } else { view_dist + 1 }')], O, ['camera_init']),
 ('m16', 'Camera_Create', [('crates/game/src/partida.rs', '            .map(|c| Box::new(c.anim.clone()))\n            .or_else(|| k.camara_lista.clone());', '            .and(None);')], D, ['la_camara_de_la_muerte']),
 ('m17', 'Camera_Create', [('crates/game/src/partida.rs', 'map_or(k.rot_camara, |c| c.rot);', 'map_or(k.rot_camara, |_| [0; 3]);')], D, ['la_camara_de_la_muerte']),
 ('m18', 'Stars_Init', [('crates/sim/src/cielo.rs', 'let alto = (rand.rand() * 0x5FFF) >> 15;', 'let alto = (rand.rand() * 0x5FFE) >> 15;')], O, ['stars_init']),
 ('m19', 'Sky_FillGradient', [(R, '        4 => shr(diff, 2),', '        4 => shr(diff, 3),')], O, ['sky_fill_gradient']),
 ('m20', 'Sky_FillGradient', [(R, '    let y = (v + 1) >> 5;', '    let y = (v + 2) >> 5;')], O, ['sky_fill_gradient']),
 ('m21', 'Sky_FillGradientAlt', [(R, '                self.nivel = self.nivel.saturating_sub(0x10);', '                self.nivel = self.nivel.saturating_sub(0x11);')], O, ['sky_fill_gradient_alt']),
 ('m22', 'Moon_Draw', [(R, '            && (-1024.0 - 120.0..=1023.0 - 120.0).contains(&py);', '            && py.abs() < 1024.0 - 120.0;')], O, ['moon_draw']),
 ('m23', 'Moon_InitPrims', [(R, '    let d = (i32::from(z) << 5) / 200;', '    let d = (i32::from(z) << 6) / 200;')], O, ['moon_draw']),
 ('m24', 'ObjDef_InitFromTSP', [('crates/assets/src/tsp.rs', '(h(0)? as i16, h(1)? as i16, h(2)? as i16, h(3)? as i16)', '(h(0)? as i16, h(1)? as i16, h(3)? as i16, h(2)? as i16)')], O, ['objdef_init_from_tsp']),
 ('m25', 'Compartment_LoadNow', [('crates/game/src/nivel.rs', '    for n in 1..=scene.num_files.max(0) {', '    for n in (1..=scene.num_files.max(0)).rev() {')], O, ['objdef_init_from_tsp']),
 ('m26', 'Flash_Init', [('crates/game/src/escenario.rs', '                fogonazo_pos: w.flash_pos,', '                fogonazo_pos: [w.flash_pos[0], w.flash_pos[2], w.flash_pos[1]],')], O, ['flash_init']),
 ('m27', 'Flash_Init', [('crates/game/src/escenario.rs', '                fogonazo_hueso: w.flash_joint,', '                fogonazo_hueso: w.tip_joint as u16,')], O, ['flash_init']),
 ('m28', 'Decal_InitPrim', [('crates/app/src/efectos.rs', 'const MARCA_LADO: [u8; 2] = [7 << 2, 0x1F];', 'const MARCA_LADO: [u8; 2] = [7 << 2, 0x20];')], O, ['decal_init_prim']),
 ('m29', 'Decal_InitPrim', [('crates/app/src/efectos.rs', 'const MARCA_GRIS: u8 = 0x50;', 'const MARCA_GRIS: u8 = 0x60;')], O, ['decal_init_prim']),
]
solo = set(sys.argv[1:])
os.makedirs(os.path.join(T8, 'mut'), exist_ok=True)
res = open(os.path.join(T8, 'mut', 'resumen.txt'), 'a', encoding='utf-8')
head = subprocess.run(['git', '-C', REPO, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
for mid, fun, cambios, (pq, prueba), filtros in M:
    if solo and mid not in solo:
        continue
    subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', head, '-q'], check=True)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8', newline='').read()
        a2 = a if a in s else a.replace('\n', '\r\n')
        b2 = b if a in s else b.replace('\n', '\r\n')
        assert s.count(a2) == 1, (mid, f, s.count(a2))
        open(p, 'w', encoding='utf-8', newline='').write(s.replace(a2, b2))
    r = subprocess.run(['cargo', 'test', '--release', '-p', pq, '--test', prueba, '--'] + filtros,
                       cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = r.stdout + r.stderr
    open(os.path.join(T8, 'mut', mid + '.log'), 'w', encoding='utf-8').write(out)
    compila = 'error[' not in out
    panico = [l for l in out.splitlines() if 'panicked at' in l or l.strip().startswith('assertion') or 'failed:' in l]
    estado = 'detectada' if (r.returncode != 0 and compila) else ('NO COMPILA' if not compila else 'NO DETECTADA')
    linea = '%s %s (%s) %s: %s' % (mid, fun, head, estado, ' / '.join(panico[:2])[:300])
    print(linea, flush=True)
    res.write(linea + '\n'); res.flush()
subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', head, '-q'], check=True)
