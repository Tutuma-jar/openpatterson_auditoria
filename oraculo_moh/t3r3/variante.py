import sys
v = sys.argv[1]
J = 'crates/sim/src/jugador.rs'
P = 'crates/sim/src/proyectil.rs'
def rep(p, a, b):
    s = open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (v, p, a)
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
COND = """        if p == 0
            && (m < modo::APUNTAR_PRECISION || self.armas.apuntando)
            && c.andar != 0
            && c.andar.unsigned_abs() < 127
        {
            p = self.ejes[CABECEO].stick(c.andar);
        }
"""
if v == 'triangulo':
    rep(J, COND, """        if m < modo::APUNTAR_PRECISION && p == 0 && c.tiene(accion::SALTAR) && c.andar != 0 {
            p = (i64::from(c.andar) * i64::from(self.ejes[CABECEO].max) / 127) as i32;
        }
""")
elif v == 'sinrama':
    rep(J, COND, "        let _ = &mut p;\n")
elif v == 'flag':
    rep(J, "(m < modo::APUNTAR_PRECISION || self.armas.apuntando)", "m < modo::APUNTAR_PRECISION")
elif v == 'tope':
    rep(J, "(i64::from(e) * i64::from(self.max) * 255 / tope) as i32", "{ let _ = tope; (i64::from(e) * i64::from(self.max) / 127) as i32 }")
elif v == 'cruceta':
    rep(J, "            && c.andar.unsigned_abs() < 127\n", "")
elif v == 'muerto':
    rep(P, "if j.vuelo || j.muerte > 0 {", "if j.vuelo {")
print(v, 'aplicada')
