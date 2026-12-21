from rep import rep
p='tools/oraculo/tests/t9_partida.rs'
rep(p,'''const CAMPOS_TRAZA: [&str; 9] = [
''','''const CAMPOS_TRAZA: [&str; 10] = [
    "ctl.yaw",
''')
rep(p,'''                // En el paso en que muere, tras los jugadores, la partida (`Player_StartDeath`).
                if paso == d.paso {
                    let pos = m.entidades.get(h).unwrap().pos;
                    m.empezar_muerte(esc, k, pos);
                }''','''                // En el paso en que muere, tras los jugadores, `Player_StartDeath`: cómo cae el cuerpo
                // (`PlayerBody_StartDeath`) y su primer `Obj_Move`. El original los gira distinto: la caída,
                // con el cuerpo (`obj->rot.y`), y el movimiento del jugador, con la vista (`ctl->yaw`,
                // objects.c:1607-1611). El port solo tiene la vista («El cuerpo del jugador no gira hacia la
                // mira», en docs/divergencias.md), así que cada parte recibe aquí el giro del nativo. El
                // movimiento suma lo que el objeto ya llevaba en ese paso (`obj->move`: el empujón de la
                // explosión que lo mata, de antes de `Player_Update`).
                if paso == d.paso {
                    let j = &mut m.jugadores[k];
                    let e = m.entidades.get_mut(h).unwrap();
                    j.empezar_cuerpo(esc, e, k, &mut m.rand);
                    if let Some(y) = traza.as_ref().and_then(|t| t.campo(paso, k, "ctl.yaw")) {
                        e.rot[1] = Angulo(y as i32);
                    }
                    j.mov = Vec3Fx::new(
                        Fx(antes(d, "obj.move.x") as i32),
                        Fx(antes(d, "obj.move.y") as i32),
                        Fx(antes(d, "obj.move.z") as i32),
                    );
                    j.mover_cuerpo(esc, e);
                }''')
rep(p,'''                    if anim.zip(acabada).is_some_and(|n| n != port) {
                        primer_cuerpo = anim.map(|a| (a, port.0));
                        primera_dif = Some(format!(
                            "paso {paso}: cuerpo nativo {anim:?} (acabada {acabada:?}), port {port:?}"
                        ));
                    }''','''                    if anim.zip(acabada).is_some_and(|n| n != port) {
                        primera_dif = Some(format!(
                            "paso {paso}: cuerpo nativo {anim:?} (acabada {acabada:?}), port {port:?}"
                        ));
                    }
                    // Y dónde está: el camino del cuerpo (su velocidad, la raíz de sus fotogramas, el suelo y
                    // las paredes).
                    let e = m.entidades.get(h).unwrap();
                    let nat = ["pos.x", "pos.y", "pos.z"].map(|c| t.campo(paso, k, c));
                    let port = [e.pos.x.0, e.pos.y.0, e.pos.z.0].map(i64::from);
                    if primera_dif.is_none()
                        && nat.iter().zip(port).any(|(n, p)| n.is_some_and(|n| n != p))
                    {
                        primera_dif = Some(format!(
                            "paso {paso}: el cuerpo en {nat:?} en el nativo, {port:?} en el port"
                        ));
                    }''')
rep(p,'''            let lanzado = |a: i64| (0x25..=0x2A).contains(&a);
            if vuelve_port != vuelve_nativo
                && primer_cuerpo.is_some_and(|(nat, port)| lanzado(nat) || lanzado(port))
            {
                vuelo.push(format!(
                    "{g} jugador {k}, muerto en el paso {}: nativo {vuelve_nativo:?}, port {vuelve_port:?} ({})",
                    d.paso,
                    primera_dif.as_deref().unwrap_or("")
                ));
            } else if vuelve_port != vuelve_nativo {''','''            if vuelve_port != vuelve_nativo || primera_dif.is_some() {''')
rep(p,'''        "player_update_dead: {n} llamadas, {vueltas} vueltas, {} distintas por el vuelo del cuerpo lanzado, {} distintas",
        vuelo.len(),
        distintas.len()
    );
    for x in vuelo.iter().chain(&distintas) {''','''        "player_update_dead: {n} llamadas, {vueltas} vueltas, {} distintas",
        distintas.len()
    );
    for x in &distintas {''')
rep(p,'''            let mut primer_cuerpo: Option<(i64, i64)> = None;
''','')
rep(p,'''    let (mut distintas, mut vuelo) = (Vec::new(), Vec::new());''','''    let mut distintas = Vec::new();''')
