//! T9R 7.ª (ad hoc, no va al repo): ¿tiene LEVEL2P la cámara de la muerte en el port?
use std::path::Path;
#[test]
fn camara_level2p() {
    let raiz = std::env::var_os("ORACULO_VECTORES").unwrap();
    for g in ["mata2_12_2", "toque_12_2_1663", "dig_12_1"] {
        let dir = Path::new(&raiz).join(g);
        let Ok(b) = std::fs::read(dir.join(format!("{g}.opgrab"))) else { eprintln!("{g}: sin opgrab"); continue };
        let gr = sim::Grabacion::from_bytes(&b).unwrap();
        let p = std::env::var_os("OPENPATTERSON_DISC").unwrap();
        let mut d = disc::open_path(Path::new(&p)).unwrap();
        let o = &gr.arranque.partida;
        let nivel = game::nivel::cargar_con(&mut d, &gr.arranque.nivel, o.armas, o.personajes).unwrap();
        let esc = game::escenario::escenario(&nivel);
        eprintln!("{g}: nivel {:?} camara {}", gr.arranque.nivel, esc.camara.is_some());
    }
}
