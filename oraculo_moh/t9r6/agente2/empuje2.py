# ¿Las posiciones que ve Player_OnTouch son las de fin de paso de la traza? (para fiarse de la traza donde no hay vectores)
import json,os,collections
from vec_scan import calls, iv, B
inv=json.load(open('vec_inv.json'))['inv']
vistos={}
for d,s,k in inv['Player_OnTouch']: vistos.setdefault(k,d)
ok=mal=sin=0; malej=[]
for k,d in vistos.items():
    tr=[f for f in os.listdir(B+d) if f.endswith('.traza.txt') and os.path.getsize(B+d+'/'+f)>0]
    if not tr: continue
    want={}
    for x in calls(B+d+'/vectores/Player_OnTouch.txt', lambda k: k.endswith('pos.x') or k.endswith('pos.z')):
        ar=x['args']
        if ar.get('obj')=='obj[00040003]' and ar.get('other')=='obj[00050004]':
            want[x['paso']]=(x['a'].get('obj.pos.x'),x['a'].get('obj.pos.z'),x['a'].get('other.pos.x'),x['a'].get('other.pos.z'))
    if not want: continue
    st={}; paso=None; last=max(want)
    def chk(p):
        global ok,mal
        if p in want:
            got=(st.get('jugador.obj.pos.x'),st.get('jugador.obj.pos.z'),st.get('obj[00050004].pos.x'),st.get('obj[00050004].pos.z'))
            if got==want[p]: ok+=1
            else:
                mal+=1
                if len(malej)<5: malej.append((d,p,want[p],got))
    for l in open(B+d+'/'+tr[0],encoding='utf-8',errors='replace'):
        if l[0]=='@':
            if paso is not None: chk(paso)
            paso=int(l[2:])
            if paso>last: break
            continue
        if l.startswith('jugador.obj.pos.') or l.startswith('obj[00050004].pos.'):
            kk,_,v=l.rstrip('\n').partition('=')
            if kk[-1] in 'xz': st[kk]=int(v)
print('coinciden',ok,'no',mal,malej)
