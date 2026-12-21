# T7R: cada arreglo de T7 deshecho en el código del juego sobre 4420653 (con las pruebas de HEAD), en el worktree
# T7R_check: la prueba del arreglo tiene que fallar.
import os, subprocess
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T7R_check'
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'antes')
os.makedirs(O, exist_ok=True)
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
E = 'crates/app/src/estallidos.rs'; P = 'crates/sim/src/proyectil.rs'; S = 'crates/app/src/sonido.rs'
M = [
 ('a1', '2167477 daño 25 pasos', [(P, 'const FUEGO: u8 = ((0x40_0000 - 0x5_0000 + 0x14_0000 - 1) / 0x14_0000 + 5 + 1) as u8;', 'const FUEGO: u8 = 25;')], ['explosion_dano_y_temblor']),
 ('a1b', '2167477 temblor al crear', [(P, '            if ex.edad == 1 {\n                let pos = ex.pos;\n                self.sacudir_cerca(pos);\n            }', ''),
                                    (P, '            autor: None,\n        });\n    }\n\n    /// La explosión que acaba de crear', '            autor: None,\n        });\n        self.sacudir_cerca(pos);\n    }\n\n    /// La explosión que acaba de crear')], ['explosion_dano_y_temblor']),
 ('a2', '28689db estelas al crear', [(E, '            e.rafaga = Some((n.normal, largo_estelas(n.dispersion)));', '            let r = self.crear_rafaga(centro, n.normal, largo_estelas(n.dispersion));\n            self.rafagas.push(r);')], ['explosion_luz_y_estelas']),
 ('a3', 'c8476ff sin tope 2P', [(E, 'if dos_jugadores && self.restos.len() >= RESTOS_2P {', 'if false && self.restos.len() >= RESTOS_2P {')], ['debris_crear']),
 ('a5', 'c0c863f estelas en f32', [(E, '                let a = sim::gte::aplicar_giro(&sim::gte::rot_xyz(giro), dir);\n                let a = gpf12(s, a);',
   '                let gf = giro.map(|g| g as f32 * std::f32::consts::TAU / 4096.0);\n                let mm = Mat3::from_euler(EulerRot::XYZ, gf[0], gf[1], gf[2]);\n                let a = (mm * Vec3::from(dir.map(f32::from)) * (s as f32 / 4096.0)).to_array().map(|c| c as i32);')], ['burst_create']),
 ('a6', '044ba6c ejes unitarios en f32', [(S, '    let d = std::array::from_fn(|k| pos[k].wrapping_sub(oyente[k]) as i16);\n    sim::gte::aplicar_giro(m, d)',
   '    let d: [f32; 3] = std::array::from_fn(|k| pos[k].wrapping_sub(oyente[k]) as f32);\n    std::array::from_fn(|i| {\n        let r = m[i].map(|c| c as f32);\n        let l = (r[0] * r[0] + r[1] * r[1] + r[2] * r[2]).sqrt();\n        ((d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) / l) as i32\n    })')], ['sound_to_listener', 'sound_calc_volume']),
]
res = open(os.path.join(O, 'resumen.txt'), 'w', encoding='utf-8')
for mid, fn, cambios, pruebas in M:
    orig = {}
    ok = True
    for f, a, b in cambios:
        path = os.path.join(W, f)
        src = orig.setdefault(path, open(path, encoding='utf-8', newline='').read())
        cur = open(path, encoding='utf-8', newline='').read()
        if '\r\n' in cur:
            a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
        if cur.count(a) != 1:
            res.write(f'{mid} {fn}: patrón {cur.count(a)} veces, no aplicada\n'); ok = False; break
        open(path, 'w', encoding='utf-8', newline='').write(cur.replace(a, b))
    if ok:
        r = subprocess.run(['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't7_m06', '--'] + pruebas,
                           cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
        out = r.stdout + r.stderr
        open(os.path.join(O, mid + '.log'), 'w', encoding='utf-8').write(out)
        fallan = [l.split()[1] for l in out.splitlines() if l.startswith('test ') and l.endswith('FAILED')]
        comp = 'error[' in out and not fallan
        res.write(f'{mid} {fn}: {"NO COMPILA" if comp else ("falla: " + ", ".join(fallan) if fallan else "PASA (no falla)")}\n')
    res.flush()
    for path, src in orig.items():
        open(path, 'w', encoding='utf-8', newline='').write(src)
res.write('FIN\n')
