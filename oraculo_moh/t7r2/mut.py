# Mutaciones de T7R (2.ª revisión) sobre d6abaf8, en el worktree T7R_check. Cada una: t7_m06 y, si se pide, las pruebas de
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
 # E1, E2, E3 y E5: las de la 1.ª revisión
 ('r01', 'Text_AddFading', 'crates/sim/src/recogible.rs', 'j.aviso = Some(Aviso { clase, pasos: 0 });', 'j.aviso = Some(Aviso { clase, pasos: 1 });', [T7]),
 ('r02', 'Burst_Spawn (largo_estelas)', E, '        _ => 0x1000,\n    }\n}', '        _ => 0x1100,\n    }\n}', [T7]),
 ('r17', 'Smoke_SetPos (llamada del juego)', P, 'if !humo.paso(p.pos, &mut self.rand) {', 'if !humo.paso(p.pos + p.vel, &mut self.rand) {', [T7]),
 ('r13i', 'HitIndicator_Show (vuelta a la resta tras pasar a enteros)', P, '(p[k].0.wrapping_sub(q[k].0) >> 16) as i16', '((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)', [T7, TODAS]),
 # E4: chispas
 ('c1', 'Sparks_Create (base)', C, 'pos[0].wrapping_add(((n & 0xF) - 8) << 16),', 'pos[0].wrapping_add(((n & 0xF) - 7) << 16),', [T7]),
 ('c2', 'Sparks_Create (RotMatrix)', C, 'sim::gte::aplicar_giro(&sim::gte::rot_xyz(giro), dir)', 'sim::gte::aplicar_giro(&sim::gte::rot_yxz(giro), dir)', [T7]),
 ('c3', 'Sparks_Update (color)', C, 'c.color = c.color.map(|k| k >> 1);', 'c.color = c.color.map(|k| k >> 2);', [T7]),
 ('c4', 'Sparks_Spawn (sin VectorNormalSS)', E, 'pub fn direccion_rafaga(normal: [i32; 3], largo: i32) -> [i32; 3] {\n    let n = sim::trig::vector_normal(normal.map(|c| i32::from(c as i16))).0;', 'pub fn direccion_rafaga(normal: [i32; 3], largo: i32) -> [i32; 3] {\n    let n = normal.map(|c| i32::from(c as i16) << 7);', [T7]),
 ('x01', 'Sparks_Update/Create (orden en Efectos::paso)', EF, '        avanzar_chispas(&mut self.chispas);\n        for &(punto, normal) in &mundo.impactos {\n            let pos = punto.map(|c| i32::from(c) << 16);\n            self.chispas\n                .push(crear_chispas(pos, normal, &mut self.azar));\n        }', '        for &(punto, normal) in &mundo.impactos {\n            let pos = punto.map(|c| i32::from(c) << 16);\n            self.chispas\n                .push(crear_chispas(pos, normal, &mut self.azar));\n        }\n        avanzar_chispas(&mut self.chispas);', [T7, APP]),
 ('x02', 'Sparks_Spawn (sitio en Efectos::paso)', EF, 'let pos = punto.map(|c| i32::from(c) << 16);', 'let pos = punto.map(|c| (i32::from(c) + 1) << 16);', [T7, APP]),
 # E4: fundidos
 ('f1', 'ScreenFade_Create (LEVEL2P deshecho en al_empezar)', F, '        if jugadores > 1 {\n            Self::default()', '        if jugadores > 99 {\n            Self::default()', [T7]),
 ('x03', 'ScreenFade_Create (LEVEL2P deshecho en la llamada)', L, 'fundido::FundidoVida::al_empezar(mundo.jugadores.len())', 'fundido::FundidoVida::nuevo()', [T7, APP]),
 ('f2', 'ScreenFade_Update (color)', F, 'self.vivo().then_some(0xFF)', 'self.vivo().then_some(0xFE)', [T7]),
 ('x04', 'ScreenFade_Create (muerte: cuándo empieza)', J, '            } else if self.fundido == 0 {\n                self.fundido = 1;\n            }\n            if self.fundido > 0 {\n                self.fundido = self.fundido.saturating_add(1);', '            } else if self.fundido == 0 {\n                self.fundido = 1;\n            }\n            if self.fundido > 0 {\n                self.fundido = self.fundido.saturating_add(2);', [T7]),
 # muestra (semilla 20261217): DelayedSound_Create y Burst_Update
 ('s1', 'DelayedSound_Create (tope)', SS, 'if self.casquillos.len() >= 5 {', 'if self.casquillos.len() >= 6 {', [T7]),
 ('s1b', 'DelayedSound_Create (tono)', SS, 'self.casquillos.push((pasos, pos, tono));', 'self.casquillos.push((pasos, pos, tono + 1));', [T7]),
 ('s2', 'Burst_Update (se borra)', E, 'self.rafagas.retain(|r| r.vida > 0);', 'self.rafagas.retain(|r| r.vida > 1);', [T7]),
 ('d1', 'DelayedSound_Update (tono, r16)', SS, '.tono(tono, 0x199B)', '.tono(tono + 1, 0x199B)', [T7]),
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
