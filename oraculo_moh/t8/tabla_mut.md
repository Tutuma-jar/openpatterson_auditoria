| id | función | cambio en el juego | prueba | resultado |
| --- | --- | --- | --- | --- |
| m01 | Camera_BuildMatrix | `camara.rs`: `up.map(\|c\| s16((c * 5 / 8) << 1)),` → `up.map(\|c\| s16((c * 5 >> 3) << 1)),` | t8_m07::camera_build_matrix | detectada |
| m02 | Camera_BuildMatrix | `camara.rs`: `let r = exterior12(up, dn);` → `let r = crate::trig::vector_normal(exterior12(up, dn)).0;` | t8_m07::camera_build_matrix | detectada |
| m03 | Camera_BuildMatrix | `lib.rs`: `escala: vista.escala(),` → `escala: 1.0,` | t8_m07::camara_de_la_muerte, moon_draw | detectada |
| m04 | Camera_StepOffsets | `camara.rs`: `off[k] = off[k].wrapping_add(meta[k].wrapping_sub(off[k]) >> DESPLAZAM` → `off[k] = off[k].wrapping_add(meta[k].wrapping_sub(off[k]) >> (DESPLAZA` | t8_m07::camera_step_offsets | detectada |
| m05 | Camera_Follow | `camara.rs`: `ojo[1] = (suelo_y >> 16) - OJO_MIN;` → `ojo[1] = (suelo_y >> 16) - OJO_MIN + 1;` | t8_m07::camera_vista_animada | detectada |
| m06 | Camera_UpdateLookAt | `camara.rs`: `let w = girar(m, v.map(\|c\| (c >> 16) as i16));` → `let w = girar(m, v.map(\|c\| ((c >> 16) + 1) as i16));` | t8_m07::camera_vista_animada | detectada |
| m07 | Camera_Update | `jugador.rs`: `if self.muerte > 1 {` → `if self.muerte >= 1 {` | disco::la_camara_de_la_muerte | detectada |
| m08 | Camera_Update | `camara.rs`: `rot_yxz(j.rot_camara.map(\|r\| r >> 16)),` → `rot_yxz([0; 3]),` | disco::la_camara_de_la_muerte | detectada |
| m09 | Camera_ResetOffsets | `camara.rs`: `const MIRA: i32 = -0xEE;` → `const MIRA: i32 = -0xEF;` | t8_m07::camera_reset_offsets | detectada |
| m10 | Camera_ResetOffsets | `camara.rs`: `let [ojo, mira, lado] = desplazamientos_iniciales();` → `        ojo[1] = j.ojo << 16;` | disco::la_camara_de_la_muerte_agachado | detectada |
| m11 | Camera_FromAnim | `camara.rs`: `j.punto(modelo.puntos[1]).map(\|c\| c << 16),` → `j.punto(modelo.puntos[0]).map(\|c\| c << 16),` | t8_m07::camera_from_anim | detectada |
| m12 | Camera_PoseModel | `escenario.rs`: `pos: p,` → `pos: p.map(\|c\| c + 1),` | t8_m07::camera_from_anim | detectada |
| m13 | Camera_Shake | `proyectil.rs`: `pub const SACUDIDA: (i16, u8) = (0x14, 0xA);` → `pub const SACUDIDA: (i16, u8) = (0x15, 0xA);` | t8_m07::camera_shake | detectada |
| m14 | Camera_Update | `jugador.rs`: `self.sacudida = -(self.sacudida >> 1);` → `self.sacudida = -(self.sacudida / 2);` | t8_m07::camera_shake | detectada |
| m15 | Camera_Init | `lib.rs`: `if view_dist <= 0 { 0x1194 } else { view_dist }` → `if view_dist <= 0 { 0x1194 } else { view_dist + 1 }` | t8_m07::camera_init | detectada |
| m16 | Camera_Create | `partida.rs`: `.map(\|c\| Box::new(c.anim.clone()))` → `.and(None);` | disco::la_camara_de_la_muerte | detectada |
| m17 | Camera_Create | `partida.rs`: `map_or(k.rot_camara, \|c\| c.rot);` → `map_or(k.rot_camara, \|_\| [0; 3]);` | disco::la_camara_de_la_muerte | detectada |
| m18 | Stars_Init | `cielo.rs`: `let alto = (rand.rand() * 0x5FFF) >> 15;` → `let alto = (rand.rand() * 0x5FFE) >> 15;` | t8_m07::stars_init | detectada |
| m19 | Sky_FillGradient | `cielo.rs`: `4 => shr(diff, 2),` → `4 => shr(diff, 3),` | t8_m07::sky_fill_gradient | detectada |
| m20 | Sky_FillGradient | `cielo.rs`: `let y = (v + 1) >> 5;` → `let y = (v + 2) >> 5;` | t8_m07::sky_fill_gradient | detectada |
| m21 | Sky_FillGradientAlt | `cielo.rs`: `self.nivel = self.nivel.saturating_sub(0x10);` → `self.nivel = self.nivel.saturating_sub(0x11);` | t8_m07::sky_fill_gradient_alt | detectada |
| m22 | Moon_Draw | `cielo.rs`: `&& (-1024.0 - 120.0..=1023.0 - 120.0).contains(&py);` → `&& py.abs() < 1024.0 - 120.0;` | t8_m07::moon_draw | detectada |
| m23 | Moon_InitPrims | `cielo.rs`: `let d = (i32::from(z) << 5) / 200;` → `let d = (i32::from(z) << 6) / 200;` | t8_m07::moon_draw | detectada |
| m24 | ObjDef_InitFromTSP | `tsp.rs`: `(h(0)? as i16, h(1)? as i16, h(2)? as i16, h(3)? as i16)` → `(h(0)? as i16, h(1)? as i16, h(3)? as i16, h(2)? as i16)` | t8_m07::objdef_init_from_tsp | detectada |
| m25 | Compartment_LoadNow | `nivel.rs`: `for n in 1..=scene.num_files.max(0) {` → `for n in (1..=scene.num_files.max(0)).rev() {` | t8_m07::objdef_init_from_tsp | detectada |
| m26 | Flash_Init | `escenario.rs`: `fogonazo_pos: w.flash_pos,` → `fogonazo_pos: [w.flash_pos[0], w.flash_pos[2], w.flash_pos[1]],` | t8_m07::flash_init | detectada |
| m27 | Flash_Init | `escenario.rs`: `fogonazo_hueso: w.flash_joint,` → `fogonazo_hueso: w.tip_joint as u16,` | t8_m07::flash_init | detectada |
| m28 | Decal_InitPrim | `efectos.rs`: `const MARCA_LADO: [u8; 2] = [7 << 2, 0x1F];` → `const MARCA_LADO: [u8; 2] = [7 << 2, 0x20];` | t8_m07::decal_init_prim | detectada |
| m29 | Decal_InitPrim | `efectos.rs`: `const MARCA_GRIS: u8 = 0x50;` → `const MARCA_GRIS: u8 = 0x60;` | t8_m07::decal_init_prim | detectada |
