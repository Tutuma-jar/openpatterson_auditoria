//! `cabeceo ENTRADA SALIDA`: la grabación `arma_fija_9_4` con el jugador subido al arma moviendo la vista arriba y
//! abajo sin triángulo: la cruceta (pasos 242 a 261) y el stick izquierdo (262 a 279), para `FixedGun_Update`
//! (`prop.c:328-334`). Acaba en el paso 280, antes de que el jugador muera subido (el nativo se caía ahí).
use sim::accion;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    // `cabeceo ENTRADA SALIDA largo`: la de entrada y 600 pasos más subido sin hacer nada, hasta que lo matan.
    if a.get(3).is_some_and(|x| x == "largo") {
        let quieto = vec![sim::Comando::default(); g.comandos[0].len()];
        g.comandos.extend(std::iter::repeat(quieto).take(600));
        std::fs::write(&a[2], g.to_bytes()).unwrap();
        return;
    }
    // `cabeceo ENTRADA SALIDA agachado`: la de entrada con el jugador 0 agachándose en el paso 30 (L2, que cambia de
    // postura al pulsarlo) y sin volver a pulsarlo, para `Enemy_SetRangeVars` con el jugador agachado.
    if a.get(3).is_some_and(|x| x == "agachado") {
        for (paso, cs) in g.comandos.iter_mut().enumerate() {
            let c = &mut cs[0];
            c.acciones &= !accion::AGACHARSE;
            if paso == 30 {
                c.acciones |= accion::AGACHARSE;
            }
            sim::mando::pad(c).unwrap_or_else(|e| panic!("paso {paso}: {c:?}: {e}"));
        }
        std::fs::write(&a[2], g.to_bytes()).unwrap();
        return;
    }
    g.comandos.truncate(280);
    for (paso, cs) in g.comandos.iter_mut().enumerate() {
        let c = &mut cs[0];
        let andar = match paso {
            242..=251 => 127,
            252..=261 => -127,
            262..=270 => 126,
            271..=279 => -126,
            _ => continue,
        };
        c.acciones &= !(accion::SALTAR);
        c.andar = andar;
        c.mirar = 0;
        sim::mando::pad(c).unwrap_or_else(|e| panic!("paso {paso}: {c:?}: {e}"));
    }
    std::fs::write(&a[2], g.to_bytes()).unwrap();
}
