# Mutaciones de T7: cada una cambia el código del juego en el worktree t7_antes (sobre HEAD de openpatterson_rust) y
# corre las pruebas que la deben detectar. Sale mut/<id>.log y una línea por mutación en mut/resumen.txt.
import os, subprocess, sys
W = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t7b'
T7 = os.path.dirname(os.path.abspath(__file__))
REPO = r'C:\Proyectos\OpenPatterson\openpatterson_rust'
ENV = dict(os.environ,
           CARGO_TARGET_DIR=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t7w',
           ORACULO_VECTORES=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7',
           OPENPATTERSON_DISC=r'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue')
E = 'crates/app/src/estallidos.rs'
P = 'crates/sim/src/proyectil.rs'
S = 'crates/app/src/sonido.rs'
M = [
 ('m01', 'Debris_UpdateParts', [(E, 't.vel[1] += g.gravedad;', 't.vel[1] += g.gravedad * 2;')], ['debris_actualizar']),
 ('m02', 'Debris_Update', [(E, '''        let mut lista = std::mem::take(&mut self.restos);
        lista.retain_mut(|r| {''', '''        for &(pos, r) in restos {
            if let Some(r) = self.crear_restos([pos.x.0, pos.y.0, pos.z.0], r, dos_jugadores) {
                self.restos.push(r);
            }
        }
        let mut lista = std::mem::take(&mut self.restos);
        lista.retain_mut(|r| {'''), (E, '''        // Los nuevos, que empiezan a avanzar en el paso siguiente.
        for &(pos, r) in restos {''', '''        for &(pos, r) in &restos[..0] {''')], ['debris_empiezan_el_paso_siguiente', 'debris_se_borran', 'debris_actualizar']),
 ('m03', 'Debris_Update', [(E, '''                avanzar_restos(&mut r.trozos);
                sigue = true;''', '''                avanzar_restos(&mut r.trozos);
                sigue = r.trozos.vivo;''')], ['debris_se_borran']),
 ('m04', 'Debris_Create', [(E, 'pub const RESTOS_2P: usize = 5;', 'pub const RESTOS_2P: usize = 6;')], ['debris_crear']),
 ('m05', 'DelayedSound_Create', [('crates/sim/src/sonido.rs', '8 + (self.rand.rand() & 0xF) as u8', '8 + (self.rand.rand() & 0x7) as u8')], ['delayed_sound_create']),
 ('m06', 'DelayedSound_Update', [('crates/sim/src/sonido.rs', '.tono(tono, 0x199B)', '.tono(tono, 0x199C)')], ['delayed_sound_update']),
 ('m07', 'inl_DistAbs', [(P, '    a[2] + ((a[0] + a[1]) >> 2)', '    a[2] + ((a[0] + a[1]) >> 1)')], ['inl_dist_abs']),
 ('m08', 'Explosion_UpdateParts', [(E, 'p.brillo += p.crece;', 'p.brillo += p.crece + 1;')], ['explosion_actualizar_imagenes']),
 ('m09', 'Explosion_Update', [(P, '+ 5 + 1) as u8;', '+ 5 + 2) as u8;')], ['explosion_dano_y_temblor']),
 ('m10', 'Explosion_Update', [(P, '''            if ex.edad == 1 {
                let pos = ex.pos;''', '''            if ex.edad == 2 {
                let pos = ex.pos;''')], ['explosion_dano_y_temblor']),
 ('m11', 'inl_SetHitNormal', [(P, '    let x = (((crate::trig::rsin(ang) << 16) / 4096) * 0x28) >> 16;', '    let x = (((crate::trig::rsin(ang) << 16) / 4096) * 0x29) >> 16;')], ['inl_set_hit_normal']),
 ('m12', 'Explosion_Create', [(E, 'acc += self.rand() >> 15;', 'acc += 0;')], ['explosion_crear']),
 ('m13', 'HitIndicator_Show', [(P, 'Some(if x < 0 { 2 } else { 3 })', 'Some(if x < 0 { 3 } else { 2 })')], ['hit_indicator_show']),
 ('m14', 'Smoke_Init', [(P, '(vel.y.0 >> 16) - 0x19', '(vel.y.0 >> 16) - 0x18')], ['smoke_init']),
 ('m15', 'Smoke_Update', [(P, '            let n = crate::trig::vector_normal(v).0;', '            let n = unitario(v).map(i32::from);')], ['smoke_update']),
 ('m16', 'Smoke_Update', [(P, '            let x = base(pos.x, rand);', '            let x = base(pos.z, rand);')], ['smoke_update']),
 ('m17', 'Burst_Update', [(E, '''        for r in &mut self.rafagas {
            r.vida -= 1;
        }''', '''        for r in &mut self.rafagas {
            r.vida -= 2;
        }''')], ['explosion_luz_y_estelas']),
 ('m18', 'Burst_Create', [(E, 'let s = ((self.rand() & 0xFF) + 0x20) << 2;', 'let s = ((self.rand() & 0xFF) + 0x21) << 2;')], ['burst_create']),
 ('m19', 'Burst_Spawn', [(E, '    let n = sim::trig::vector_normal(normal.map(|c| i32::from(c as i16))).0;', '    let n = normal.map(|c| i32::from(c as i16) << 7);')], ['burst_spawn']),
 ('m20', 'SoundBank_TonePitch', [('crates/assets/src/vab.rs', '            .map_or(0x800, |t| {\n                notas', '            .map_or(0x801, |t| {\n                notas')], ['sound_bank_tone_pitch']),
 ('m21', 'Sound_DistVolume', [(S, '        _ => 6912,', '        _ => 6913,')], ['sound_dist_volume']),
 ('m22', 'Sound_ToListener', [(S, 'u.map(|c| (c * 5 / 8) << 1)', 'u.map(|c| (c * 6 / 8) << 1)')], ['sound_to_listener', 'matriz_de_la_vista']),
 ('m23', 'Sound_CalcVolume', [(S, '        x /= v[2].abs() - 400;', '        x /= v[2].abs() - 399;')], ['sound_calc_volume']),
 ('m24', 'Text_AddFading', [('crates/sim/src/recogible.rs', 'pub const PASOS_AVISO: u16 = 0x28 - 1;', 'pub const PASOS_AVISO: u16 = 0x28;')], ['aviso_de_lo_cogido']),
 ('m25', 'Text_RemoveAt', [('crates/sim/src/guion.rs', '        self.textos.retain(|t| t.pasos > 0);', '        self.textos.retain(|t| t.pasos > 0 || t.indice >= 0);')], ['text_update_textos_de_guion']),
 ('m26', 'Text_Update', [('crates/sim/src/guion.rs', '''        self.guiones.descontar_textos();
        if self.paso % PASOS_TIC == 0 {''', '''        if self.paso % PASOS_TIC == 0 {'''), ('crates/sim/src/guion.rs', '''                self.correr(esc, ev);
            }
        }
    }''', '''                self.correr(esc, ev);
            }
        }
        self.guiones.descontar_textos();
    }''')], ['text_update_textos_de_guion']),
 ('m27', 'Sound_Play', [('crates/sim/src/sonido.rs', '''        self.sonidos.push(s);
    }''', '''        let mut s = s;
        s.tono_azar += 1;
        self.sonidos.push(s);
    }''')], ['delayed_sound_update', 'recarga_del_principio']),
 ('m28', 'PlaySfx0', [('crates/sim/src/sonido.rs', 'Sonido::new(0, snd0::ENTRADA_M9L4, Some(h), pos, 0x1_0000)', 'Sonido::new(0, snd0::ENTRADA_M9L4, Some(h), pos, 0x1_0001)')], ['play_sfx0']),
    # Segunda vuelta (REHAZ T7): las de la revisora que no se detectaban y las de las filas nuevas.
    ('n01', 'Text_AddFading', [('crates/sim/src/recogible.rs', 'j.aviso = Some(Aviso { clase, pasos: 0 });', 'j.aviso = Some(Aviso { clase, pasos: 1 });')], ['aviso_de_lo_cogido']),
    ('n02', 'Burst_Spawn', [(E, '        _ => 0x1000,\n    }\n}', '        _ => 0x1100,\n    }\n}')], ['explosion_crear']),
    ('n03', 'Smoke_SetPos', [(P, 'if !humo.paso(p.pos, &mut self.rand) {', 'if !humo.paso(p.pos + p.vel, &mut self.rand) {')], ['smoke_set_pos']),
    ('n04', 'HitIndicator_Show', [(P, '(p[k].0.wrapping_sub(q[k].0) >> 16) as i16', '((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)')], ['hit_indicator_show']),
    ('n05', 'Sparks_Spawn', [('crates/app/src/chispas.rs', 'pub const ESCALA_CHISPAS: i32 = 0xC00;', 'pub const ESCALA_CHISPAS: i32 = 0xB00;')], ['chispas_de_los_impactos']),
    ('n06', 'Sparks_Create', [('crates/app/src/chispas.rs', 'let s = (r() & 0x4B) + 0x10;', 'let s = (r() & 0x4B) + 0x11;')], ['chispas_de_los_impactos']),
    ('n07', 'Sparks_Create', [('crates/app/src/chispas.rs', '(((n >> 10) & 0x1F) - 0x10) << 5,', '(((n >> 10) & 0x1F) - 0x10) << 4,')], ['chispas_de_los_impactos']),
    ('n08', 'Sparks_Update', [('crates/app/src/chispas.rs', 'if g.vida < 3 {', 'if g.vida < 2 {')], ['chispas_de_los_impactos']),
    ('n09', 'ScreenFade_Update', [('crates/app/src/fundido.rs', 'pub const NEGRO_VIDA: u8 = 0xF + 1;', 'pub const NEGRO_VIDA: u8 = 0xF;')], ['fundidos_de_pantalla']),
    ('n10', 'ScreenFade_Create', [('crates/app/src/fundido.rs', 'if jugadores > 1 {', 'if jugadores > 2 {')], ['fundidos_de_pantalla']),
    ('n11', 'ScreenFade_Update', [('crates/sim/src/jugador.rs', 'pub const FUNDIDO: u16 = 0x32 + 0xF;', 'pub const FUNDIDO: u16 = 0x32 + 0x10;')], ['fundidos_de_pantalla']),
    ('n12', 'DelayedSound_Update', [('crates/sim/src/sonido.rs', '.tono(tono, 0x199B)', '.tono(tono + 1, 0x199B)')], ['delayed_sound_update']),
    # Tercera vuelta: el fundido de la muerte con el contador del juego.
    ('p01', 'ScreenFade_Update', [('crates/sim/src/jugador.rs', 'if f > 0 { f.saturating_add(1) } else { 0 }', 'if f > 0 { f.saturating_add(2) } else { 0 }')], ['fundidos_de_pantalla']),
    ('p02', 'ScreenFade_Update', [('crates/sim/src/jugador.rs', 'const DIBUJA: u16 = 2 + 0x32;', 'const DIBUJA: u16 = 2 + 0x33;')], ['fundidos_de_pantalla']),
    ('p03', 'ScreenFade_Create', [('crates/sim/src/jugador.rs', 'let f = if fundido == 0 && empieza { 1 } else { fundido };', 'let f = if fundido == 0 && empieza { 2 } else { fundido };')], ['fundidos_de_pantalla']),
    ('p04', 'ScreenFade_Create', [('crates/sim/src/jugador.rs', 'self.fundido = avanzar_fundido_muerte(self.fundido, empieza);', 'self.fundido = avanzar_fundido_muerte(self.fundido, true);')], ['fundidos_de_pantalla']),
]
solo = set(sys.argv[1:])
os.makedirs(os.path.join(T7, 'mut'), exist_ok=True)
res = open(os.path.join(T7, 'mut', 'resumen.txt'), 'a', encoding='utf-8')
head = subprocess.run(['git', '-C', REPO, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
for mid, fun, cambios, pruebas in M:
    if solo and mid not in solo:
        continue
    subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', head, '-q'], check=True)
    for f, a, b in cambios:
        p = os.path.join(W, f)
        s = open(p, encoding='utf-8').read()
        assert s.count(a) == 1, (mid, f, s.count(a))
        open(p, 'w', encoding='utf-8').write(s.replace(a, b))
    r = subprocess.run(['cargo', 'test', '--release', '-p', 'oraculo', '--test', 't7_m06', '--'] + pruebas,
                       cwd=W, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    out = r.stdout + r.stderr
    open(os.path.join(T7, 'mut', mid + '.log'), 'w', encoding='utf-8').write(out)
    compila = 'error[' not in out
    panico = [l for l in out.splitlines() if 'panicked at' in l or l.startswith('assertion') or 'failed:' in l]
    estado = 'detectada' if (r.returncode != 0 and compila) else ('NO COMPILA' if not compila else 'NO DETECTADA')
    linea = '%s %s (%s) %s: %s' % (mid, fun, head, estado, ' / '.join(panico[:2])[:300])
    print(linea, flush=True)
    res.write(linea + '\n'); res.flush()
subprocess.run(['git', '-C', W, 'checkout', '-f', '--detach', head, '-q'], check=True)
