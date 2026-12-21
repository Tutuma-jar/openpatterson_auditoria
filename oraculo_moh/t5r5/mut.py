# Mutaciones del juego (crates/sim, crates/game) para la 5.ª revisión de T5. Nunca toca la prueba.
# Uso: python mut.py [check]   (check: solo cuenta apariciones, no corre nada)
import os, subprocess, sys

W = "C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R5_wt"
L = "C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r5/mut"
E = "crates/sim/src/enemigo.rs"
MU = "crates/sim/src/mundo.rs"
P = "crates/sim/src/proyectil.rs"
RC = "crates/sim/src/recogible.rs"
A = "crates/sim/src/acople.rs"
R = "crates/sim/src/rand.rs"
J = "crates/sim/src/jugador.rs"
GE = "crates/game/src/escenario.rs"

ENV = dict(os.environ)
ENV.update(
    CARGO_BUILD_JOBS="2",
    CARGO_TARGET_DIR="C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_wt",
    OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue",
    ORACULO_VECTORES="C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5",
)

# (nombre, archivo, viejo, nuevo, [pruebas])
M = [
    # E9 / E8: Enemy_AlertStep
    ("a01_no_oye", MU, "enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2)", "!enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2)", ["enemy_alert_step"]),
    ("a02_ojo_dado_al_reves", MU, "Some(ojo) => enemigo::oye_la_voz_desde(", "Some(ojo) => !enemigo::oye_la_voz_desde(", ["enemy_alert_step"]),
    ("a03_ojo_dado_ignorado", MU, "Some(ojo) => enemigo::oye_la_voz_desde(esc, &o.c, ojo, &a.c, a.anim.flags2),", "Some(_ojo) => enemigo::oye_la_voz(esc, &o.c, None, &a.c, a.anim.flags2),", ["enemy_alert_step"]),
    ("a04_desde_el_ojo_al_reves", E, "    let agachado = a_flags2 & obj2::AGACHADO != 0;\n    desde_el_ojo(", "    let agachado = a_flags2 & obj2::AGACHADO != 0;\n    !desde_el_ojo(", ["enemy_alert_step"]),
    ("a05_el_primero", MU, "let b = alerta.otros.pop()?;", "let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0))?;", ["enemy_alert_step"]),
    ("a06_sin_peticion", MU, "enemigos[k].anim.peticion |= enemigo::req::ALERTADO;", "enemigos[k].anim.peticion |= 0;", ["enemy_alert_step"]),
    ("a07_sin_foto", MU, "enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2)", "enemigo::oye_la_voz(esc, &o.c, foto.filter(|_| false), &a.c, a.anim.flags2)", ["enemy_alert_step"]),
    ("a08_alcance_de_b", E, "        a.ia.alcance_vista,\n", "        b.ia.alcance_vista,\n", ["enemy_alert_step"]),
    ("a09_alcance_cuarto", E, "        a.ia.alcance_vista,\n", "        a.ia.alcance_vista / 4,\n", ["enemy_alert_step"]),
    ("a10_alcance_mitad", E, "        a.ia.alcance_vista,\n", "        a.ia.alcance_vista / 2,\n", ["enemy_alert_step"]),
    ("a11_alcance_doble", E, "        a.ia.alcance_vista,\n", "        a.ia.alcance_vista * 2,\n", ["enemy_alert_step"]),
    ("a12_alcance_7fff", E, "        a.ia.alcance_vista,\n", "        0x7FFF,\n", ["enemy_alert_step"]),
    ("a13_sin_agachado", E, "    let agachado = a_flags2 & obj2::AGACHADO != 0;\n    desde_el_ojo(", "    let agachado = a_flags2 & 0 != 0;\n    desde_el_ojo(", ["enemy_alert_step"]),
    ("a14_fov_de_a", E, "        o,\n        b.ia.fov,\n", "        o,\n        a.ia.fov.wrapping_add(0),\n", ["enemy_alert_step"]),
    ("a15_fov_lleno", E, "        o,\n        b.ia.fov,\n", "        o,\n        0x800,\n", ["enemy_alert_step"]),
    # Enemy_AlertOthers
    ("b01_cola_sin_rev", E, "    otros\n        .iter()\n        .rev()\n        .filter(|o| {", "    otros\n        .iter()\n        .filter(|o| {", ["enemy_alert_others"]),
    ("b02_cola_de_4", E, "        .take(5)", "        .take(4)", ["enemy_alert_others"]),
    # Hueco 1: los tiros
    ("j01_temblor_mas1", E, "x.wrapping_add(rand.con_signo(i32::from(s as i16)) << 16)", "x.wrapping_add((rand.con_signo(i32::from(s as i16)) + 1) << 16)", ["inl_jitter", "enemy_fire"]),
    ("j02_cabeceo_al_reves", E, "        self.cabeceo += cabeceo;", "        self.cabeceo -= cabeceo;", ["enemy_fire"]),
    ("j03_guinada_sin_temblor", E, "        let g = con_temblor(self.guinada << 16, s, rand);\n        self.desviar((c >> 16) - self.cabeceo, (g >> 16) - self.guinada);", "        let g = con_temblor(self.guinada << 16, s, rand);\n        self.desviar((c >> 16) - self.cabeceo, ((g >> 16) - self.guinada) * 0);", ["enemy_fire"]),
    # Hueco 2: las voces
    ("v01_disparo_medio_volumen", E, "Some(self.yo), self.c.pos, 0x1_0000)\n            .tono(0x1_0000, 0x1800)", "Some(self.yo), self.c.pos, 0x8000)\n            .tono(0x1_0000, 0x1800)", ["enemy_fire"]),
    ("v02_disparo_otro_tono", E, "            .tono(0x1_0000, 0x1800)\n            .alcance(alcance);", "            .tono(0x1_0000, 0x1000)\n            .alcance(alcance);", ["enemy_fire"]),
    ("v03_culatazo_medio_volumen", P, "Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000)", "Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x1_0000)", ["enemy_on_damage", "dog_on_damage"]),
    ("v04_casco_medio_volumen", E, "let s = Sonido::new(0, n, Some(self.entidad), self.c.pos, 0x2_0000);", "let s = Sonido::new(0, n, Some(self.entidad), self.c.pos, 0x1_0000);", ["enemy_on_damage"]),
    ("v05_culatazo_otra_muestra", P, "Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000)", "Sonido::new(0, snd0::CULATAZO + 1, Some(en.entidad), en.c.pos, 0x2_0000)", ["enemy_on_damage", "dog_on_damage"]),
    # Hueco 3 y las tres que pasan
    ("d01_causante_mas1", E, "        None => dano,", "        None => dano + 1,", ["enemy_on_damage"]),
    ("d02_pieza_no_golpe_con_dano", E, "        Some(_) => 0,", "        Some((_, d)) => d,", ["enemy_on_damage", "dog_on_damage"]),
    ("x01_explosion_medio_dano", P, "        dano: ex.dano,\n        tipo: crate::enemigo::tipo::EXPLOSION,", "        dano: ex.dano / 2,\n        tipo: crate::enemigo::tipo::EXPLOSION,", ["enemy_on_damage"]),
    ("x02_explosion_sin_pieza", P, "        centro,\n        con_pieza: true,\n        arma: ex.arma,", "        centro,\n        con_pieza: false,\n        arma: ex.arma,", ["enemy_on_damage"]),
    ("x03_explosion_dano_0", P, "        dano: ex.dano,\n        tipo: crate::enemigo::tipo::EXPLOSION,", "        dano: 0,\n        tipo: crate::enemigo::tipo::EXPLOSION,", ["enemy_on_damage"]),
    ("x04_explosion_otro_sitio", P, "        dir: [0, 0, 0x1000],\n        origen: unidades(ex.pos),", "        dir: [0, 0, 0x1000],\n        origen: unidades(ex.pos).map(|v| v + 300),", ["enemy_on_damage"]),
    ("x05_piezas_sin_gastar", P, "    for p in piezas.iter_mut() {\n        if es_golpe(p.clase) {\n            p.clase = parte::GASTADA;", "    for p in piezas.iter_mut() {\n        if es_golpe(p.clase) {\n            p.clase = p.clase;", ["enemy_on_damage", "dog_on_damage"]),
    ("x06_pieza_sin_normal", P, "        p.clase = parte::NORMAL;\n    }\n    Some(sonido)", "        p.clase = p.clase;\n    }\n    Some(sonido)", ["enemy_on_damage"]),
    ("x07_bala_de_actor", P, "        de_actor: matches!(p.tirador, Tirador::Enemigo(_)),", "        de_actor: true,", ["enemy_on_damage"]),
    ("x08_bala_desde_pos", P, "        origen: unidades(if granada { p.pos } else { p.previo }),", "        origen: unidades(p.pos),", ["enemy_on_damage"]),
    ("x09_bala_tipo_enemigo", P, "        (_, Tirador::Enemigo(_)) => tipo::BALA_ENEMIGA,", "        (_, Tirador::Enemigo(_)) => tipo::BALA,", ["enemy_on_damage"]),
    ("g01_perro_solo_si_herido", P, "(clase == parte::GOLPEA && (perro || en.c.vida != antes))", "(clase == parte::GOLPEA && en.c.vida != antes)", ["dog_on_damage"]),
    ("g02_sin_herido_por", P, "    en.anim.poner_var(evar::HERIDO_POR, obj_tipo::JUGADOR);\n    en.anim.poner_var(evar::PIEZA, ib as i32);", "    en.anim.poner_var(evar::PIEZA, ib as i32);", ["dog_on_damage", "enemy_on_damage"]),
    # HealthPickup_Init
    ("h01_grande_como_botiquin", RC, "SALUD.get(usize::from(clase)).copied()", "SALUD.get(usize::from(clase).min(1)).copied()", ["health_pickup_init"]),
    ("h02_ninguna_salud", RC, "SALUD.get(usize::from(clase)).copied()", "SALUD.get(usize::from(clase) + 8).copied()", ["health_pickup_init"]),
    # Las demás pruebas
    ("s01_envolver", E, "    while a < -0x800 {\n        a += 0x1000;", "    while a < -0x800 {\n        a += 0x1001;", ["angle_wrap"]),
    ("s02_aprox", E, "    c[2] + ((c[0] + c[1]) >> 2)", "    c[2] + ((c[0] + c[1]) >> 1)", ["abs", "vec_approx_len"]),
    ("s03_distancia_xz_enemigo", E, "    (dx >> 16) + (dz >> 16) - (dx.min(dz) >> 17)", "    (dx >> 16) + (dz >> 16) - (dx.max(dz) >> 17)", ["obj_dist_xz"]),
    ("s04_distancia_xz_jugador", J, "    (dx >> 16) + (dz >> 16) - (dx.min(dz) >> 17)", "    (dx >> 16) + (dz >> 16) - (dx.max(dz) >> 17)", ["obj_dist_xz"]),
    ("s05_distancia_explosion", P, "    crate::enemigo::distancia_xz(pos, centro)\n}", "    crate::enemigo::distancia_xz(pos, centro) + 1\n}", ["obj_dist_xz"]),
    ("s06_cuadrante", E, "    let ang = ratan2(a[0], a[2]);\n    let mut r = c.rot[1];", "    let ang = ratan2(a[0], a[2]) + 1;\n    let mut r = c.rot[1];", ["obj_quadrant_of"]),
    ("s07_con_signo", R, "            self.hasta(r.wrapping_mul(2)) - r", "            self.hasta(r.wrapping_mul(2)) - r + 1", ["inl_rand_signed"]),
    ("s08_rafaga", GE, "            rafaga: i32::from(w.burst),", "            rafaga: i32::from(w.burst) + 1,", ["inl_enemy_weapon"]),
    ("s09_clase_recogible", RC, "            .position(|c| c.tipo == tipo)\n            .map(|i| i as u8)", "            .position(|c| c.tipo == tipo)\n            .map(|i| (i as u8).wrapping_add(1))", ["pickup_find_kind"]),
    ("s10_angulos", A, "                ratan2(m(2, 0), m(2, 2)) << 16,", "                ratan2(m(2, 2), m(2, 0)) << 16,", ["matrix_to_angles"]),
    ("s11_lanzar_botes", A, "        self.max_botes = d.botes;", "        self.max_botes = d.botes + 1;", ["attachment_launch"]),
    ("s12_caer_gravedad", A, "        self.vel[1] = (self.vel[1] + self.gravedad).min(CAIDA_MAX);", "        self.vel[1] = (self.vel[1] - self.gravedad).min(CAIDA_MAX);", ["attachment_fall", "enemy_update_attachments"]),
    ("s13_retroceso", E, "    dist -= dist >> 2;", "    dist -= dist >> 3;", ["bullet_pull_back"]),
    ("s14_colocar_pos", A, "        self.pos = std::array::from_fn(|k| (w[k] + base[k]) << 16);", "        self.pos = std::array::from_fn(|k| (w[k] + base[k] + 1) << 16);", ["attachment_place", "enemy_place_attachment"]),
    ("s15_nube_vida", E, "                vida: VIDA_NUBE,", "                vida: VIDA_NUBE - 1,", ["dust_puff_add"]),
    ("s16_polvo_gris", E, "                n.gris -= n.gris >> 3;", "                n.gris -= n.gris >> 2;", ["dust_puffs_update"]),
    ("s17_probar_alto", E, "            self.c.alto >> 1\n        };\n        let ay", "            self.c.alto >> 2\n        };\n        let ay", ["obj_probe_move"]),
    ("s18_punto_az", E, "                (-1, 1) | (1, 2) => {\n                    az = 100;", "                (-1, 1) | (1, 2) => {\n                    az = 101;", ["ai_set_scene_point"]),
    ("s19_alcance_cerca", E, "                let c = self.c.ia.alcance_vista / 3;", "                let c = self.c.ia.alcance_vista / 4;", ["enemy_set_range_vars"]),
    ("s20_alcance_medio", E, "            (s, s >> 1, cerca)", "            (s, s >> 2, cerca)", ["enemy_set_range_vars"]),
    ("s21_lanzar_rapidez", E, "                        rapidez += 5;", "                        rapidez += 6;", ["enemy_set_attachments"]),
    ("s22_junta", E, "                self.c.acoples[i].junta = arg;", "                self.c.acoples[i].junta = arg + 1;", ["enemy_set_attachments"]),
    ("s23_muerto", E, "        let muerto = a.var(evar::VIDA, self) == -1;", "        let muerto = a.var(evar::VIDA, self) == -2;", ["enemy_update_attachments"]),
]


