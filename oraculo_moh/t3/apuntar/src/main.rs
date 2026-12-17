//! `apuntar ENTRADA SALIDA`: la grabación con el jugador 0 apuntando (R2) y moviendo la mira entre los pasos
//! 60 y 700, para comparar la mira (`crossX/Y`, `crossRange`, `zoom`) con el nativo. `apuntar ENTRADA SALIDA andar`
//! añade, entre los pasos 630 y 690, el stick izquierdo con triángulo (sube y baja la mira: `PlayerAxisWith`).
//! `apuntar ENTRADA SALIDA stick`: lo mismo, con el stick izquierdo sin triángulo.
//! `apuntar ENTRADA SALIDA lanzar`: 400 pasos quieto; cambia a la ranura siguiente (círculo, paso 60), apunta (R2,
//! pasos 120 a 260) y, entre 150 y 230, el stick izquierdo al tope sin triángulo (`PlayerAxisWithFlag`).
//! `apuntar ENTRADA SALIDA migrar`: el stick al tope de ±127 a ±126 (`mando::STICK_MAX`), en todos los jugadores.
use sim::accion;

fn migrar(g: &mut sim::Grabacion) {
    let mut n = 0;
    for (paso, cs) in g.comandos.iter_mut().enumerate() {
        for (j, c) in cs.iter_mut().enumerate() {
            if sim::mando::pad(c).is_ok() {
                continue;
            }
            let tri = c.tiene(accion::SALTAR);
            if tri && c.andar.unsigned_abs() >= 127 {
                c.andar = c.andar.signum() * 126;
            }
            if !tri && c.mirar.unsigned_abs() >= 127 {
                c.mirar = c.mirar.signum() * 126;
            }
            sim::mando::pad(c).unwrap_or_else(|e| panic!("paso {paso} jugador {j}: {c:?}: {e}"));
            n += 1;
        }
    }
    eprintln!("{n} comandos migrados");
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    if a.get(3).is_some_and(|x| x == "migrar") {
        let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
        migrar(&mut g);
        std::fs::write(&a[2], g.to_bytes()).unwrap();
        return;
    }
    if a.get(3).is_some_and(|x| x == "lanzar") {
        let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
        g.comandos.truncate(400);
        for (paso, cs) in g.comandos.iter_mut().enumerate() {
            let mut n = sim::Comando::default();
            if paso == 60 {
                n.acciones |= accion::ENFUNDAR;
            }
            if (120..260).contains(&paso) {
                n.acciones |= accion::APUNTAR;
            }
            n.andar = match paso {
                150..=189 => 126,
                190..=229 => -126,
                _ => 0,
            };
            cs[0] = n;
        }
        std::fs::write(&a[2], g.to_bytes()).unwrap();
        return;
    }
    let mut g = sim::Grabacion::from_bytes(&std::fs::read(&a[1]).unwrap()).unwrap();
    for (paso, cs) in g.comandos.iter_mut().enumerate() {
        let Some(c) = cs.get_mut(0) else { continue };
        if !(60..700).contains(&paso) {
            continue;
        }
        let mut n = sim::Comando::default();
        let p = paso as i32;
        // Apunta, salvo un rato entre 340 y 360; mira libre (vuelve al centro) entre 300 y 330.
        if !(340..360).contains(&p) {
            n.acciones |= accion::APUNTAR;
        }
        if (300..330).contains(&p) {
            n.acciones |= accion::APUNTAR_LIBRE;
        }
        n.girar = match p {
            60..=99 => 127,
            100..=179 => -127,
            360..=459 => 127,
            520..=600 => -127,
            _ => 0,
        };
        n.mirar = match p {
            200..=229 => 127,
            230..=289 => -127,
            460..=500 => 127,
            _ => 0,
        };
        // Mirar con la cruceta pide triángulo (salta): sin él, `mando::pad` lo da por el stick, que el port lee
        // lineal (divergencia «Ejes analógicos lineales»).
        if n.mirar != 0 {
            n.acciones |= accion::SALTAR;
        }
        // El stick al tope: ±126 (`mando::STICK_MAX`; ±127 es la cruceta).
        if a.get(3).is_some_and(|x| x == "andar") && (630..690).contains(&p) {
            n.acciones |= accion::SALTAR;
            n.andar = if p < 655 { 126 } else { -126 };
        }
        if a.get(3).is_some_and(|x| x == "stick") && (630..690).contains(&p) {
            n.andar = if p < 655 { 126 } else { -126 };
        }
        if (400..420).contains(&p) || (610..615).contains(&p) {
            n.acciones |= accion::DISPARAR;
        }
        *c = n;
    }
    std::fs::write(&a[2], g.to_bytes()).unwrap();
}
