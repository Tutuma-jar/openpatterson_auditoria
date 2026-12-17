import sys
v,f=sys.argv[1],sys.argv[2]
s=open(f,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(v,a)
    s=s.replace(a,b)
if v=='e1':
    rep("""        ClaseActor::Perro => AlNacer {
            pos,
            rot,
            rot_matriz: rot,
        },""","""        ClaseActor::Perro => AlNacer {
            pos: Vec3Fx::default(),
            rot: [0; 3],
            rot_matriz: [0; 3],
        },""")
elif v=='e2':
    rep("""                .filter(|&b| self.vista.otros.get(b).is_some_and(|o| o.vivo))
""","")
elif v=='x':
    # experimento: el puntero (variable) al jugador lo da aunque esté muerto, como el C
    rep("let i = self.vista.otros.iter().position(|o| o.h == h && o.vivo);",
        "let i = self.vista.otros.iter().position(|o| o.h == h && (o.vivo || o.jugador.is_some()));")
open(f,'w',encoding='utf-8',newline='').write(s)
