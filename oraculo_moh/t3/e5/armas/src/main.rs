//! `armas IMAGEN`: el tipo de arma de cada ranura de los niveles de LEVEL (`g_SlotWeapons`).
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut d = disc::open_path(std::path::Path::new(&a[1])).unwrap();
    for n in ["1_1","1_2","1_3","2_1","2_2","2_3","2_4","3_1","3_2","3_3","3_4","4_1","4_2","4_3","5_1","5_3","5_4","7_1","7_2","7_3","9_2","9_4"] {
        let Ok(nv) = game::nivel::cargar(&mut d, n) else { println!("{n}: no carga"); continue };
        let e = game::escenario::escenario(&nv);
        let t: Vec<u8> = e.armas.iter().map(|x| x.tipo).collect();
        println!("{n}: {t:?}");
    }
}
