fn t4r3_set_on_obj_sujeto() {
    let mut niveles = game::campana::niveles();
    niveles.extend((1..=7).map(|i| format!("12_{i}")));
    let mut hist: std::collections::BTreeMap<String, usize> = Default::default();
    for id in &niveles {
        let n = nivel(id);
        for m in n.modelos.values() {
            let a = Animador::new(m, 64);
            let progs: Vec<Vec<u32>> = m
                .programas
                .iter()
                .map(|p| p.ordenes.clone())
                .chain(a.disparadores_modelo.iter().map(|d| d.orden.clone()))
                .collect();
            for p in &progs {
                for (i, &w) in p.iter().enumerate() {
                    if w >> 24 != 0x1F {
                        continue;
                    }
                    let mask = (w >> 16) & 0xFF;
                    let g = |k: usize| p.get(i + k).copied().unwrap_or(0) as i32;
                    let clave = format!(
                        "qry {} mask {mask:#x} tipo {} sujeto {}{}",
                        w & 0xFF,
                        g(2),
                        if mask & 8 != 0 { "var " } else { "" },
                        g(3)
                    );
                    *hist.entry(clave).or_default() += 1;
                }
            }
        }
    }
    for (k, v) in &hist {
        eprintln!("T4R3 0x1f {k}: {v}");
    }
}
