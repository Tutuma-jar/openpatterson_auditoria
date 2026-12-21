# Aplica una variante (quita un arreglo de T4) a crates/sim/src/enemigo.rs del worktree T4R.
import sys, pathlib
f = pathlib.Path('C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T4R/crates/sim/src/enemigo.rs')
s = f.read_text(encoding='utf-8')
v = sys.argv[1]
def rep(a, b):
    global s
    assert s.count(a) == 1, (v, a)
    s = s.replace(a, b)
if v == 'f1':
    rep("    let d = |a: Fx, b: Fx| i32::from((a.0.wrapping_sub(b.0) >> 16) as i16);\n    envolver(ratan2(d(hacia.x, desde.x), d(hacia.z, desde.z)) - (rot_y >> 16))",
        "    let d = resta(unidades(hacia), unidades(desde));\n    envolver(ratan2(d[0], d[2]) - (rot_y >> 16))")
elif v == 'f2':
    rep("                rot_matriz: [0; 3],", "                rot_matriz: d.rot.map(|r| i32::from(r) << 16),")
elif v == 'f3':
    rep("        let m = rot_yxz(angulos(self.c.rot_matriz));\n        // `ApplyRotMatrix(&sv, &v)`.",
        "        let m = rot_yxz(angulos(self.c.rot));\n        // `ApplyRotMatrix(&sv, &v)`.")
elif v == 'f4':
    rep("        cx.c.pos = Vec3Fx::default();\n        cx.c.rot = [0; 3];\n", "")
elif v == 'perro':
    # El perro como en el C (Dog_Create coloca y rehace la matriz antes del primer paso).
    rep("                rot_matriz: [0; 3],", "                rot_matriz: if perro { d.rot.map(|r| i32::from(r) << 16) } else { [0; 3] },")
    rep("        cx.c.pos = Vec3Fx::default();\n        cx.c.rot = [0; 3];\n",
        "        if cx.clase != ClaseActor::Perro {\n            cx.c.pos = Vec3Fx::default();\n            cx.c.rot = [0; 3];\n        }\n")
f.write_text(s, encoding='utf-8')
print('variante', v, 'aplicada')
