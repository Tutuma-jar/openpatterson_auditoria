//! `fija listar <imagen> <niveles...>`: las ametralladoras fijas de cada nivel y su distancia al inicio.
use std::path::Path;

fn main() {
    let a: Vec<String> = std::env::args().collect();
    if a[1] == "conducir" { conducir(&a); return; }
    if a[1] == "tramo" { tramo(&a); return; }
    if a[1] == "final" { final_(&a); return; }
    if a[1] == "comandos" { comandos(&a); return; }
    let mut disco = disc::open_path(Path::new(&a[2])).unwrap();
    for id in &a[3..] {
        let Ok(nivel) = game::nivel::cargar_con(&mut disco, id, 0, Default::default()) else {
            println!("{id}: no carga");
            continue;
        };
        let esc = game::escenario::escenario(&nivel);
        let arr = sim::grabacion::Arranque { nivel: id.clone(), semilla: 1, jugadores: 1, animacion: None, vista: None, municion_llena: false, partida: Default::default() };
        let mut m = game::partida::crear(&nivel, &arr);
        for _ in 0..30 { m.paso(&esc, &[sim::Comando::default()]); }
        println!("{id}: {} objetos, {} con def de arma fija en el escenario", m.objetos.len(), esc.objetos.iter().filter(|d| d.arma_fija.is_some()).count());
        let pj = m.entidad_jugador(0).unwrap().pos;
        for d in esc.objetos.iter().filter(|d| d.arma_fija.is_some()) {
            let dx = i32::from(d.pos[0]) - (pj.x.0 >> 16); let dz = i32::from(d.pos[2]) - (pj.z.0 >> 16);
            println!("{id}: def arma fija en {:?} rot {:?} a {} del inicio {:?}", d.pos, d.rot, (dx as f64).hypot(dz as f64) as i32, [pj.x.0>>16, pj.y.0>>16, pj.z.0>>16]);
        }
        for o in &m.objetos {
            let Some(d) = esc.objetos.get(usize::from(o.def)) else { continue };
            if d.arma_fija.is_none() { continue; }
            let g = m.entidades.get(o.entidad).unwrap();
            let dx = (g.pos.x.0 >> 16) - (pj.x.0 >> 16);
            let dz = (g.pos.z.0 >> 16) - (pj.z.0 >> 16);
            println!("{id}: arma fija en {:?} rot {:?}, a {} del inicio {:?}", [g.pos.x.0>>16, g.pos.y.0>>16, g.pos.z.0>>16], g.rot, ((dx as f64).hypot(dz as f64)) as i32, [pj.x.0>>16, pj.y.0>>16, pj.z.0>>16]);
        }
    }
}

