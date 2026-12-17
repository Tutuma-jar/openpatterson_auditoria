# E1-E8 otra vez, cambiando el juego (5.ª revisión de T5). Prueba "sim:<filtro>" corre las de sim.
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import mut

E = mut.E
ME = [
    ("e1_caja_con_rot", E, "fn rumbo_junto_a(c: &Cuerpo, caja: [i16; 3], normal: [i16; 3]) -> i32 {\n    let m = rot_yxz(angulos(c.rot_matriz));", "fn rumbo_junto_a(c: &Cuerpo, caja: [i16; 3], normal: [i16; 3]) -> i32 {\n    let m = rot_yxz(angulos(c.rot));", ["sim:el_lado_de_la_caja_va_con_la_matriz"]),
    ("e2_rumbo_menos1", E, "                    let g = ratan2(v[0], v[2]);", "                    let g = ratan2(v[0], v[2]) - 1;", ["enemy_set_attachments"]),
    ("e3_suelta_de_los_pies", E, "                    let p = pieza.unwrap_or_else(|| unidades(self.c.pos));", "                    let p = pieza.filter(|_| false).unwrap_or_else(|| unidades(self.c.pos));", ["enemy_set_attachments"]),
    ("e5_frente_sin_cabeceo", E, "proyectil::direccion(o.rot_y >> 16, o.cabeceo >> 16)", "proyectil::direccion(o.rot_y >> 16, 0)", ["attachment_launch"]),
    ("x10_bala_dano_mitad", mut.P, "        clase,\n        dano: p.dano,\n        tipo: tipo_de(p),", "        clase,\n        dano: p.dano / 2,\n        tipo: tipo_de(p),", ["enemy_on_damage"]),
    ("x11_bala_dano_mas1", mut.P, "        clase,\n        dano: p.dano,\n        tipo: tipo_de(p),", "        clase,\n        dano: p.dano + 0x1_0000,\n        tipo: tipo_de(p),", ["enemy_on_damage"]),
    ("e7_umbral_vel_y", E, "let y = if d > 2000 { -0x23_0000 } else { -0x1E_0000 };", "let y = if d > 2500 { -0x23_0000 } else { -0x1E_0000 };", ["enemy_set_attachments"]),
]

if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        for n, f, v, _, _ in ME:
            print(n, mut.leer(f).count(v))
        sys.exit()
    r = open(os.path.join(mut.L, "resumen_e.txt"), "a", encoding="utf-8")
    for nombre, f, viejo, nuevo, pruebas in ME:
        s = mut.leer(f)
        if s.count(viejo) != 1:
            r.write(f"{nombre} MUTACION_MAL\n"); r.flush(); continue
        open(os.path.join(mut.W, f), "w", encoding="utf-8", newline="").write(s.replace(viejo, nuevo))
        for t in pruebas:
            log = os.path.join(mut.L, f"{nombre}__{t.replace(':', '_')}.log")
            if t.startswith("sim:"):
                cmd = ["cargo", "test", "--release", "-p", "sim", "--lib", "--", t[4:]]
            else:
                cmd = ["cargo", "test", "--release", "-p", "oraculo", "--test", "t5_m03", "--", "--nocapture",
                       "--test-threads=1", "--exact", t]
            with open(log, "w", encoding="utf-8") as lf:
                lf.write(f"# {f}\n# - {viejo!r}\n# + {nuevo!r}\n"); lf.flush()
                c = subprocess.run(cmd, cwd=mut.W, env=mut.ENV, stdout=lf, stderr=subprocess.STDOUT)
            r.write(f"{nombre} {t} {c.returncode}\n"); r.flush()
        subprocess.run(["git", "checkout", "--", "."], cwd=mut.W)
    st = subprocess.run(["git", "status", "--short"], cwd=mut.W, capture_output=True, text=True).stdout
    r.write(f"status: {st!r}\nFIN\n")
