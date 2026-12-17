# Mutaciones del juego para T6: (nombre, archivo, viejo, nuevo, qué se corre)
G='crates/sim/src/guion.rs'
EV='t6:guiones_eventos guiones_estado'
M=[
 ('etiqueta_igual_par', G, 'std::cmp::Ordering::Equal => return true,', 'std::cmp::Ordering::Equal => return p & 1 == 0,', 't6:entity_share_tag guiones_eventos'),
 ('cilindro_borde', G, 'sx * sx - (d[0] * d[0] + d[2] * d[2]) > 0', 'sx * sx - (d[0] * d[0] + d[2] * d[2]) >= -40', 't6:trigger_in_cylinder trigger_contains'),
 ('caja_mas_1', G, 'let h = [sx.abs() >> 1, sy.abs() >> 1, sz.abs() >> 1];', 'let h = [(sx.abs() >> 1) + 1, sy.abs() >> 1, sz.abs() >> 1];', 't6:trigger_in_box'),
 ('objetivo_delante', G, 'self.objetivos.push(Objetivo {', 'self.objetivos.insert(0, Objetivo {', 't6:objective_add'),
 ('color_contador_mas_1', 'crates/sim/src/colores.rs', 'c.contador = (v >> 24) as i32;', 'c.contador = (v >> 24) as i32 + 1;', 't6:scene_update_anim_colors scene_update'),
 ('registro_al_final', G, 'self.registros[m as usize].insert(0, r);', 'self.registros[m as usize].push(r);', EV),
 ('quitar_nunca', G, '                lista.remove(k);\n                if filtro_obj', '                k += 1;\n                if filtro_obj', EV),
 ('olvidar_nada', G, '                !((obj.is_some() && (x.obj == obj', '                true || !((obj.is_some() && (x.obj == obj', EV),
 ('mandar_a_muertos', G, 'if r.obj.is_some_and(|h| !self.vive(h)) {', 'if false && r.obj.is_some_and(|h| !self.vive(h)) {', EV),
 ('atiende_msg0_no', G, '        if ev.msg == 0 {\n            return true;', '        if ev.msg == 0 {\n            return false;', EV),
 ('tic_desfasado', G, 'if self.paso % PASOS_TIC == 0 {', 'if self.paso % PASOS_TIC == 1 {', EV),
 ('crear_siempre', G, 'if self.guiones.creadas.get(k).copied().unwrap_or(true) {', 'if false && self.guiones.creadas.get(k).copied().unwrap_or(true) {', EV),
 ('ganado_no', G, '            3 => self.guiones.ganado = true,', '            3 => {}', EV),
 ('primarios_mas_1', G, '            2 => self.guiones.primarios = v,', '            2 => self.guiones.primarios = v + 1,', EV),
 ('bandera_guion_otra', G, '                .get(usize::from(ev.guion))?\n                .get(idx)', '                .get(usize::from(ev.guion))?\n                .get(idx ^ 1)', EV),
 ('volumen_al_reves', G, '            (true, true) => &d.al_entrar_jugador,\n            (true, false) => &d.al_salir_jugador,', '            (true, true) => &d.al_salir_jugador,\n            (true, false) => &d.al_entrar_jugador,', EV),
 ('dentro_sin_mascara', G, '                x.mascara = m;\n', '                x.mascara = 0;\n', EV),
 ('directo_sin_correr', G, '        self.apuntar(esc, &ev, true);\n        self.correr(esc, ev);', '        self.apuntar(esc, &ev, true);\n        if m != 0 {\n            self.correr(esc, ev);\n        }', EV),
 ('menor_o_igual', G, '                        8 => x < y,\n                        9 => x > y,', '                        8 => x <= y,\n                        9 => x > y,', EV),
 ('colocar_mas_1', G, '            (Vec3Fx::de_unidades(d.pos), d.rot)\n        } else {', '            (Vec3Fx::de_unidades([d.pos[0] + 1, d.pos[1], d.pos[2]]), d.rot)\n        } else {', 'replay'),
 ('arma_fija_sin_disparo', 'crates/sim/src/arma_fija.rs', 'a.vars[gvar::DISPARA] = i32::from(c.tiene(accion::DISPARAR));', 'a.vars[gvar::DISPARA] = 0;', 'replay'),
 ('giro_objeto_doble', 'crates/sim/src/mundo.rs', None, None, 'skip'),
]
M2=[
 ('caja_cuarto', G, 'let h = [sx.abs() >> 1, sy.abs() >> 1, sz.abs() >> 1];', 'let h = [sx.abs() >> 2, sy.abs() >> 1, sz.abs() >> 1];', 't6:trigger_in_box'),
 ('caja_giro_al_reves', G, 'let r = e.rot.map(|a| -i32::from(a));', 'let r = e.rot.map(i32::from);', 't6:trigger_in_box'),
]
M2.append(('muertos_y_olvidar', G, ['                !((obj.is_some() && (x.obj == obj', 'if r.obj.is_some_and(|h| !self.vive(h)) {'], ['                true || !((obj.is_some() && (x.obj == obj', 'if false && r.obj.is_some_and(|h| !self.vive(h)) {'], EV))
MU='crates/sim/src/mundo.rs'
POS='        let pos = Vec3Fx::de_unidades(d.pos);\n        let rot = d.rot.map(|r| Angulo::de_unidades(i32::from(r)));\n        let h = self.entidades.crear(Entidad {'
def pos_si(cond):
    return POS.replace('let pos = Vec3Fx::de_unidades(d.pos);', 'let pos = Vec3Fx::de_unidades(if %s { [d.pos[0] + 4, d.pos[1], d.pos[2]] } else { d.pos });' % cond)
