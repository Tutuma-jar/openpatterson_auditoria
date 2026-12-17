import sys
v, p = sys.argv[1], sys.argv[2]
s = open(p, encoding='utf-8', newline='').read()
if v == 'e1':
    a = """        ClaseActor::Perro => AlNacer {
            pos,
            rot,
            rot_matriz: rot,
        },"""
    b = """        ClaseActor::Perro => AlNacer {
            pos: Vec3Fx::default(),
            rot: [0; 3],
            rot_matriz: [0; 3],
        },"""
else:
    a = """                .filter(|&b| self.vista.otros.get(b).is_some_and(|o| o.vivo))
"""
    b = ""
a = a.replace('\n', '\r\n') if '\r\n' in s else a
b = b.replace('\n', '\r\n') if '\r\n' in s else b
assert s.count(a) == 1, v
open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
