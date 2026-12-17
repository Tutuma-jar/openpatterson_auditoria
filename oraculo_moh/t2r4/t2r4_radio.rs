
/// Provisional (T2R4): el radio del otro jugador frente al nativo, con el estado del port antes del paso
/// (lo que compara `radio_del_otro_jugador_en_la_mira`) y después de su `paso` (lo que ve la mira real del
/// port, que corre tras `armas.animar` de todos los jugadores).
#[test]
fn t2r4_radio_antes_y_despues() {
    const OBJ_PLAYER: i64 = 0x1;
    let esferas = vectores_mira("Obj_TraceSphere");
    let Some(v) = esferas.get("2p_12_1") else { return };
    let Some(mut disco) = disco() else { return };
    let ruta =
        Path::new(env!("CARGO_MANIFEST_DIR")).join("../../grabaciones/oraculo/level2p_12_1.opgrab");
    let g = sim::Grabacion::from_bytes(&std::fs::read(&ruta).unwrap()).unwrap();
    let mut por_paso: BTreeMap<u32, Vec<(Vec3Fx, i64)>> = BTreeMap::new();
    for l in &v.llamadas {
        if l.desde.as_deref() == Some("Player_UpdateAim")
            && campo(l, "obj.flags", false) & OBJ_PLAYER != 0
        {
            por_paso.entry(l.paso).or_default().push((
                campo_fx(l, "obj.pos", false),
                campo(l, "obj.boundRadius", false),
            ));
        }
    }
    let o = &g.arranque.partida;
    let mut nivel =
        game::nivel::cargar_con(&mut disco, &g.arranque.nivel, o.armas, o.personajes).unwrap();
    let mut mundo = game::partida::crear(&nivel, &g.arranque);
    let mut esc = game::escenario::escenario(&nivel);
    let (mut n, mut mal_antes, mut mal_despues, mut cambios) = (0, 0, 0, 0);
    for (i, c) in g.comandos.iter().enumerate() {
        let antes: Vec<i32> = mundo.jugadores.iter().map(|j| j.armas.radio_limites).collect();
        let pos_antes: Vec<_> = mundo.jugadores.iter().map(|j| mundo.entidades.get(j.entidad).unwrap().pos).collect();
        mundo.paso(&esc, c);
        let despues: Vec<i32> = mundo.jugadores.iter().map(|j| j.armas.radio_limites).collect();
        for k in 0..antes.len() {
            if antes[k] != despues[k] {
                cambios += 1;
                eprintln!("T2R4 paso {}: el port cambia el radio del jugador {k}: {} -> {}", i + 1, antes[k], despues[k]);
            }
        }
        if let Some(es) = por_paso.get(&(i as u32 + 1)) {
            for &(pos, radio) in es {
                let d = |a: Fx, b: Fx| (i64::from(a.0 >> 16) - i64::from(b.0 >> 16)).abs();
                let k = (0..pos_antes.len())
                    .min_by_key(|&k| d(pos_antes[k].x, pos.x) + d(pos_antes[k].z, pos.z))
                    .unwrap();
                n += 1;
                if i64::from(antes[k]) != radio {
                    mal_antes += 1;
                    eprintln!("T2R4 paso {}: jugador {k} (mira el {}) nativo {radio} port antes {}", i + 1, 1 - k, antes[k]);
                }
                if i64::from(despues[k]) != radio {
                    mal_despues += 1;
                    eprintln!("T2R4 paso {}: jugador {k} (mira el {}) nativo {radio} port después {}", i + 1, 1 - k, despues[k]);
                }
            }
        }
        game::partida::seguir(&mut disco, &g.arranque, &mut nivel, &mut esc, &mut mundo).unwrap();
    }
    eprintln!("T2R4 radio: {n} esferas; distintas con el estado de antes {mal_antes}, con el de después {mal_despues}; cambios de radio en el port {cambios}");
}
