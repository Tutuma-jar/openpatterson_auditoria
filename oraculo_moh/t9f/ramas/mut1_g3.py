# Mutaciones del barrido de ramas, grupo G3 (player.c: PlayerApplyOptions ... Player_SelectWeapon).
# (id, descripción, archivo del port, OLD (una vez exacta en HEAD), NEW, pruebas)
# «sobrevive esperado» = la rama no tiene llamadas nativas comparadas o su efecto no se compara (ver parte1_g3.md).
J = 'crates/sim/src/jugador.rs'
A = 'crates/sim/src/armas.rs'
P = 'crates/sim/src/partida.rs'
PR = 'crates/sim/src/proyectil.rs'
O = 'crates/sim/src/objetos.rs'
M = 'crates/sim/src/mundo.rs'

MUT = [
    # PlayerApplyOptions
    ('aja1', 'PlayerApplyOptions: crossRangeY de la pantalla partida 0xF -> 0x10 (rama sin ZOOM AIM)', J,
     'pub const RANGO_MIRA_2P: [i32; 2] = if ZOOM_AIM { [0xD0, 0x2B] } else { [0x40, 0xF] };',
     'pub const RANGO_MIRA_2P: [i32; 2] = if ZOOM_AIM { [0xD0, 0x2B] } else { [0x40, 0x10] };',
     ['t9_jugador', 't9_partida']),
    ('aja2', 'PlayerApplyOptions: rama ZOOM AIM encendida (ZOOM_AIM = true)', J,
     'pub const ZOOM_AIM: bool = false;',
     'pub const ZOOM_AIM: bool = true;',
     ['t9_jugador']),

    # Player_NextSlot
    ('ajb1', 'Player_NextSlot: no salta las ranuras sin arma (ammo -1) [sobrevive esperado: 0 llamadas]', A,
     '''            .map(|k| (actual + k) % n)
            .find(|&i| self.municion[i] != -1)''',
     '''            .map(|k| (actual + k) % n)
            .find(|&i| self.municion[i] != -2)''',
     ['t9_level2p']),
    ('ajb2', 'Player_NextSlot: no da la vuelta (se queda en la última)', A,
     '.map(|k| (actual + k) % n)',
     '.map(|k| (actual + k).min(n - 1))',
     ['t9_level2p']),
    ('ajb3', 'Player_NextSlot: sin ninguna, 0 en vez de -1 [sobrevive esperado: 0 llamadas]', A,
     '''            .find(|&i| self.municion[i] != -1)
            .map(|i| i as u8)
''',
     '''            .find(|&i| self.municion[i] != -1)
            .map(|i| i as u8)
            .or(Some(0))
''',
     ['t9_level2p']),

    # Player_Update (comparado por partida_dos_jugadores)
    ('ajc1', 'Player_Update: caída mortal por debajo de 5000 desactivada [sobrevive esperado en t9]', J,
     'if e.pos.y.0 > FUERA_DEL_MUNDO {',
     'if e.pos.y.0 > FUERA_DEL_MUNDO + 0x1000_0000 {',
     ['t9_level2p']),
    ('ajc2', 'Player_Update: salto a la mitad', J,
     'self.vel.y = Fx(if self.truco_salto { SALTO_TRUCO } else { SALTO });',
     'self.vel.y = Fx(if self.truco_salto { SALTO_TRUCO } else { SALTO / 2 });',
     ['t9_level2p']),
    ('ajc3', 'Player_Update: salto con POWER_AIR a la mitad y no a la cuarta parte [sobrevive esperado]', J,
     '''                self.vel.y = Fx(self.vel.y.0 >> 2);
                self.partida.salto_aire = true;''',
     '''                self.vel.y = Fx(self.vel.y.0 >> 1);
                self.partida.salto_aire = true;''',
     ['t9_level2p']),
    ('ajc4', 'Player_Update: al agacharse, otra meta del ojo', J,
     'self.ojo_meta = esc.ojo_agachado;',
     'self.ojo_meta = esc.ojo_agachado + 2;',
     ['t9_level2p']),
    ('ajc5', 'Player_Update: el ojo se acerca de 22 en 22', J,
     'const PASO_OJO: i32 = 0x14;',
     'const PASO_OJO: i32 = 0x16;',
     ['t9_level2p']),
    ('ajc6', 'Player_Update: el empujón no suma knock.x', J,
     'self.mov.x = self.mov.x - Fx(self.vel.x.0 >> 2) + self.empuje.x;',
     'self.mov.x = self.mov.x - Fx(self.vel.x.0 >> 2);',
     ['t9_level2p']),
    ('ajc7', 'Player_Update: agachado no corta el empujón [sobrevive esperado: 0 pasos]', J,
     '''            if self.agachado {
                self.empuje_pasos = 0;
            } else {''',
     '''            if self.agachado && false {
                self.empuje_pasos = 0;
            } else {''',
     ['t9_level2p']),
    ('ajc8', 'Player_Update: la acción con POWER_BLINK no transporta [sobrevive esperado: 0 pasos]', P,
     '''                        self.sonar(esc, s);
                        self.elegir_salida(esc, jugador, pos);''',
     '''                        self.sonar(esc, s);
                        let _ = (jugador, pos);''',
     ['t9_level2p', 't9_partida']),
    ('ajc9', 'Player_Update: zum del francotirador distinto [sobrevive esperado: zoom no comparado]', A,
     'self.zoom_meta = ZOOM_MIRA;',
     'self.zoom_meta = ZOOM_MIRA + 0x100;',
     ['t9_level2p']),
    ('ajc10', 'Player_Update: la granada sin ninguna no pasa a la siguiente ranura [sobrevive esperado]', A,
     '} else if granada_vacia(self, self.ranura) {',
     '} else if false && granada_vacia(self, self.ranura) {',
     ['t9_level2p']),
    ('ajc11', 'Player_Update: la carga de la granada sube de 2 en 2', A,
     'self.carga += 1;',
     'self.carga += 2;',
     ['t9_level2p', 't9_jugador']),
    ('ajc12', 'Player_Update: retroceso baja 0x7FF0 [sobrevive esperado: recoil siempre 0]', A,
     'self.retroceso -= 0x7FFF;',
     'self.retroceso -= 0x7FF0;',
     ['t9_level2p']),
    ('ajc13', 'Player_Update: sin recarga automática con el cargador vacío [ammo no comparado]', A,
     'if !d.sin_cargador() && self.cargador[r] == 0 && self.espera <= 0 && self.municion[r] != 0 {',
     'if !d.sin_cargador() && self.cargador[r] == 0 && self.espera <= 0 && self.municion[r] != 0 && false {',
     ['t9_level2p', 't9_jugador']),
    ('ajc14', 'Player_Update: Powerups_Update del final no corre', P,
     '            self.contar_potenciadores(i, false);\n',
     '            let _ = i;\n',
     ['t9_level2p', 't9_recogibles']),
    ('ajc15', 'Player_Update: hurtAccum a la cuarta parte por paso', P,
     'self.herida >>= 1;',
     'self.herida >>= 2;',
     ['t9_partida']),

    # Player_UseWeapon
    ('ajd1', 'Player_UseWeapon: a Player_ThrowGrenade sin PVAR_FIRE [sobrevive esperado: 0 llamadas con granada]', A,
     'self.lanzar(d, (fuego & 0xFF) as u8)',
     'self.lanzar(d, 0)',
     ['t9_jugador']),
    ('ajd2', 'Player_UseWeapon: saludo con la condición al revés [sobrevive esperado: saludo nunca]', A,
     '''            if fuego != 0 {
                self.auto = d.espera;''',
     '''            if fuego == 0 {
                self.auto = d.espera;''',
     ['t9_jugador']),
    ('ajd3', 'Player_UseWeapon: a Player_Fire sin PVAR_FIRE', A,
     'self.disparar(d, (fuego & 0xFF) as u8)',
     'self.disparar(d, 0)',
     ['t9_jugador']),
    ('ajd4', 'Player_UseWeapon: no borra PVAR_FIRE', A,
     '''        self.anim.poner_var(i32::from(pvar::DISPARO), 0);
        r
''',
     '''        r
''',
     ['t9_jugador']),

    # Player_GetCtlMode
    ('aje1', 'Player_GetCtlMode: silenciada apuntando no es APUNTAR_TIRO [sobrevive esperado: arma 9 nunca]', J,
     '(true, Some(PISTOLA | ESCOPETA | COLT | SILENCIADA | GARAND)) => modo::APUNTAR_TIRO,',
     '(true, Some(PISTOLA | ESCOPETA | COLT | GARAND)) => modo::APUNTAR_TIRO,',
     ['t9_level2p']),
    ('aje2', 'Player_GetCtlMode: saludo apuntando no es APUNTAR_LANZAR [sobrevive esperado: arma 7 nunca]', J,
     '(true, Some(GRANADA | SALUDO | GRANADA_ALEMANA)) => modo::APUNTAR_LANZAR,',
     '(true, Some(GRANADA | GRANADA_ALEMANA)) => modo::APUNTAR_LANZAR,',
     ['t9_level2p']),
    ('aje3', 'Player_GetCtlMode: francotirador apuntando da APUNTAR_COHETE', J,
     '(true, Some(FRANCOTIRADOR)) => modo::APUNTAR_PRECISION,',
     '(true, Some(FRANCOTIRADOR)) => modo::APUNTAR_COHETE,',
     ['t9_level2p']),
    ('aje4', 'Player_GetCtlMode: automáticas sin apuntar dan TIRO', J,
     '(false, Some(SUBFUSIL | THOMPSON | BAR)) => modo::AUTOMATICA,',
     '(false, Some(SUBFUSIL | THOMPSON | BAR)) => modo::TIRO,',
     ['t9_level2p']),

    # Player_AimCamera
    ('ajf1', 'Player_AimCamera: d 100 en vez de 200 (solo cuenta con cabeceo != 0) [sobrevive esperado en player_aim_camera]', PR,
     '-(200 * rsin(a)) / rcos(a) + 2',
     '-(100 * rsin(a)) / rcos(a) + 2',
     ['t9_partida', 't9_level2p']),

    # Player_Reset / inl_ResetPlayer
    ('ajg1', 'Player_Reset: no reanuda los potenciadores pausados del rival [sobrevive esperado: rival no comparado]', P,
     '''        if let Some(r) = self.rival(i) {
            self.jugadores[r].partida.reanudar();
        }
        self.jugadores[i].partida.marcador = false;''',
     '''        if let Some(r) = self.rival(i) {
            let _ = r;
        }
        self.jugadores[i].partida.marcador = false;''',
     ['t9_partida']),
    ('ajg2', 'Player_Reset: no reanuda los suyos pausados', P,
     '''        self.jugadores[i].partida.reanudar();
        if let Some(r) = self.rival(i) {''',
     '''        if let Some(r) = self.rival(i) {''',
     ['t9_partida']),
    ('ajg3', 'Player_Reset: Powerups_Update sin flag (no acaba los que corren)', P,
     '''        self.jugadores[i].partida.herida_fuerte = false;
        self.contar_potenciadores(i, true);''',
     '''        self.jugadores[i].partida.herida_fuerte = false;
        self.contar_potenciadores(i, false);''',
     ['t9_partida']),
    ('ajg4', 'Player_Reset: no esconde el marcador', P,
     '''        self.jugadores[i].partida.marcador = false;
    }''',
     '''        let _ = 0;
    }''',
     ['t9_partida']),
    ('ajh1', 'inl_ResetPlayer: el cabeceo no vuelve a 0 al reaparecer', J,
     '''            vuelo,
            municion_llena: self.municion_llena,''',
     '''            vuelo,
            cabeceo: self.cabeceo,
            municion_llena: self.municion_llena,''',
     ['t9_partida']),

    # Player_Init / inl_SetupPlayer
    ('aji1', 'Player_Init: salud de la partida una unidad menos', J,
     'self.vida = armas::VIDA_PARTIDA;',
     'self.vida = armas::VIDA_PARTIDA - 1;',
     ['t9_level2p']),
    ('aji2', 'Player_Init: crossY de la partida distinto [sobrevive esperado en player_init: no se compara]', M,
     'j.cruz[1] -= crate::jugador::SUBIDA_MIRA_2P;',
     'j.cruz[1] -= crate::jugador::SUBIDA_MIRA_2P + 1;',
     ['t9_level2p']),
    ('ajj1', 'inl_SetupPlayer: eyeHeightGoal inicial distinto', J,
     'ojo_meta: OJO,',
     'ojo_meta: OJO + 1,',
     ['t9_partida']),

    # Player_OnTouch
    ('ajk1', 'Player_OnTouch: tope del empujón 51 en vez de 50 [sobrevive esperado: el tope nunca se alcanza]', O,
     'let empuje = empuje.min(SEPARA_MAX);',
     'let empuje = empuje.min(SEPARA_MAX + 0x1_0000);',
     ['t9_jugador']),
    ('ajk2', 'Player_OnTouch: separa hasta 600 en vez de 300', O,
     '''    if d > SEPARA_LEJOS {
        return false;''',
     '''    if d > SEPARA_LEJOS * 2 {
        return false;''',
     ['t9_jugador']),
    ('ajk3', 'Player_OnTouch: con dx/dz <= 0 el empujón con el signo de dx > 0', O,
     'let empuje = if v > 0 { s - (v >> 1) } else { s + (v >> 1) };',
     'let empuje = if v > 0 { s - (v >> 1) } else { s - (v >> 1) };',
     ['t9_jugador']),
    ('ajk4', 'Player_OnTouch: los muertos siguen chocando (OBJ_DEAD) [sobrevive esperado en player_on_touch: la prueba hace la condición]', M,
     '(!j.vuelo && j.muerte <= 1 && j.camara.is_none())',
     '(!j.vuelo && j.camara.is_none())',
     ['t9_jugador', 't9_level2p']),

    # Player_OnDamage
    ('ajl1', 'Player_OnDamage: sus propias balas le dan [player_on_damage no llama al port en esa rama]', PR,
     '(Tirador::Jugador(i), Quien::Jugador(j)) => usize::from(i) == j || arma == ARMA_FIJA,',
     '(Tirador::Jugador(i), Quien::Jugador(j)) => (usize::from(i) == j && false) || arma == ARMA_FIJA,',
     ['t9_partida', 't9_level2p']),
    ('ajl2', 'Player_OnDamage: lastHitBy con el tipo + 1', J,
     '''        self.causa = tipo;
        true''',
     '''        self.causa = tipo + 1;
        true''',
     ['t9_partida']),
    ('ajl3', 'Player_OnDamage: knock x90 en vez de x96 [player_on_damage usa empujon() de la prueba]', PR,
     'j.empuje = Vec3Fx::new(Fx(g.dir[0] * 96), Fx(g.dir[1] * 96), Fx(g.dir[2] * 96));',
     'j.empuje = Vec3Fx::new(Fx(g.dir[0] * 90), Fx(g.dir[1] * 96), Fx(g.dir[2] * 90));',
     ['t9_partida', 't9_level2p']),
    ('ajl4', 'Player_OnDamage: knockFrames 9 (constante)', PR,
     'pub const PASOS_EMPUJE: u8 = 8;',
     'pub const PASOS_EMPUJE: u8 = 9;',
     ['t9_partida']),
    ('ajl5', 'Player_OnDamage: PL_HURT_HARD con el doble de herida', P,
     'if self.herida > crate::proyectil::HERIDA_FUERTE {',
     'if self.herida > crate::proyectil::HERIDA_FUERTE * 2 {',
     ['t9_partida']),
    ('ajl6', 'Player_OnDamage: la explosión divide por 2 cada 256 y no cada 128', PR,
     'let d = crate::jugador::distancia_xz(pos, centro) >> 7;',
     'let d = crate::jugador::distancia_xz(pos, centro) >> 8;',
     ['t9_partida']),
    ('ajl7', 'Player_OnDamage: la pieza del otro jugador queda gastada y no normal [la prueba solo mira el nativo]', PR,
     '''            p.clase = parte::NORMAL;
        }
    }''',
     '''            p.clase = parte::GASTADA;
        }
    }''',
     ['t9_partida', 't9_level2p']),
    ('ajl8', 'Player_OnDamage: el empujón no dura (knockFrames 0) [la prueba compara la constante]', PR,
     'j.empuje_pasos = PASOS_EMPUJE;',
     'j.empuje_pasos = 0;',
     ['t9_partida', 't9_level2p']),

    # Player_ThrowGrenade
    ('ajm1', 'Player_ThrowGrenade: alemana larga throwDelay 0x10 [sobrevive esperado: 0 lanzamientos con la alemana]', A,
     '(true, true) => 0xF,',
     '(true, true) => 0x10,',
     ['t9_jugador']),
    ('ajm2', 'Player_ThrowGrenade: alemana corta throwDelay 0x13 [sobrevive esperado]', A,
     '(true, false) => 0x12,',
     '(true, false) => 0x13,',
     ['t9_jugador']),
    ('ajm3', 'Player_ThrowGrenade: siempre lanzamiento corto', A,
     'let largo = self.carga >= CARGA_LARGA;',
     'let largo = self.carga >= CARGA_LARGA + 0x40;',
     ['t9_jugador']),
    ('ajm4', 'Player_ThrowGrenade: granada bajo el suelo sube 16 y no 32 [colocar_granada no se compara]', PR,
     'p.pos.y = Fx(suelo.0 - 0x20_0000);',
     'p.pos.y = Fx(suelo.0 - 0x10_0000);',
     ['t9_jugador', 't9_level2p']),
    ('ajm5', 'Player_ThrowGrenade: no vuelve al punto de atrás si hay un objeto en el tramo [colocar_granada no se compara]', PR,
     '''    if trazar(objetivos, atras, p.pos, p.tirador, 0, Clase::Granada).is_some() {
        p.pos = atras;
    }''',
     '''    if trazar(objetivos, atras, p.pos, p.tirador, 0, Clase::Granada).is_some() {
        let _ = atras;
    }''',
     ['t9_jugador', 't9_level2p']),
    ('ajm6', 'Player_ThrowGrenade: la granada sale un paso tarde', A,
     'if t < self.lanzamiento_espera {',
     'if t <= self.lanzamiento_espera {',
     ['t9_jugador']),

    # Player_Fire
    ('ajn1', 'Player_Fire: cadencia con espera larga >> (k+1) [sobrevive esperado: 0 disparos con cadencia]', A,
     'self.auto = d.espera >> k;',
     'self.auto = d.espera >> (k + 1);',
     ['t9_partida', 't9_jugador']),
    ('ajn2', 'Player_Fire: cadencia con espera corta positiva autoFire 2 [sobrevive esperado]', A,
     'self.auto = if d.espera > 0 { 1 } else { -1 };',
     'self.auto = if d.espera > 0 { 2 } else { -1 };',
     ['t9_partida', 't9_jugador']),
    ('ajn3', 'Player_Fire: tope del retroceso de los subfusiles 0x20000', A,
     'self.retroceso_add = (self.retroceso_add + 0x1_0000).min(0x1_0000);',
     'self.retroceso_add = (self.retroceso_add + 0x1_0000).min(0x2_0000);',
     ['t9_partida', 't9_jugador']),
    ('ajn4', 'Player_Fire: dispara con el cargador a 0 [sobrevive esperado: 0 llamadas]', A,
     'if fuego == 0 || self.cargador[r] <= 0 {',
     'if fuego == 0 || self.cargador[r] < 0 {',
     ['t9_partida', 't9_jugador']),
    ('ajn5', 'Player_Fire: no pone PVAR_EMPTY al vaciar el cargador', A,
     '''        self.cargador[r] -= 1;
        if self.cargador[r] == 0 {
            self.anim.poner_var(i32::from(pvar::VACIO), 1);
        }''',
     '''        self.cargador[r] -= 1;''',
     ['t9_partida', 't9_jugador']),
    ('ajn6', 'Player_Fire: el modo 8 (AUTOMATICA) no dispara a la mira (alt 0) [player_fire no lo compara]', PR,
     '''            modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO | modo::AUTOMATICA
        );
        let visor''',
     '''            modo::APUNTAR_TIRO | modo::APUNTAR_AUTOMATICA | modo::TIRO
        );
        let visor''',
     ['t9_partida', 't9_level2p']),

    # Player_SelectWeapon
    ('ajo1', 'Player_SelectWeapon: al salir de la mira, zum a la mitad [sobrevive esperado: zoom no comparado]', A,
     'self.zoom = (self.zoom >> 2).max(ZOOM_NORMAL);',
     'self.zoom = (self.zoom >> 1).max(ZOOM_NORMAL);',
     ['t9_level2p']),
    ('ajo2', 'Player_SelectWeapon: PVAR_EMPTY al revés [sobrevive esperado: vars no comparadas]', A,
     'let vacio = self.cargador[r] == 0 && !d.sin_cargador();',
     'let vacio = self.cargador[r] != 0 && !d.sin_cargador();',
     ['t9_level2p']),
    ('ajo3', 'Player_SelectWeapon: agachado toma la altura del modelo', J,
     '''            self.altura = if self.agachado {
                esc.altura_agachado
            } else {''',
     '''            self.altura = if self.agachado {
                h
            } else {''',
     ['t9_level2p']),
    ('ajo4', 'Player_SelectWeapon: daño del culatazo + 1', A,
     'p.dano = self.culatazo;',
     'p.dano = self.culatazo + 1;',
     ['t9_level2p']),
    ('ajo5', 'Player_SelectWeapon: no quita PL_AIMING [sobrevive esperado: flags no comparadas]', A,
     '''        self.apuntando = false;
        let Some(d) = self.arma(defs) else {
            return;
        };
        // La altura''',
     '''        let Some(d) = self.arma(defs) else {
            return;
        };
        // La altura''',
     ['t9_level2p']),
]