for n,c in [('crear_prop','d.tipo == 0x1770'),('crear_caja','d.tipo == 0x1777 || d.tipo == 0x177A || d.tipo == 0x1779'),('crear_anim','d.tipo == 0x1775'),('crear_solido','d.tipo == 0x1776'),('crear_gira','d.gira'),('crear_arma','d.arma_fija.is_some()')]:
    M2.append((n, MU, POS, pos_si(c), 'replay'))
M2 += [
 ('gira_mitad', MU, 'o.giro = [3, 4, 5].map(|n| var(o, n).wrapping_shl(16));', 'o.giro = [3, 4, 5].map(|n| var(o, n).wrapping_shl(15));', 'replay'),
 ('gira_var5_mas_1', MU, 'a.poner_var(1, i32::from(e.var5));', 'a.poner_var(1, i32::from(e.var5) + 1);', 'replay'),
 ('arma_guinada_0', MU, 'a.poner_var(crate::arma_fija::gvar::GUINADA_BASE as i32, rot[1].0);', 'a.poner_var(crate::arma_fija::gvar::GUINADA_BASE as i32, 0);', 'replay'),
 ('anima_sin_disparadores', MU, '                    self.animar_objeto(esc, k, true);\n                    self.borrar_bits(h);\n                }', '                    self.animar_objeto(esc, k, false);\n                    self.borrar_bits(h);\n                }', 'replay'),
 ('anima_sin_mover', MU, '                if let Some(k) = self.objetos.iter().position(|o| o.entidad == h) {\n                    self.mover_objeto(esc, k);', '                if let Some(k) = self.objetos.iter().position(|o| o.entidad == h).filter(|_| false) {\n                    self.mover_objeto(esc, k);', 'replay'),
 ('toque_objeto_sin_dano', 'crates/sim/src/proyectil.rs', '            x.vida -= dano;\n            if x.vida <= 0 {', '            x.vida -= dano / 2;\n            if x.vida <= 0 {', 'replay'),
]
M2.append(('atiende_sin_registro', G, '        match obj {\n            Some(h) => lista.iter().any(|r| r.obj == Some(h)),', '        match obj {\n            Some(_) => !lista.is_empty(),', EV))
M2.append(('atiende_muertos', G, '    fn atiende(&self, ev: &Evento) -> bool {\n        let obj = ev.obj.filter(|&h| self.vive(h));', '    fn atiende(&self, ev: &Evento) -> bool {\n        let obj = ev.obj;', EV))
M2.append(('tic_mas_lento', G, 'if self.paso % PASOS_TIC == 0 {', 'if self.paso % (PASOS_TIC + 1) == 0 {', EV))
M2.append(('bandera_objeto_otra', G, '            self.guiones.banderas_de(obj, ev.ent)?.get(idx).copied()', '            self.guiones.banderas_de(obj, ev.ent)?.get(idx ^ 1).copied()', EV))
M2.append(('crear_sin_init', G, '                    self.guiones.objetos[k] = Some(h);\n                    self.mensaje_directo(esc, Some(h), None, msg::INIT);', '                    self.guiones.objetos[k] = Some(h);', EV))

M2 += [
 ('menor_o_igual_entero', G, '                    let ci = |x: i64, y: i64| match op {\n                        8 => x < y,', '                    let ci = |x: i64, y: i64| match op {\n                        8 => x <= y,', EV),
 ('colocar_mas_1', G, '            (Vec3Fx::de_unidades(d.pos), d.rot)\n        } else {', '            (Vec3Fx::de_unidades([d.pos[0] + 1, d.pos[1], d.pos[2]]), d.rot)\n        } else {', 'replay'),
 ('arma_fija_sin_disparo', 'crates/sim/src/arma_fija.rs', 'a.vars[gvar::DISPARA] = i32::from(c.tiene(accion::DISPARAR));', 'a.vars[gvar::DISPARA] = 0;', 'replay'),
]
M3=[
 ('caja_sin_giro', G, '            let r = e.rot.map(|a| -i32::from(a));\n            if r != [0; 3] {', '            let r = e.rot.map(|a| -i32::from(a));\n            if false && r != [0; 3] {', 't6:trigger_in_box'),
]
VIDA='            vida: i32::from(d.vida) << 16,\n            muerto: false,'
for n,c in [('vida_prop','d.tipo == 0x1770'),('vida_caja','d.tipo == 0x1777 || d.tipo == 0x177A || d.tipo == 0x1779'),('vida_anim','d.tipo == 0x1775'),('vida_solido','d.tipo == 0x1776'),('vida_gira','d.gira'),('vida_arma','d.arma_fija.is_some()')]:
    M3.append((n, MU, VIDA, '            vida: (i32::from(d.vida) << 16) + if %s { 0x10000 } else { 0 },\n            muerto: false,' % c, 'replay'))
