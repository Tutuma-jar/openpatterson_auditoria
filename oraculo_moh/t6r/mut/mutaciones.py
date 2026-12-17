# Mutaciones del juego de T6R: (nombre, archivo, viejo(s), nuevo(s), prueba)
# prueba: G = t6_m05 guiones_ ; T:<filtro> = t6_m05 <filtro> ; C:<filtro> = t6_carga <filtro> ; R = replay oraculo ; 5:<filtro> = t5_m03
N = "\r\n"
G_ = "crates/sim/src/guion.rs"
M = [
 ("control", G_, "fn olvidar(", "fn olvidar(", "G"),
 ("refiere_sin_filtro", G_, "(obj.is_some() && (x.obj == obj || x.filtro_obj == obj))", "(obj.is_some() && x.obj == obj)", "G"),
 ("refiere_nunca", G_, "!((obj.is_some() && (x.obj == obj || x.filtro_obj == obj))", "!((obj.is_some() && false)", "G"),
 ("mandar_filtro3_sin_ent", G_, "(obj.is_some() && r.filtro_obj == obj) || (ent.is_some() && r.filtro_ent == ent)", "(obj.is_some() && r.filtro_obj == obj)", "G"),
 ("mandar_var5_mayor", G_, ".is_some_and(|e| i32::from(e.var5) == r.filtro_arg)", ".is_some_and(|e| i32::from(e.var5) >= r.filtro_arg)", "G"),
 ("mandar_etiqueta_no", G_, ".is_some_and(|e| tiene_etiqueta(e, r.filtro_arg)),", ".is_some_and(|e| !tiene_etiqueta(e, r.filtro_arg)),", "G"),
 ("cola_al_reves", G_, "self.guiones.cola.push_back(ev);", "self.guiones.cola.push_front(ev);", "G"),
 ("cola_sin_emisor", G_, "envia_obj: vivo(obj),", "envia_obj: None,", "G"),
 ("cola_sin_otro", G_, "otro: vivo(otro),", "otro: None,", "G"),
 ("cola_uno_por_paso", G_, "let n = self.guiones.cola.len();", "let n = self.guiones.cola.len().min(1);", "G"),
 ("cola_desde_atras", G_, "let Some(ev) = self.guiones.cola.pop_front() else {", "let Some(ev) = self.guiones.cola.pop_back() else {", "G"),
 ("tic_nunca", G_, "if self.paso % PASOS_TIC == 0 {", "if false {", "G"),
 ("resta_al_reves", G_, "                        13 => x.wrapping_sub(y)," + N + "                        14 => x.wrapping_mul(y)," + N + "                        _ => x.checked_div(y).unwrap_or(0)," + N + "                    };" + N + "                    let fr",
   "                        13 => y.wrapping_sub(x)," + N + "                        14 => x.wrapping_mul(y)," + N + "                        _ => x.checked_div(y).unwrap_or(0)," + N + "                    };" + N + "                    let fr", "G"),
 ("compara_al_reves", G_, "// La cima contra el de debajo." + N + "                    let (a, b) = (pila.mira(0), pila.mira(1));", "// La cima contra el de debajo." + N + "                    let (a, b) = (pila.mira(1), pila.mira(0));", "G"),
 ("igual_entero_mal", G_, "(t::INT | t::UINT, t::INT | t::UINT) => a.i() == b.i(),", "(t::INT | t::UINT, t::INT | t::UINT) => a.i() == b.i().wrapping_add(1),", "G"),
 ("no_logico", G_, "let r = pila.mira(0).i() == 0;", "let r = pila.mira(0).i() != 0;", "G"),
 ("spawn_otra", G_, "                    self.crear_entidad(esc, e);" + N + "                }" + N + "            }" + N + "            5 => {", "                    self.crear_entidad(esc, e.wrapping_add(1));" + N + "                }" + N + "            }" + N + "            5 => {", "G"),
 ("spawn_once_nunca_crea", G_, "if self.guiones.creadas.get(k).copied().unwrap_or(true) {", "if true {", "G"),
 ("registros_tope_40", G_, "if self.registros.iter().map(Vec::len).sum::<usize>() >= REGISTROS {", "if self.registros.iter().map(Vec::len).sum::<usize>() >= 40 {", "G"),
 ("jugador_sin_entidad", G_, "            return inicio_de(esc, k);", "            return None;", "G"),
 ("jugador_init_una_vez", G_, "            a_jugadores(self);" + N + "            suyas = std::mem::take", "            suyas = std::mem::take", "G"),
 ("dos_como_uno", G_, "        let dos = esc.partida.activa;", "        let dos = false;", "G"),
 ("dos_init_una_vez", G_, "        if dos {" + N + "            a_jugadores(self);" + N + "            a_jugadores(self);", "        if dos {" + N + "            a_jugadores(self);", "G"),
 ("inicio_otro_numero", G_, "busca(k)" + N + "        .or_else(|| busca(0))", "busca(k + 1)" + N + "        .or_else(|| busca(0))", "G"),
 ("vida_sin_banderas", "crates/game/src/partida.rs", "m.guiones.banderas_obj.push((j.entidad, b));", "let _ = b;", "G"),
 ("sale_jugador_nada", G_, "(true, false) => &d.al_salir_jugador,", "(true, false) => &d.al_salir_otro,", "G"),
 ("volumen_mas_alto", G_, "let p = [pos.x.0 >> 16, pos.y.0 >> 16, pos.z.0 >> 16];", "let p = [pos.x.0 >> 16, (pos.y.0 >> 16) - 40, pos.z.0 >> 16];", "G"),
 ("arma_antes_del_arreglo", "crates/sim/src/arma_fija.rs",
   ["let mut eje = j.ejes[CABECEO].leer(e, ACEL_GIRO);", "raiz0(MIRA_LEJOS * MIRA_LEJOS)", "let e = if boton(c.mirar) || !boton(c.andar) {", "            if eje == 0 && c.andar != 0 && !boton(c.andar) {" + N + "                eje = j.ejes[CABECEO].stick(c.andar);" + N + "            }" + N],
   ["let eje = j.ejes[CABECEO].leer(c.mirar, ACEL_GIRO);", "MIRA_LEJOS", "let _e = if boton(c.mirar) || !boton(c.andar) {", ""], "T:fixed_gun_update_cabeceo"),
 ("arma_sin_raiz0", "crates/sim/src/arma_fija.rs", "raiz0(MIRA_LEJOS * MIRA_LEJOS)", "MIRA_LEJOS", "T:fixed_gun_update_cabeceo"),
 ("arma_sin_stick_izq", "crates/sim/src/arma_fija.rs", "            if eje == 0 && c.andar != 0 && !boton(c.andar) {" + N + "                eje = j.ejes[CABECEO].stick(c.andar);" + N + "            }" + N, "", "T:fixed_gun_update_cabeceo"),
 ("arma_sin_cruceta", "crates/sim/src/arma_fija.rs", "let e = if boton(c.mirar) || !boton(c.andar) {", "let e = if true {", "T:fixed_gun_update_cabeceo"),
 ("colores_vuelta_tarde", "crates/sim/src/colores.rs", "if c.indice as usize >= c.colores.len() {", "if c.indice as usize > c.colores.len().saturating_sub(1) + 1 {", "T:scene_update"),
 ("colores_contador_8bits", "crates/sim/src/colores.rs", "c.contador = (v >> 24) as i32;", "c.contador = ((v >> 24) & 0x7F) as i32;", "T:scene_update"),
 ("caminos_yz", "crates/assets/src/bsd/level.rs", "pos: [r.i16_at(q)?, r.i16_at(q + 2)?, r.i16_at(q + 4)?],", "pos: [r.i16_at(q)?, r.i16_at(q + 4)?, r.i16_at(q + 2)?],", "C:load_paths"),
 ("clase2_sin_primero", "crates/assets/src/bsd/entity.rs", "obj_defs: list(0x60)?,", "obj_defs: list(0x60)?.into_iter().skip(1).collect(),", "C:entity_reloc_class"),
 ("base_sale_es_entra", "crates/assets/src/bsd/entity.rs", "on_leave_player: list(0x3C)?,", "on_leave_player: list(0x38)?,", "C:entity_reloc_base"),
 ("objdef_colored_34", "crates/assets/src/bsd/objdef.rs", "off0(r, at + 0x30)?", "off0(r, at + 0x34)?", "C:obj_def_relocate"),
 ("caja_radio_mas", "crates/app/src/personajes.rs", "((l[0].max(l[1]).max(l[2]) + 0x1E) >> 1) as f32,", "((l[0].max(l[1]).max(l[2]) + 0x20) >> 1) as f32,", "C:obj_set_bounds_from_box"),
 ("agachado_nunca", "crates/sim/src/enemigo.rs", "let (x, y, z) = if self.jugador().is_some_and(|j| j.agachado) {", "let (x, y, z) = if self.jugador().is_some_and(|j| j.agachado && false) {", "5:enemy_set_range_vars"),
]
M += [
 ("mandar_filtro5_consigo", G_, "(Some(x), Some(y)) => comparten_etiqueta(x, y, r.filtro_arg),", "(Some(x), Some(_y)) => comparten_etiqueta(x, x, r.filtro_arg),", "G"),
 ("mandar_filtro0_solo_obj", G_, "                0 => true," + N + "                2 => self", "                0 => obj.is_some()," + N + "                2 => self", "G"),
 ("hereda_altura", "crates/assets/src/bsd/objdef.rs", "def.height = src.height;", "def.height = src.height.wrapping_add(8);", "R"),
 ("hereda_escala", "crates/assets/src/bsd/objdef.rs", "def.scale = src.scale;", "def.scale = src.scale.map(|x| x.wrapping_add(64));", "R"),
]
M += [
 ("vida_objetos_mas_1", "crates/sim/src/mundo.rs", "            vida: i32::from(d.vida) << 16,", "            vida: (i32::from(d.vida) << 16) + 0x10000,", "R"),
]
# T6R2: muestra de las «igual» (semilla 6007) y LoadScene
MU_ = "crates/sim/src/mundo.rs"
OD_ = "crates/assets/src/bsd/objdef.rs"
M += [
 ("r2_control", G_, "fn olvidar(", "fn olvidar(", "G"),
 ("r2_reg_filtro0_no_quita", G_, "self.quitar(m, r.obj, r.ent, 0, None, None, 0);", "{}", "G"),
 ("r2_reg_sustituye_nunca", G_, "if x.filtro == 0 {", "if false {", "G"),
 ("r2_reg_duplica", G_, "if x.filtro == r.filtro", "if false && x.filtro == r.filtro", "G"),
 ("r2_func_reg_sin_ent", G_, "                            ent: ev.ent," + N + "                            filtro,", "                            ent: None," + N + "                            filtro,", "G"),
 ("r2_func_quitar_sin_ent", G_, ".quitar(i32::from(m), yo, ev.ent, filtro, fo, fe, fa);", ".quitar(i32::from(m), yo, None, filtro, fo, fe, fa);", "G"),
 ("r2_func_quitar_todo", G_, ".quitar(i32::from(m), yo, ev.ent, filtro, fo, fe, fa);", ".quitar(i32::from(m), yo, ev.ent, 0, fo, fe, fa);", "G"),
 ("r2_objetivo_id_texto", G_, "self.guiones.objetivo(id, texto);", "self.guiones.objetivo(texto, id);", "G"),
 ("r2_ambito_ent_ptr", G_, "Crudo::Ent(ent),", "Crudo::Ent(ev.ent),", "G"),
 ("r2_sale_jugador_como_otro", G_, "(true, false) => &d.al_salir_jugador,", "(true, false) => &d.al_salir_otro,", "G"),
 ("r2_colocar_soldado_rot", G_, "en.c.rot = d.rot.map(|r| i32::from(r) << 16);", "en.c.rot = d.rot.map(|r| i32::from(r) << 15);", "R"),
 ("r2_colocar_mas_1_t6", G_, "            (Vec3Fx::de_unidades(d.pos), d.rot)" + N + "        } else {", "            (Vec3Fx::de_unidades([d.pos[0] + 1, d.pos[1], d.pos[2]]), d.rot)" + N + "        } else {", "R"),
 ("r2_prop_pos_y", MU_, "        let pos = Vec3Fx::de_unidades(d.pos);" + N + "        let rot = d.rot.map(|r| Angulo::de_unidades(i32::from(r)));" + N + "        let h = self.entidades.crear(Entidad {", "        let pos = Vec3Fx::de_unidades([d.pos[0], d.pos[1] + 1, d.pos[2]]);" + N + "        let rot = d.rot.map(|r| Angulo::de_unidades(i32::from(r)));" + N + "        let h = self.entidades.crear(Entidad {", "R"),
 ("r2_carga_sin_herencia", "crates/game/src/nivel.rs", "    bsd.inherit();" + N + N + "    // Texturas", "    // Texturas", "R"),
 ("r2_herencia_sin_disparadores", OD_, "if def.triggers.is_empty() {", "if false {", "R"),
 ("r2_herencia_sin_anim", OD_, "if def.anim.is_none() {", "if false {", "R"),
 ("r2_herencia_sin_partes", OD_, "if def.parts.is_empty() {", "if false {", "R"),
]
