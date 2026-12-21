from vec import *
A=lambda c,k: c['antes'].get(k)
P0=lambda c: c['args']['obj']=='obj[00040003]'
jug=lambda c: A(c,'other.type')==1
dead=lambda c: (A(c,'obj.flags')|A(c,'other.flags')) & 0x20000000
def d(c):
    dx=(A(c,'obj.pos.x')-A(c,'other.pos.x')); dz=(A(c,'obj.pos.z')-A(c,'other.pos.z'))
    return dx,dz
def rnum(v):
    return int(str(v).split()[0])
tally('Player_OnTouch', {
 'otro jugador': jug,
 'otro jugador, obj es el 2 (no hace nada)': lambda c: jug(c) and not P0(c),
 'otro jugador, alguno OBJ_DEAD': lambda c: jug(c) and dead(c),
 'jugador 1 vivo, ret 1 (separa)': lambda c: jug(c) and P0(c) and rnum(c['ret'])==1,
 'jugador 1 vivo, ret 0 (d>300)': lambda c: jug(c) and P0(c) and not dead(c) and rnum(c['ret'])==0,
 'separa con dx>0': lambda c: jug(c) and P0(c) and rnum(c['ret'])==1 and d(c)[0]>0,
 'separa con dx<=0': lambda c: jug(c) and P0(c) and rnum(c['ret'])==1 and d(c)[0]<=0,
 'separa con dz>0': lambda c: jug(c) and P0(c) and rnum(c['ret'])==1 and d(c)[1]>0,
 'separa con dz<=0': lambda c: jug(c) and P0(c) and rnum(c['ret'])==1 and d(c)[1]<=0,
 'empuje recortado a 50 (inl_MinOf)': lambda c: jug(c) and P0(c) and any(abs(c['despues'].get('obj.move.'+a,A(c,'obj.move.'+a))-A(c,'obj.move.'+a))==0x320000 for a in 'xz'),
 'soldado/perro (tipo 2/3?)': lambda c: A(c,'other.type') in (2,3,4),
 'otro objeto (Obj_Collide, no comparado)': lambda c: not jug(c),
 'otro objeto con ret 1': lambda c: not jug(c) and rnum(c['ret'])==1,
})
import collections; print(collections.Counter(A(c,'other.type') for g,c in calls('Player_OnTouch')))
def lab(x): return abs(x)
def push(c):
    dx,dz=d(c)
    ax,az=abs(dx)>>16,abs(dz)>>16
    m=min(ax,az); dd=(ax+az-(m>>1))<<16  # inl_ApproxLen2 aprox
    out=[]
    k=0x9600//(dd>>16) if dd>>16 else 0
    for v in (dx,dz):
        r=abs((v>>2)*k); s=(r>>6)+(r>>10)
        p = s-(v>>1) if v>0 else s+(v>>1)
        out.append(p)
    return out
mx=0; n=0
for g,c in calls('Player_OnTouch'):
    if jug(c) and P0(c) and rnum(c['ret'])==1:
        p=push(c); mx=max(mx,max(p))
        if max(p)>0x320000: n+=1
print('pushX/Z max', hex(mx), 'recortados', n)