/// `fija conducir <imagen> <base.opgrab> <salida.opgrab>`: la grabación de `base` (su arranque) con el
/// jugador llevado hasta la ametralladora fija de 9_4: la toca sin la acción, se sube, gira y dispara, se baja
/// y la vuelve a tocar.
pub fn conducir(a: &[String]) {
    use sim::{accion, Comando};
    let mut disco = disc::open_path(Path::new(&a[2])).unwrap();
    let base = sim::Grabacion::from_bytes(&std::fs::read(&a[3]).unwrap()).unwrap();
    let arr = base.arranque.clone();
    let o = &arr.partida;
    let nivel = game::nivel::cargar_con(&mut disco, &arr.nivel, o.armas, o.personajes).unwrap();
    let esc = game::escenario::escenario(&nivel);
    let mut m = game::partida::crear(&nivel, &arr);
    let mut g = sim::Grabacion::new(arr.clone());
    let gun = esc.objetos.iter().find(|d| d.arma_fija.is_some()).unwrap().pos;
    let (gx, gz) = (i32::from(gun[0]), i32::from(gun[2]));
    let mut camino = ruta(&m, &esc, (gx, gz - 260), (gx, gz));
    let mut atasco = (0i32, 0i32, 0u32);
    println!("camino: {camino:?}");
    let mut wp = 0usize;
    // Fases: (punto al que ir, o None) y lo que se hace al llegar.
    let mut fase = 0;
    let mut espera = 0;
    let mut previo = Comando::default();
    for paso in 0..1800usize {
        let e = m.entidad_jugador(0).unwrap();
        let (px, pz) = (e.pos.x.0 >> 16, e.pos.z.0 >> 16);
        let yaw = e.rot[1].unidades() & 4095;
        let j = &m.jugadores[0];
        let mut c = Comando::default();
        let ir = |tx: i32, tz: i32, c: &mut Comando, cerca: i32| -> bool {
            let (dx, dz) = (tx - px, tz - pz);
            if (dx as f64).hypot(dz as f64) < cerca as f64 {
                return true;
            }
            let quiero = ((dx as f64).atan2(dz as f64) / std::f64::consts::TAU * 4096.0).round() as i32 & 4095;
            let err = ((quiero - yaw + 2048) & 4095) - 2048;
            if err.abs() > 60 {
                c.girar = if err > 0 { 127 } else { -127 };
                if err.abs() < 400 { c.andar = 127; }
            } else {
                c.andar = 127;
            }
            false
        };
        let encarar = |quiero: i32, c: &mut Comando| -> bool {
            let err = ((quiero - yaw + 2048) & 4095) - 2048;
            if err.abs() > 40 { c.girar = if err > 0 { 127 } else { -127 }; false } else { true }
        };
        match fase {
            // Hasta detrás del arma, a 260.
            0 => {
                if (px - atasco.0).abs() + (pz - atasco.1).abs() > 30 { atasco = (px, pz, 0) } else { atasco.2 += 1 }
                if atasco.2 > 8 && j.muerte == 0 {
                    camino = ruta(&m, &esc, (gx, gz - 260), (gx, gz));
                    println!("paso {paso}: nueva ruta {camino:?}");
                    wp = 0;
                    atasco.2 = 0;
                }
                while wp < camino.len() && ir(camino[wp].0, camino[wp].1, &mut Comando::default(), 90) { wp += 1; }
                if wp >= camino.len() { if ir(gx, gz - 260, &mut c, 60) { fase = 1 } } else { ir(camino[wp].0, camino[wp].1, &mut c, 90); }
            }
            1 => if encarar(0, &mut c) { fase = 2; espera = 0 },
            // Hacia ella sin la acción: la toca.
            2 => { c.andar = 127; espera += 1; if espera > 25 { fase = 3; espera = 0 } }
            // Parado un rato tocándola.
            3 => { espera += 1; if espera > 10 { fase = 4; espera = 0 } }
            // La acción: se sube.
            4 => { if espera % 2 == 0 { c.acciones = accion::USAR } espera += 1; if j.montado.is_some() || espera > 20 { fase = 5; espera = 0 } }
            // Subido: gira y dispara.
            5 => { espera += 1; c.girar = if espera < 30 { 127 } else if espera < 60 { -127 } else { 0 }; if (60..90).contains(&espera) { c.acciones = accion::DISPARAR } if espera > 100 { fase = 6; espera = 0 } }
            // Se baja.
            6 => { if espera == 0 { c.acciones = accion::USAR } espera += 1; if espera > 15 { fase = 7; espera = 0 } }
            // Atrás y otra vez hacia ella sin la acción.
            7 => { espera += 1; c.andar = if espera < 15 { -127 } else { 127 }; if espera > 45 { fase = 8; espera = 0 } }
            // Se va hacia atrás y se queda.
            _ => { espera += 1; if espera < 30 { c.andar = -127 } }
        }
        let _ = previo;
        previo = c;
        if (120..260).contains(&paso) || paso % 10 == 0 || j.montado.is_some() != m.jugadores[0].montado.is_some() {
            println!("paso {paso} fase {fase} pos {px},{pz} yaw {yaw} montado {} causa {} vida {}", j.montado.is_some(), j.causa, j.vida >> 16);
        }
        m.paso(&esc, &[c]);
        g.comandos.push(vec![c]);
    }
    std::fs::write(&a[4], g.to_bytes()).unwrap();
}

