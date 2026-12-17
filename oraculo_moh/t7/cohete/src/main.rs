//! `cohete ENTRADA SALIDA`: 400 pasos de la grabación ENTRADA (7_1) con el jugador 0 quieto, que cambia dos veces de
//! ranura (círculo, pasos 40 y 90: del Garand al bazuca) y dispara sus dos cohetes (pasos 160 y 300), mirando un poco
//! a la izquierda entre medias. Para que corran `Rocket_Create`, `Smoke_Init`, `Smoke_Update` y `Smoke_SetPos`.
use sim::accion;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    g.comandos.truncate(400);
    for (paso, cs) in g.comandos.iter_mut().enumerate() {
        let mut n = sim::Comando::default();
        if paso == 40 || paso == 90 {
            n.acciones |= accion::ENFUNDAR;
        }
        if (160..164).contains(&paso) || (300..304).contains(&paso) {
            n.acciones |= accion::DISPARAR;
        }
        if (200..230).contains(&paso) {
            n.girar = 127;
        }
        cs[0] = n;
    }
    std::fs::write(&a[2], g.to_bytes()).unwrap();
}