M3 += [m for m in M2 if m[0] == 'crear_solido']
M4 = [
 ('crear_sin_init', G, '                if let Some(h) = self.add_enemigo(esc, s) {\n                    self.guiones.objetos[k] = Some(h);\n                    self.mensaje_directo(esc, Some(h), None, msg::INIT);', '                if let Some(h) = self.add_enemigo(esc, s) {\n                    self.guiones.objetos[k] = Some(h);', EV),
]
PA='crates/game/src/partida.rs'
M5 = [
 ('ambito_envia_otro', G, '                            0 => ev.obj,\n                            1 => ev.envia_obj,\n                            _ => ev.otro,', '                            0 => ev.obj,\n                            1 => ev.otro,\n                            _ => ev.envia_obj,', EV),
 ('guion_de_entidad', G, '            d.entidades.get(usize::from(e))?.guion_objeto', '            d.entidades.get(usize::from(e))?.guion', EV),
 ('manejador_otro', G, '                    .and_then(|k| g.manejadores.get(k))', '                    .and_then(|k| g.manejadores.get(k ^ 1).or(g.manejadores.get(k)))', EV),
 ('jugadores_despues', G, '        if !dos {\n            a_jugadores(self);\n        }\n        for k in 0..esc.guion.entidades.len() {\n            if esc.guion.entidades[k].clase != 0 {\n                self.mensaje_directo(esc, None, Some(k as u16), msg::INIT);\n            }\n        }', '        for k in 0..esc.guion.entidades.len() {\n            if esc.guion.entidades[k].clase != 0 {\n                self.mensaje_directo(esc, None, Some(k as u16), msg::INIT);\n            }\n        }\n        if !dos {\n            a_jugadores(self);\n        }', EV),
 ('vida_sin_vaciar', G, '        self.guiones = Guiones::new(&esc.guion);\n        self.guiones.banderas_obj = suyas;\n        self.guiones.bitacora = bitacora.or(self.guiones.bitacora.take());\n        let dos', '        if nivel_nuevo {\n            self.guiones = Guiones::new(&esc.guion);\n        }\n        self.guiones.banderas_obj = suyas;\n        self.guiones.bitacora = bitacora.or(self.guiones.bitacora.take());\n        let dos', EV),
 ('volumen_otro_al_reves', G, '            (false, true) => &d.al_entrar_otro,\n            (false, false) => &d.al_salir_otro,', '            (false, true) => &d.al_salir_otro,\n            (false, false) => &d.al_entrar_otro,', EV),
 ('bits_guion_corridos', G, '                    en.anim.guion |= bits;', '                    en.anim.guion |= bits << 1;', EV),
 ('mandar_otro_mensaje', G, '                let m = p.saca().i();\n                self.mandar(esc, m, yo, ev.ent, None, None);', '                let m = p.saca().i();\n                self.mandar(esc, m + 1, yo, ev.ent, None, None);', EV),
 ('recogible_mas_1', G, '                    self.poner_recogible(esc, clase, Vec3Fx::de_unidades(d.pos), rot, cantidad);', '                    self.poner_recogible(esc, clase, Vec3Fx::de_unidades([d.pos[0] + 1, d.pos[1], d.pos[2]]), rot, cantidad);', 'replay'),
 ('inicio_mas_1', PA, '        pos: Vec3Fx::de_unidades(pos),\n        guinada: Angulo::de_unidades(i32::from(rot[1])),', '        pos: Vec3Fx::de_unidades([pos[0] + 1, pos[1], pos[2]]),\n        guinada: Angulo::de_unidades(i32::from(rot[1])),', 'replay'),
]
M6 = [
 ('ambito_propio_otro', G, '                            0 => ev.obj,\n                            1 => ev.envia_obj,\n                            _ => ev.otro,', '                            0 => ev.otro,\n                            1 => ev.envia_obj,\n                            _ => ev.obj,', EV),
 ('ambito_entidad_otra', G, '                        let ent = match n {\n                            0 => ev.ent,\n                            1 => ev.envia_ent,', '                        let ent = match n {\n                            0 => ev.envia_ent,\n                            1 => ev.ent,', EV),
]
M7 = [
 ('objetivo_no_se_anade', G, '        self.objetivos.push(Objetivo {\n            id,\n            texto,\n            hecho: false,\n        });', '        let _ = (id, texto);', EV),
]