def leer(f):
    return open(os.path.join(W, f), encoding="utf-8").read()


def check():
    ok = True
    for nombre, f, viejo, nuevo, _ in M:
        n = leer(f).count(viejo)
        if n != 1:
            ok = False
            print(f"{nombre}: {n} apariciones en {f}")
    print("check", "OK" if ok else "MAL")
    return ok


def run():
    os.makedirs(L, exist_ok=True)
    r = open(os.path.join(L, "resumen.txt"), "a", encoding="utf-8")
    solo = sys.argv[2:] if len(sys.argv) > 2 else None
    for nombre, f, viejo, nuevo, pruebas in M:
        if solo and not any(nombre.startswith(s) for s in solo):
            continue
        s = leer(f)
        if s.count(viejo) != 1:
            r.write(f"{nombre} MUTACION_MAL\n"); r.flush(); continue
        open(os.path.join(W, f), "w", encoding="utf-8", newline="").write(s.replace(viejo, nuevo))
        for t in pruebas:
            log = os.path.join(L, f"{nombre}__{t}.log")
            with open(log, "w", encoding="utf-8") as lf:
                lf.write(f"# {f}\n# - {viejo!r}\n# + {nuevo!r}\n")
                lf.flush()
                c = subprocess.run(["cargo", "test", "--release", "-p", "oraculo", "--test", "t5_m03", "--",
                                    "--nocapture", "--test-threads=1", "--exact", t],
                                   cwd=W, env=ENV, stdout=lf, stderr=subprocess.STDOUT)
            r.write(f"{nombre} {t} {c.returncode}\n"); r.flush()
        subprocess.run(["git", "checkout", "--", "."], cwd=W)
    st = subprocess.run(["git", "status", "--short"], cwd=W, capture_output=True, text=True).stdout
    r.write(f"status: {st!r}\nFIN\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        check()
    else:
        run()
