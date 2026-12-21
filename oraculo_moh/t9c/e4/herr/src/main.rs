//! hacer_grab PLANTILLA.opgrab ENTRADA.txt SALIDA.opgrab
//! La entrada del nativo («BBBB [ejes] | BBBB [ejes]» por paso, # comentarios) pasada a comandos del port con
//! `sim::mando::comando`, con el arranque de la plantilla.
use sim::mando::{self, Pad};
fn pad(t: &str) -> Pad {
    let v: Vec<u8> = t.split_whitespace().skip(1).map(|x| u8::from_str_radix(x, 16).unwrap()).collect();
    let b = u16::from_str_radix(t.split_whitespace().next().unwrap(), 16).unwrap();
    let mut p = Pad { botones: b, ejes: [mando::CENTRO; 4] };
    for (k, x) in v.iter().enumerate().take(4) {
        p.ejes[k] = *x;
    }
    p
}
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    g.comandos.clear();
    // ARMAS=k: el juego de armas de la partida.
    if let Ok(k) = std::env::var("ARMAS") {
        g.arranque.partida.armas = k.parse().unwrap();
    }
    // SEMILLA=n: la semilla del arranque (la del piloto, que corre el nativo con --semilla).
    if let Ok(k) = std::env::var("SEMILLA") {
        g.arranque.semilla = k.parse().unwrap();
    }
    for l in std::fs::read_to_string(&a[2]).unwrap().lines() {
        let l = l.trim();
        if l.is_empty() || l.starts_with('#') {
            continue;
        }
        let (n, l) = match l.split_once('*') {
            Some((n, r)) if !n.contains('|') => (n.trim().parse().unwrap(), r),
            _ => (1usize, l),
        };
        let c: Vec<sim::Comando> = l.split('|').map(|s| mando::comando(&pad(s.trim()))).collect();
        for _ in 0..n {
            g.comandos.push(c.clone());
        }
    }
    std::fs::write(&a[3], g.to_bytes()).unwrap();
    eprintln!("{} pasos, {:?}", g.comandos.len(), g.arranque.partida);
}
