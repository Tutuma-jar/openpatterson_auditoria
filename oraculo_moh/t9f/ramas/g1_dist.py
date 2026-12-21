from vec import *
A=lambda c,k: c['antes'].get(k)
dx=lambda c: A(c,'other.pos.x')-A(c,'obj.pos.x')
dz=lambda c: A(c,'other.pos.z')-A(c,'obj.pos.z')
tally('Obj_ApproxDistXZ', {
 'dx<0': lambda c: dx(c)<0, 'dz<0': lambda c: dz(c)<0,
 '|dz|<|dx| (min=dz)': lambda c: abs(dz(c))<abs(dx(c)),
 '|dz|>=|dx| (min=dx)': lambda c: abs(dz(c))>=abs(dx(c)),
})