/// Busca en anchura una ruta de `desde` a cerca de `meta` (x, z) probando cada tramo con la simulación:
/// el jugador puesto en el nodo, mirando a uno de 8 rumbos, anda 10 pasos.
pub fn ruta(m0: &sim::Mundo, esc: &sim::escenario::Escenario, meta: (i32, i32), evitar: (i32, i32)) -> Vec<(i32, i32)> {
    use sim::fijo::{Angulo, Fx, Vec3Fx};
    use std::collections::{HashMap, VecDeque};
    let celda = |x: i32, z: i32| (x.div_euclid(120), z.div_euclid(120));
    let p0 = m0.entidad_jugador(0).unwrap().pos;
    let h = m0.jugadores[0].entidad;
    let mut vistos: HashMap<(i32, i32), (Vec3Fx, Option<(i32, i32)>)> = HashMap::new();
    let c0 = celda(p0.x.0 >> 16, p0.z.0 >> 16);
    vistos.insert(c0, (p0, None));
    let mut cola = VecDeque::from([c0]);
    let mut fin = None;
    let mut probados = 0;
    while let Some(c) = cola.pop_front() {
        let (p, _) = vistos[&c];
        let (x, z) = (p.x.0 >> 16, p.z.0 >> 16);
        if ((x - meta.0) as f64).hypot((z - meta.1) as f64) < 150.0 {
            fin = Some(c);
            break;
        }
        for k in 0..8 {
            let yaw = k * 512;
            let mut m = m0.clone();
            {
                let e = m.entidades.get_mut(h).unwrap();
                e.pos = p;
                e.rot[1] = Angulo::de_unidades(yaw);
            }
            for _ in 0..10 {
                m.paso(esc, &[sim::Comando { andar: 127, ..Default::default() }]);
            }
            probados += 1;
            let q = m.entidad_jugador(0).unwrap().pos;
            let (qx, qz) = (q.x.0 >> 16, q.z.0 >> 16);
            let dy = ((q.y.0 >> 16) - (p.y.0 >> 16)).abs();
            let choca = (0..=10).any(|t| {
                let (sx, sz) = (x + (qx - x) * t / 10, z + (qz - z) * t / 10);
                ((sx - evitar.0) as f64).hypot((sz - evitar.1) as f64) < 170.0
            });
            if choca || ((qx - x) as f64).hypot((qz - z) as f64) < 120.0 || dy > 200 || m.jugadores[0].muerte > 0 {
                continue;
            }
            let cq = celda(qx, qz);
            if !vistos.contains_key(&cq) {
                vistos.insert(cq, (Vec3Fx::new(Fx(q.x.0), Fx(q.y.0), Fx(q.z.0)), Some(c)));
                cola.push_back(cq);
            }
        }
        if probados > 20000 { break; }
    }
    eprintln!("ruta: {} nodos, {probados} tramos, {}", vistos.len(), if fin.is_some() { "llega" } else { "NO llega" });
    let mut r = Vec::new();
    let mut c = fin;
    while let Some(k) = c {
        let (p, prev) = vistos[&k];
        r.push((p.x.0 >> 16, p.z.0 >> 16));
        c = prev;
    }
    r.reverse();
    r
}

