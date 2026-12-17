//! Provisional (T2R4): dónde está la TYPE_BOX2 de 4_1 y qué entidad la crea.
#[test]
fn t2r4_box2() {
    let Some(path) = std::env::var_os("OPENPATTERSON_DISC") else { return };
    let mut disc = disc::open_path(std::path::Path::new(&path)).unwrap();
    let nivel = game::nivel::cargar(&mut disc, "4_1").unwrap();
    let esc = game::escenario::escenario(&nivel);
    let (_cajas, objetos) = game::escenario::cajas(&nivel, &esc);
    let (ini, _) = nivel.inicio(0).unwrap();
    eprintln!("T2R4 inicio {:?}", ini);
    let ents = nivel.bsd.entities.as_ref().unwrap();
    for o in objetos.iter().filter(|o| o.tipo == 0x177A) {
        let e = &ents.list[o.entidad as usize];
        eprintln!("T2R4 box2 entidad {} flags {} klass {} pos {:?} rot {:?} vida {} kind {:#x}", o.entidad, e.flags, e.def.klass, o.pos, o.rot, o.vida, e.def.kind);
        let d = [o.pos[0] as i64 - ini[0] as i64, o.pos[1] as i64 - ini[1] as i64, o.pos[2] as i64 - ini[2] as i64];
        eprintln!("T2R4 distancia al inicio {:?} ~{}", d, ((d[0]*d[0]+d[2]*d[2]) as f64).sqrt());
    }
}
