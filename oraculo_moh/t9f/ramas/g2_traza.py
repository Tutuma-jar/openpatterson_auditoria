# Recorre las trazas: transiciones del cuerpo muerto (PlayerBody_StartDeath / PlayerBody_UpdateDead), hParent de los
# jugadores (Player_SetCrouching montado), el lado (side<0) del muerto.
from vec import *
from collections import Counter, defaultdict
CAMPOS={'ctl.bodyAnim','ctl.bodyAnimFlags','ctl.flags','hParent','onGround','state','side','ctl.respawnTime','ctl.pad'}
trans=Counter(); ej=defaultdict(list); hpar=[]; fall=Counter()
for g,p,_ in folders():
    f=os.path.join(p,g+'.traza.txt')
    if not os.path.exists(f): continue
    otro=None; cur=[{},{}]; prev=None; paso=None
    def fin():
        global prev
        if prev is not None:
            for k in (0,1):
                a=prev[k].get('ctl.bodyAnim'); b=cur[k].get('ctl.bodyAnim')
                if a!=b and b is not None and b>=0x20:
                    t=(a,b); trans[t]+=1
                    if len(ej[t])<3: ej[t].append('%s@%s'%(g,paso))
                fa=prev[k].get('ctl.flags',0)&0x40000000; fb=cur[k].get('ctl.flags',0)&0x40000000
                if fb and not fa:
                    fall[cur[k].get('ctl.bodyAnim')]+=1
                if cur[k].get('hParent',0)!=0 and len(hpar)<5: hpar.append((g,paso,k,cur[k].get('hParent'),cur[k].get('ctl.flags',0)&2))
        prev=[dict(cur[0]),dict(cur[1])]
    for l in open(f,encoding='utf-8',errors='replace'):
        if l.startswith('@ '):
            if paso is not None: fin()
            paso=int(l[2:]); continue
        k,_,v=l.rstrip('\n').partition('=')
        if k.startswith('jugador.obj.'): j,c=0,k[12:]
        elif k.startswith('jugador.ctl.'): j,c=0,'ctl.'+k[12:]
        elif k.startswith('obj['):
            h,_,c=k.partition('].')
            if otro is None and c=='ctl.kills': otro=h
            if h!=otro: continue
            j=1
        else: continue
        if c in CAMPOS:
            try: cur[j][c]=int(v)
            except: pass
    fin()
print('transiciones de bodyAnim (a 0x20+):')
for t,n in sorted(trans.items(), key=lambda x:str(x)):
    print('  %s -> %s: %d  %s'%(hex(t[0]) if t[0] is not None else None, hex(t[1]), n, ' '.join(ej[t])))
print('PL_FALL_SOUND se enciende con bodyAnim:', {hex(k) if k else k:v for k,v in fall.items()})
print('jugadores con hParent!=0:', hpar)
