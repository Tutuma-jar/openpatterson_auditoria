//! `agachar ENTRADA SALIDA DESDE [HASTA [CORTE]]`: la grabación con el jugador 0 agachado (acción AGACHARSE mantenida)
//! desde el paso DESDE hasta HASTA (o el final), con el resto de su mando igual. Para que el nativo muera agachado. Con
//! CORTE, la grabación acaba en ese paso.
use sim::accion;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    let desde: usize = a[3].parse().unwrap();
    let hasta: usize = a.get(4).map_or(usize::MAX, |x| x.parse().unwrap());
    for (paso, cs) in g.comandos.iter_mut().enumerate() {
        if (desde..hasta).contains(&paso) {
            if let Some(c) = cs.get_mut(0) {
                c.acciones |= accion::AGACHARSE;
                sim::mando::pad(c).unwrap_or_else(|e| panic!("paso {paso}: {c:?}: {e}"));
            }
        }
    }
    if let Some(c) = a.get(5) {
        g.comandos.truncate(c.parse().unwrap());
    }
    std::fs::write(&a[2], g.to_bytes()).unwrap();
}
