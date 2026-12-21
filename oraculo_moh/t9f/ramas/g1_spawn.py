from vec import *
import collections, re
def nivel(g): return re.search(r'_(12_\d)', g).group(1)
def after(c, pre):
    return [c['despues'].get(pre+'.pos.'+a, dict((k,d) for k,a_,d in c['memlist']).get(None)) for a in 'xyz']
pts=collections.defaultdict(set); data=[]
for g,c in calls('Player_PickSpawnPoint'):
    m={}
    for k,a,d in c['memlist']:
        mm=re.match(r'(\S+)\.pos\.([xyz])$',k)
        if mm: m[mm.group(2)]=(mm.group(1),a,d)
    if len(m)<3: print('sin pos', g, c['paso']); continue
    who=m['x'][0]; me=(m['x'][1],m['z'][1]); to=(m['x'][2],m['z'][2])
    pts[nivel(g)].add(to)
    data.append((g,c,who,me,to))
def dxz(a,b):
    dx=abs(a[0]-b[0]); dz=abs(a[1]-b[1]); return dx+dz-(min(dx,dz)>>1)
# el otro jugador: traza al final del paso
import os
def otro_pos(g,paso,who):
    key = 'jugador.' if who!='jugador' else None
    return None
cnt=collections.Counter(); floor=0
for g,c,who,me,to in data:
    near_me = dxz(me,to) < 0x07D00000
    cnt['destino a <2000 de donde estaba (far==0 o rama far==0 posible)'] += near_me
    far_me = sum(1 for p in pts[nivel(g)] if dxz(p,me)>=0x07D00000)
    cnt['algún punto conocido a >=2000 de él'] += far_me>0
    if any(k.startswith('ram:801F') for k,a,d in c['memlist']): floor+=1
print(len(data), dict(cnt), 'con escritura ram:801F (def.pos.vy del suelo):', floor)
print({k:len(v) for k,v in pts.items()})
