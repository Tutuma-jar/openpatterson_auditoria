# Mutaciones de T7R sobre 4420653 en el worktree T7R: corre todas las pruebas de t7_m06 con cada una.
import os, subprocess
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\T7R'
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut')
os.makedirs(O, exist_ok=True)
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
E = 'crates/app/src/estallidos.rs'; P = 'crates/sim/src/proyectil.rs'; S = 'crates/app/src/sonido.rs'
M = [
 ('r01', 'Text_AddFading', 'crates/sim/src/recogible.rs', 'j.aviso = Some(Aviso { clase, pasos: 0 });', 'j.aviso = Some(Aviso { clase, pasos: 1 });'),
 ('r02', 'Burst_Spawn (escala)', E, '        _ => 0x1000,\n    }\n}', '        _ => 0x1100,\n    }\n}'),
 ('r03', 'Explosion_Create (luz)', E, 'const LUZ_EXPLOSION: ([u8; 3], i16) = ([0x50, 0x28, 0xA], 0x96);', 'const LUZ_EXPLOSION: ([u8; 3], i16) = ([0x50, 0x28, 0xB], 0x96);'),
 ('r04', 'Sound_CalcVolume', S, 'if x >= 0 { (menos, mas) } else { (mas, menos) }', 'if x >= 0 { (mas, menos) } else { (menos, mas) }'),
 ('r05', 'Sound_ToListener', S, 'pos[k].wrapping_sub(oyente[k]) as i16', 'pos[k].wrapping_sub(oyente[k]).wrapping_add(1) as i16'),
 ('r06', 'Explosion_Update (temblor)', P, '                let k = (3000 - d) >> 4;', '                let k = (3000 - d) >> 3;'),
 ('r07', 'Explosion_Update (luz)', E, 'l.radio = l.radio.wrapping_add(0xAF);', 'l.radio = l.radio.wrapping_add(0xB0);'),
 ('r08', 'Text_Update', 'crates/sim/src/guion.rs', 't.pasos = t.pasos.saturating_sub(1);', 't.pasos = t.pasos.saturating_sub(2);'),
 ('r09', 'Smoke_Update', P, 'let rapidez = ((5 + rand.hasta(0x19)) << 16) >> 12;', 'let rapidez = ((6 + rand.hasta(0x19)) << 16) >> 12;'),
 ('r10', 'Explosion_UpdateParts', E, 'let r = ((self.rand() * 4) >> 15) + 12;', 'let r = ((self.rand() * 4) >> 15) + 13;'),
 ('r11', 'Burst_Update', E, 'Rafaga { estelas, vida: 3 }', 'Rafaga { estelas, vida: 4 }'),
 ('r12', 'Text_RemoveAt (aviso)', 'crates/sim/src/jugador.rs', 'a.pasos >= crate::recogible::PASOS_AVISO', 'a.pasos > crate::recogible::PASOS_AVISO'),
 ('r13', 'HitIndicator_Show (resta del C)', P, '((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)', '(p[k].0.wrapping_sub(q[k].0) >> 16) as i16'),
 ('r14', 'Explosion_Create (clase)', E, '0x3C => (4, 4, 0x1_0000),', '0x3C => (4, 4, 0x1_0001),'),
 ('r15', 'Debris_Create (2P)', E, 'if dos_jugadores && self.restos.len() >= RESTOS_2P', 'if dos_jugadores && self.restos.len() > RESTOS_2P'),
 ('r16', 'DelayedSound_Update (tono)', 'crates/sim/src/sonido.rs', '.tono(tono, 0x199B)', '.tono(tono + 1, 0x199B)'),
 ('r17', 'Smoke_SetPos (llamada del juego)', P, 'if !humo.paso(p.pos, &mut self.rand) {', 'if !humo.paso(p.pos + p.vel, &mut self.rand) {'),
]
res = open(os.path.join(O, 'resumen.txt'), 'w', encoding='utf-8')
for mid, fn, f, a, b in M:
    path = os.path.join(W, f)
    src = open(path, encoding='utf-8', newline='').read()
    if '\r\n' in src:
        a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    n = src.count(a)
    if n != 1:
        res.write(f'{mid} {fn}: patrón {n} veces, no aplicada\n'); res.flush(); continue
    open(path, 'w', encoding='utf-8', newline='').write(src.replace(a, b))
    r = subprocess.run(['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't7_m06', '--', '--test-threads', '4'],
                       cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = r.stdout + r.stderr
    open(os.path.join(O, mid + '.log'), 'w', encoding='utf-8').write(out)
    fallan = [l.split()[1] for l in out.splitlines() if l.startswith('test ') and l.endswith('FAILED')]
    comp = 'error[' in out and not fallan
    res.write(f'{mid} {fn}: {"NO COMPILA" if comp else ("detectada: " + ", ".join(fallan) if fallan else "NO DETECTADA")}\n'); res.flush()
    open(path, 'w', encoding='utf-8', newline='').write(src)
res.write('FIN\n')
