# Sonda temporal (solo en worktrees/T9R3_mut): en t9_partida::player_update_dead apunta
#  - org: pasos en que la vuelta antes da otra cosa con el comando de los mandos cambiados que con el del mando;
#  - x03: pasos en que se vuelve antes solo por la cruceta (sin ella no volvería);
#  - rzv: pasos en que la animación del cuerpo vuelve a empezar (visto baja sin cambiar de animación);
#  - vuelta: cómo vuelve el port (botón o espera) y en qué paso.
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
a = '''                    j.paso(esc, e, &cm, pulsadas, &mut m.rand);
                    if j.reaparece_antes(&c) {
                        j.reaparecer(e);
                    }'''.replace('\n', nl)
assert s.count(a) == 1
b = '''                    let previo = j.partida.cuerpo;
                    j.paso(esc, e, &cm, pulsadas, &mut m.rand);
                    if let (Some(x), Some(y)) = (previo, j.partida.cuerpo)
                        && x.anim == y.anim && y.visto < x.visto
                    {
                        eprintln!("SONDA rzv {g} k{k} paso {paso}: anim {} visto {} -> {}", y.anim, x.visto, y.visto);
                    }
                    let a1 = j.reaparece_antes(&c);
                    if a1 != j.reaparece_antes(&cm) {
                        eprintln!("SONDA org {g} k{k} paso {paso}");
                    }
                    let sin_cruceta = sim::Comando { andar: 0, lateral: 0, girar: 0, mirar: 0, ..c };
                    if a1 && !j.reaparece_antes(&sin_cruceta) {
                        eprintln!("SONDA x03 {g} k{k} paso {paso}");
                    }
                    if j.muerte > 0 && j.partida.cuerpo.is_some_and(|x| x.acabada_antes) {
                        let cruceta = [c.andar, c.lateral, c.girar, c.mirar].iter().any(|&v| v == 127 || v <= -127);
                        if cruceta || c.acciones != 0 {
                            eprintln!("SONDA pulsa {g} k{k} paso {paso}: acciones {:#x} cruceta {cruceta} mandos {:?} vuelve {a1}", c.acciones, cm != c);
                        }
                    }
                    if a1 {
                        eprintln!("SONDA vuelta-boton {g} k{k} paso {paso} (muerto {})", d.paso);
                    }
                    let antes_m = j.muerte;
                    if j.reaparece_antes(&c) {
                        j.reaparecer(e);
                    } else if antes_m == 0 {
                        eprintln!("SONDA vuelta-espera {g} k{k} paso {paso} (muerto {})", d.paso);
                    }'''.replace('\n', nl)
s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
