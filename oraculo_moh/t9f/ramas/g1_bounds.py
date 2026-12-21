from vec import *
A=lambda c,k: c['antes'].get(k)
tally('Obj_UpdateBounds', {
 'ret==-1 (ya sellado)': lambda c: c['ret']==-1,
 'boundJoint==-1 jugador': lambda c: A(c,'obj.boundJoint')==-1 and A(c,'obj.flags')&1 and c['ret']!=-1,
 'boundJoint==-1 no jugador': lambda c: A(c,'obj.boundJoint')==-1 and not A(c,'obj.flags')&1 and c['ret']!=-1,
 'boundJoint!=-1': lambda c: A(c,'obj.boundJoint')!=-1 and c['ret']!=-1,
 'numParts==0 (ret -0x7FFF)': lambda c: c['ret']==-0x7FFF,
 'jugador con piezas (sella)': lambda c: A(c,'obj.flags')&1 and c['ret'] not in (-1,-0x7FFF),
 'bound.vy cambia (jugador)': lambda c: A(c,'obj.flags')&1 and 'obj.bound.vy' in c['despues'],
})
