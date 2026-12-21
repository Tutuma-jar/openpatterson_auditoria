from rep import rep
p='tools/oraculo/tests/t9_partida.rs'
rep(p,'''                // Lo de la partida antes del paso del jugador (el empujón), como en `Mundo::paso`.
                let cm = m.partida_mandos(k, c);''','''                // Sus potenciadores, los del nativo en el paso (el cuerpo aún puede coger uno en el paso en
                // que muere), y lo de la partida antes del paso del jugador (el empujón), como en
                // `Mundo::paso`.
                if let Some(l) = suyas.iter().find(|l| l.paso == paso) {
                    m.jugadores[k].partida.potenciadores = potenciadores(l, "obj", false);
                }
                let cm = m.partida_mandos(k, c);''')