/// `fija tramo <imagen> <base.opgrab> <prefijo.opgrab> <salida.opgrab> <x> <y> <z> <yaw> <fase> <m>`: los
/// comandos del prefijo y `m` más, sacados con el jugador del port puesto donde lo dejó el nativo (posición
/// 16.16, guiñada de la vista 16.16) y llevado por la ruta hasta detrás del arma (fase 0) y a mirarla (fase 1).
/// Escribe la fase en la que acaba.
pub fn tramo(a: &[String]) {
    use sim::fijo::{Angulo, Fx, Vec3Fx};
    use sim::Comando;
    let mut disco = disc::open_path(Path::new(&a[2])).unwrap();
    let base = sim::Grabacion::from_bytes(&std::fs::read(&a[3]).unwrap()).unwrap();
    let mut g = if a[4] == "-" { sim::Grabacion::new(base.arranque.clone()) } else { sim::Grabacion::from_bytes(&std::fs::read(&a[4]).unwrap()).unwrap() };
    let n = |k: usize| a[k].parse::<i64>().unwrap() as i32;
    let (x, y, z, yaw, mut fase, mm) = (n(6), n(7), n(8), n(9), n(10), n(11));
    let arr = g.arranque.clone();
    let o = &arr.partida;
    let nivel = game::nivel::cargar_con(&mut disco, &arr.nivel, o.armas, o.personajes).unwrap();
    let esc = game::escenario::escenario(&nivel);
    let mut m = game::partida::crear(&nivel, &arr);
    for c in &g.comandos { m.paso(&esc, c); }
    let gun = esc.objetos.iter().find(|d| d.arma_fija.is_some()).unwrap().pos;
    let (gx, gz) = (i32::from(gun[0]), i32::from(gun[2]));
    let h = m.jugadores[0].entidad;
    if x != 0 || z != 0 {
        let e = m.entidades.get_mut(h).unwrap();
        e.pos = Vec3Fx::new(Fx(x), Fx(y), Fx(z));
        e.rot[1] = Angulo(yaw & 0x0FFF_FFFF);
    }
    // La ruta, desde aquí (con el arma ya en el mundo si se ha creado), evitando el arma.
    let camino = if fase == 0 { ruta(&m, &esc, (gx, gz - 260), (gx, gz)) } else { Vec::new() };
    let mut wp = 0usize;
    for _ in 0..mm {
        let e = m.entidad_jugador(0).unwrap();
        let (px, pz) = (e.pos.x.0 >> 16, e.pos.z.0 >> 16);
        let yw = e.rot[1].unidades() & 4095;
        let ir = |tx: i32, tz: i32, c: &mut Comando, cerca: i32| -> bool {
            let (dx, dz) = (tx - px, tz - pz);
            if (dx as f64).hypot(dz as f64) < cerca as f64 { return true; }
            let quiero = ((dx as f64).atan2(dz as f64) / std::f64::consts::TAU * 4096.0).round() as i32 & 4095;
            let err = ((quiero - yw + 2048) & 4095) - 2048;
            if err.abs() > 60 { c.girar = if err > 0 { 127 } else { -127 }; if err.abs() < 400 { c.andar = 127; } } else { c.andar = 127; }
            false
        };
        let mut c = Comando::default();
        match fase {
            0 => {
                while wp < camino.len() && ir(camino[wp].0, camino[wp].1, &mut Comando::default(), 90) { wp += 1; }
                if wp >= camino.len() { if ir(gx, gz - 260, &mut c, 60) { fase = 1 } } else { ir(camino[wp].0, camino[wp].1, &mut c, 90); }
            }
            _ => {
                let err = ((0 - yw + 2048) & 4095) - 2048;
                if err.abs() > 40 { c.girar = if err > 0 { 127 } else { -127 } } else { fase = 2 }
            }
        }
        if fase == 2 { break; }
        m.paso(&esc, &[c]);
        g.comandos.push(vec![c]);
    }
    std::fs::write(&a[5], g.to_bytes()).unwrap();
    println!("FASE {fase} PASOS {}", g.comandos.len());
}

/// `fija final <prefijo.opgrab> <salida.opgrab> <total>`: tras mirar al arma desde detrás, la toca sin la
/// acción, se sube, gira y dispara, se baja, la vuelve a tocar y se queda; hasta `total` pasos.
pub fn final_(a: &[String]) {
    use sim::{accion, Comando};
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[2]).unwrap()).unwrap();
    let total: usize = a[4].parse().unwrap();
    let mut t = 0i32;
    while g.comandos.len() < total {
        let mut c = Comando::default();
        match t {
            0..=24 => c.andar = 127,
            25..=34 => {}
            35 => c.acciones = accion::USAR,
            36..=54 => {}
            55..=84 => c.girar = 127,
            85..=114 => c.girar = -127,
            115..=144 => c.acciones = accion::DISPARAR,
            _ => {}
        }
        t += 1;
        g.comandos.push(vec![c]);
    }
    std::fs::write(&a[3], g.to_bytes()).unwrap();
}

/// `fija comandos <grabacion> <desde> <hasta>`: los comandos del jugador 0 en esos pasos.
pub fn comandos(a: &[String]) {
    let g = sim::Grabacion::from_bytes(&std::fs::read(&a[2]).unwrap()).unwrap();
    let (d, h): (usize, usize) = (a[3].parse().unwrap(), a[4].parse().unwrap());
    for p in d..=h {
        if let Some(c) = g.comandos.get(p).and_then(|cs| cs.first()) {
            println!("{p}: {c:?}");
        }
    }
}
