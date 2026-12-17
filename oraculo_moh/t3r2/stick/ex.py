import sys
def leer(f):
    st={};paso=None;out={}
    for l in open(f,encoding='utf-8'):
        if l.startswith('@ '):
            if paso is not None: out[paso]=dict(st)
            paso=int(l[2:])
        elif '=' in l:
            k,_,v=l.rstrip('\n').partition('='); st[k]=v
    out[paso]=dict(st); return out
T={v:leer(v+'.traza.txt') for v in ['base','sin_tri','con_tri']}
K=['jugador.ctl.crossY','jugador.ctl.aimPitch','jugador.ctl.pitch','jugador.obj.pos.z','jugador.obj.pos.x']
for p in range(196,236,2):
    print(p,' | '.join(' '.join(T[v][p].get(k,'?') for k in K) for v in T))
