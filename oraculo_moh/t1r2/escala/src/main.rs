fn main() {
    let p = std::env::var("OPENPATTERSON_DISC").unwrap();
    let mut disc = disc::open_path(std::path::Path::new(&p)).unwrap();
    for m in 1..=9 { for n in 1..=4 {
        let id = format!("{m}_{n}");
        let Ok(nivel) = game::nivel::cargar(&mut disc, &id) else { continue };
        let menos = nivel.tablas.pickups.iter().filter(|k| k.model == u32::MAX).count();
        let def = nivel.bsd.obj_def(u32::MAX).map(|d| (d.id, d.parts.len()));
        let r = game::escenario::recogibles(&nivel);
        let radios: Vec<_> = nivel.tablas.pickups.iter().zip(&r).filter(|(k,_)| k.model == u32::MAX).map(|(_,c)| (c.centro, c.radio, c.modelo)).collect();
        println!("{id}: pickups con modelo -1: {menos}; obj_def(-1) = {def:X?}; {radios:?}");
    }}
}
