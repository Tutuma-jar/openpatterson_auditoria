from rep import rep
p='tools/oraculo/tests/t9_partida.rs'
rep(p,'''            let mut vuelve_port = None;
''','''            let mut vuelve_port = None;
            // El empujón del potenciador de fuerza (`g_PushDir`), el de la última `SetPushDir` de antes del
            // paso.
            let empujes: Vec<(u32, i64)> = llamadas(&g, "SetPushDir")
                .iter()
                .map(|l| (l.paso, l.arg("dir").unwrap().valor.numero().unwrap()))
                .collect();
''')
rep(p,'''                let pulsadas = c.acciones & !comando(paso - 1).acciones;
                m.paso = paso;
                {
                    let j = &mut m.jugadores[k];
                    let e = m.entidades.get_mut(h).unwrap();
                    j.previo = c;
                    j.paso(esc, e, &c, pulsadas, &mut m.rand);
                    if j.reaparece_antes(&c) {''','''                let pulsadas = c.acciones & !comando(paso - 1).acciones;
                m.paso = paso;
                m.partida.empuje = empujes
                    .iter()
                    .filter(|x| x.0 < paso)
                    .last()
                    .map_or(0, |x| x.1 as u8);
                // Lo de la partida antes del paso del jugador (el empujón), como en `Mundo::paso`.
                let cm = m.partida_mandos(k, c);
                {
                    let j = &mut m.jugadores[k];
                    let e = m.entidades.get_mut(h).unwrap();
                    j.previo = cm;
                    j.paso(esc, e, &cm, pulsadas, &mut m.rand);
                    if j.reaparece_antes(&c) {''')
p='crates/sim/src/partida.rs'
rep(p,'''    /// y el empujón. Devuelve el comando con el que se mueve.
    pub(crate) fn partida_mandos(''','''    /// y el empujón. Devuelve el comando con el que se mueve. Pública para las pruebas del oráculo.
    pub fn partida_mandos(''')
