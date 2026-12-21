# ¿Algún lanzado (bodyAnim pasa a 0x25/0x26) con el potenciador del aire (powerFlags & 0x100) en las trazas?
from vec import *
res=[]
for g,p,_ in folders():
    f=os.path.join(p,g+'.traza.txt')
    if not os.path.exists(f): continue
    otro=None; cur=[{},{}]; paso=None; prevb=[None,None]
    for l in open(f,encoding='utf-8',errors='replace'):
        if l.startswith('@ '):
            for k in (0,1):
                b=cur[k].get('ctl.bodyAnim')
                if b!=prevb[k] and b in (0x25,0x26): res.append((g,paso,k,cur[k].get('ctl.powerFlags',0)))
                prevb[k]=b
            paso=int(l[2:]); continue
        k,_,v=l.rstrip('\n').partition('=')
        if k.startswith('jugador.ctl.'): j,c=0,'ctl.'+k[12:]
        elif k.startswith('obj['):
            h,_,c=k.partition('].')
            if otro is None and c=='ctl.kills': otro=h
            if h!=otro: continue
            j=1
        else: continue
        if c in ('ctl.bodyAnim','ctl.powerFlags'):
            try: cur[j][c]=int(v)
            except: pass
print(len(res),'lanzados;', 'con aire:', [r for r in res if r[3]&0x100], 'con algun potenciador:', [r for r in res if r[3]][:5])
