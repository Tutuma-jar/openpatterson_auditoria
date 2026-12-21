"""Mutaciones de las comparaciones nuevas del quinto REHAZ de T9 (t9f), en el código del port a partir de 4a34c5d.

Cada tupla: (id, descripción, archivo, OLD, NEW, [pruebas]); OLD aparece una vez exacta en el archivo.
"""

MUT = [
    ("m3a", "Match_CharacterName: el personaje del otro jugador (nombre_personaje)", "crates/game/src/nivel.rs",
     ".get(usize::from(personajes[k % 2]))", ".get(usize::from(personajes[(k + 1) % 2]))", ["t9_jugador"]),
    ("m3b", "Player_Restart: el cargador a 1 en vez de vacío", "crates/sim/src/armas.rs",
     "self.cargador = vec![0; n];", "self.cargador = vec![1; n];", ["t9_level2p"]),
    ("m3c", "Player_Restart: ammoMax 1 para las armas sin cargador", "crates/sim/src/armas.rs",
     ".map(|d| if d.sin_cargador() { 0 } else { d.municion_max })",
     ".map(|d| if d.sin_cargador() { 1 } else { d.municion_max })", ["t9_level2p"]),
    ("m3d", "Player_Init: crossX dos más a la derecha", "crates/sim/src/jugador.rs",
     "cruz: [i32::from(armas::MIRA.0), i32::from(armas::MIRA.1)],",
     "cruz: [i32::from(armas::MIRA.0) + 2, i32::from(armas::MIRA.1)],", ["t9_level2p"]),
    ("m3e", "Player_Init: crossRangeY de la partida a dos, 0x2C", "crates/sim/src/jugador.rs",
     "if ZOOM_AIM { [0xD0, 0x2B] } else { [0x40, 0xF] }", "if ZOOM_AIM { [0xD0, 0x2C] } else { [0x40, 0xF] }",
     ["t9_level2p"]),
    ("m3f", "LoadExtraObjDefs: el .BSD con una ObjDef menos", "crates/assets/src/bsd/mod.rs",
     "for i in 0..num_defs as usize {", "for i in 0..(num_defs as usize).saturating_sub(1) {", ["t9_partida"]),
    ("m3g", "Player_SetStanding: sigue agachado (PL_CROUCHED)", "crates/sim/src/jugador.rs",
     "self.agachado = false;", "self.agachado = true;", ["t9_level2p"]),
    ("m3h", "Powerup_Announce: el texto baja 0xB por cada otro de la lista", "crates/sim/src/recogible.rs",
     "(j.partida.potenciadores.len() as i16 - 1) * 0xA", "(j.partida.potenciadores.len() as i16 - 1) * 0xB",
     ["t9_recogibles"]),
    ("m3i", "SoundQueue_Update: la cola ve acabada la voz un paso antes", "crates/sim/src/partida.rs",
     "pub const FIN_DE_VOZ: u32 = 3;", "pub const FIN_DE_VOZ: u32 = 2;", ["t9_partida"]),
]
