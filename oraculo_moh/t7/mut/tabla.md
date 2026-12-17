| mutación | función | sobre | cambio en el juego | resultado | prueba que falla |
| --- | --- | --- | --- | --- | --- |
| m01 | `Debris_UpdateParts` | d6abaf8 | estallidos.rs: `t.vel[1] += g.gravedad;` → `t.vel[1] += g.gravedad * 2;` | detectada | `debris_actualizar` |
| m02 | `Debris_Update` | d6abaf8 | estallidos.rs: `let mut lista = std::mem::take(&mut self.restos); lista.retain_mut(\|r\| {` → `for &(pos, r) in restos { if let Some(r) = self.crear_restos([pos.x.0, pos.y.0, pos.z.0],…` (y 1 cambio más) | detectada | `debris_se_borran` |
| m03 | `Debris_Update` | d6abaf8 | estallidos.rs: `avanzar_restos(&mut r.trozos); sigue = true;` → `avanzar_restos(&mut r.trozos); sigue = r.trozos.vivo;` | detectada | `debris_se_borran` |
| m04 | `Debris_Create` | d6abaf8 | estallidos.rs: `pub const RESTOS_2P: usize = 5;` → `pub const RESTOS_2P: usize = 6;` | detectada | `debris_crear` |
| m05 | `DelayedSound_Create` | d6abaf8 | sonido.rs: `8 + (self.rand.rand() & 0xF) as u8` → `8 + (self.rand.rand() & 0x7) as u8` | detectada | `delayed_sound_create` |
| m06 | `DelayedSound_Update` | d6abaf8 | sonido.rs: `.tono(tono, 0x199B)` → `.tono(tono, 0x199C)` | detectada | `delayed_sound_update` |
| m07 | `inl_DistAbs` | d6abaf8 | proyectil.rs: `a[2] + ((a[0] + a[1]) >> 2)` → `a[2] + ((a[0] + a[1]) >> 1)` | detectada | `inl_dist_abs` |
| m08 | `Explosion_UpdateParts` | d6abaf8 | estallidos.rs: `p.brillo += p.crece;` → `p.brillo += p.crece + 1;` | detectada | `explosion_actualizar_imagenes` |
| m09 | `Explosion_Update` | d6abaf8 | proyectil.rs: `+ 5 + 1) as u8;` → `+ 5 + 2) as u8;` | detectada | `explosion_dano_y_temblor` |
| m10 | `Explosion_Update` | d6abaf8 | proyectil.rs: `if ex.edad == 1 { let pos = ex.pos;` → `if ex.edad == 2 { let pos = ex.pos;` | detectada | `explosion_dano_y_temblor` |
| m11 | `inl_SetHitNormal` | d6abaf8 | proyectil.rs: `let x = (((crate::trig::rsin(ang) << 16) / 4096) * 0x28) >> 16;` → `let x = (((crate::trig::rsin(ang) << 16) / 4096) * 0x29) >> 16;` | detectada | `inl_set_hit_normal` |
| m12 | `Explosion_Create` | d6abaf8 | estallidos.rs: `acc += self.rand() >> 15;` → `acc += 0;` | detectada | `explosion_crear` |
| m13 | `HitIndicator_Show` | d6abaf8 | proyectil.rs: `Some(if x < 0 { 2 } else { 3 })` → `Some(if x < 0 { 3 } else { 2 })` | detectada | `hit_indicator_show` |
| m14 | `Smoke_Init` | d6abaf8 | proyectil.rs: `(vel.y.0 >> 16) - 0x19` → `(vel.y.0 >> 16) - 0x18` | detectada | `smoke_init` |
| m15 | `Smoke_Update` | d6abaf8 | proyectil.rs: `let n = crate::trig::vector_normal(v).0;` → `let n = unitario(v).map(i32::from);` | detectada | `smoke_update` |
| m16 | `Smoke_Update` | d6abaf8 | proyectil.rs: `let x = base(pos.x, rand);` → `let x = base(pos.z, rand);` | detectada | `smoke_update` |
| m17 | `Burst_Update` | d6abaf8 | estallidos.rs: `for r in &mut self.rafagas { r.vida -= 1; }` → `for r in &mut self.rafagas { r.vida -= 2; }` | detectada | `explosion_luz_y_estelas` |
| m18 | `Burst_Create` | d6abaf8 | estallidos.rs: `let s = ((self.rand() & 0xFF) + 0x20) << 2;` → `let s = ((self.rand() & 0xFF) + 0x21) << 2;` | detectada | `burst_create` |
| m19 | `Burst_Spawn` | d6abaf8 | estallidos.rs: `let n = sim::trig::vector_normal(normal.map(\|c\| i32::from(c as i16))).0;` → `let n = normal.map(\|c\| i32::from(c as i16) << 7);` | detectada | `burst_spawn` |
| m20 | `SoundBank_TonePitch` | d6abaf8 | vab.rs: `.map_or(0x800, \|t\| { notas` → `.map_or(0x801, \|t\| { notas` | detectada | `sound_bank_tone_pitch` |
| m21 | `Sound_DistVolume` | d6abaf8 | sonido.rs: `_ => 6912,` → `_ => 6913,` | detectada | `sound_dist_volume` |
| m22 | `Sound_ToListener` | d6abaf8 | sonido.rs: `u.map(\|c\| (c * 5 / 8) << 1)` → `u.map(\|c\| (c * 6 / 8) << 1)` | detectada | `matriz_de_la_vista` |
| m23 | `Sound_CalcVolume` | d6abaf8 | sonido.rs: `x /= v[2].abs() - 400;` → `x /= v[2].abs() - 399;` | detectada | `sound_calc_volume` |
| m24 | `Text_AddFading` | d6abaf8 | recogible.rs: `pub const PASOS_AVISO: u16 = 0x28 - 1;` → `pub const PASOS_AVISO: u16 = 0x28;` | detectada | `aviso_de_lo_cogido` |
| m25 | `Text_RemoveAt` | d6abaf8 | guion.rs: `self.textos.retain(\|t\| t.pasos > 0);` → `self.textos.retain(\|t\| t.pasos > 0 \|\| t.indice >= 0);` | detectada | `text_update_textos_de_guion` |
| m26 | `Text_Update` | d6abaf8 | guion.rs: `self.guiones.descontar_textos(); if self.paso % PASOS_TIC == 0 {` → `if self.paso % PASOS_TIC == 0 {` (y 1 cambio más) | detectada | `text_update_textos_de_guion` |
| m27 | `Sound_Play` | d6abaf8 | sonido.rs: `self.sonidos.push(s); }` → `let mut s = s; s.tono_azar += 1; self.sonidos.push(s); }` | detectada | `delayed_sound_update`, `recarga_del_principio` |
| m28 | `PlaySfx0` | d6abaf8 | sonido.rs: `Sonido::new(0, snd0::ENTRADA_M9L4, Some(h), pos, 0x1_0000)` → `Sonido::new(0, snd0::ENTRADA_M9L4, Some(h), pos, 0x1_0001)` | detectada | `play_sfx0` |
| n01 | `Text_AddFading` | d6abaf8 | recogible.rs: `j.aviso = Some(Aviso { clase, pasos: 0 });` → `j.aviso = Some(Aviso { clase, pasos: 1 });` | detectada | `aviso_de_lo_cogido` |
| n02 | `Burst_Spawn` | d6abaf8 | estallidos.rs: `_ => 0x1000, } }` → `_ => 0x1100, } }` | detectada | `explosion_crear` |
| n03 | `Smoke_SetPos` | d6abaf8 | proyectil.rs: `if !humo.paso(p.pos, &mut self.rand) {` → `if !humo.paso(p.pos + p.vel, &mut self.rand) {` | detectada | `smoke_set_pos` |
| n04 | `HitIndicator_Show` | d6abaf8 | proyectil.rs: `(p[k].0.wrapping_sub(q[k].0) >> 16) as i16` → `((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)` | detectada por `replay todas` | `t7_m06` no (equivalente en los datos del nativo); `replay todas`: piloto_9_1 distinta desde el paso 4194 (`mut\n04_todas.log`) |
| n05 | `Sparks_Spawn` | d6abaf8 | chispas.rs: `pub const ESCALA_CHISPAS: i32 = 0xC00;` → `pub const ESCALA_CHISPAS: i32 = 0xB00;` | detectada | `chispas_de_los_impactos` |
| n06 | `Sparks_Create` | d6abaf8 | chispas.rs: `let s = (r() & 0x4B) + 0x10;` → `let s = (r() & 0x4B) + 0x11;` | detectada | `chispas_de_los_impactos` |
| n07 | `Sparks_Create` | d6abaf8 | chispas.rs: `(((n >> 10) & 0x1F) - 0x10) << 5,` → `(((n >> 10) & 0x1F) - 0x10) << 4,` | detectada | `chispas_de_los_impactos` |
| n08 | `Sparks_Update` | d6abaf8 | chispas.rs: `if g.vida < 3 {` → `if g.vida < 2 {` | detectada | `chispas_de_los_impactos` |
| n09 | `ScreenFade_Update` | 7adf8a5 | fundido.rs: `pub const NEGRO_VIDA: u8 = 0xF + 1;` → `pub const NEGRO_VIDA: u8 = 0xF;` | detectada | `fundidos_de_pantalla` |
| n10 | `ScreenFade_Create` | 7adf8a5 | fundido.rs: `if jugadores > 1 {` → `if jugadores > 2 {` | detectada | `fundidos_de_pantalla` |
| n11 | `ScreenFade_Update` | 7adf8a5 | jugador.rs: `pub const FUNDIDO: u16 = 0x32 + 0xF;` → `pub const FUNDIDO: u16 = 0x32 + 0x10;` | detectada | `fundidos_de_pantalla` |
| n12 | `DelayedSound_Update` | d6abaf8 | sonido.rs: `.tono(tono, 0x199B)` → `.tono(tono + 1, 0x199B)` | detectada | `delayed_sound_update` |
| p01 | `ScreenFade_Update` | 7adf8a5 | jugador.rs: `if f > 0 { f.saturating_add(1) } else { 0 }` → `if f > 0 { f.saturating_add(2) } else { 0 }` | detectada | `fundidos_de_pantalla` |
| p02 | `ScreenFade_Update` | 7adf8a5 | jugador.rs: `const DIBUJA: u16 = 2 + 0x32;` → `const DIBUJA: u16 = 2 + 0x33;` | detectada | `fundidos_de_pantalla` |
| p03 | `ScreenFade_Create` | 7adf8a5 | jugador.rs: `let f = if fundido == 0 && empieza { 1 } else { fundido };` → `let f = if fundido == 0 && empieza { 2 } else { fundido };` | detectada | `fundidos_de_pantalla` |
| p04 | `ScreenFade_Create` | 7adf8a5 | jugador.rs: `self.fundido = avanzar_fundido_muerte(self.fundido, empieza);` → `self.fundido = avanzar_fundido_muerte(self.fundido, true);` | detectada por `replay todas` | `t7_m06` no (la prueba da ella el paso en que se crea, del nativo); `replay todas`: 8 de 20 distintas (`mut\p04_todas.log`) |
