//! Cambia los mandos de los dos jugadores de una grabación: `cambiar ENTRADA SALIDA`.
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    for c in &mut g.comandos {
        if c.len() >= 2 {
            c.swap(0, 1);
        }
    }
    std::fs::write(&a[2], g.to_bytes()).unwrap();
}
