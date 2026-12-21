# PlayerAxis*: clasifica cada llamada por la entrada del nativo (<g>.entrada.txt) del paso: el mando de la llamada
# con los cuatro bytes analógicos a 0x80 (sin stick) es lo que la prueba compara (digital); con algún stick, lo salta.
from g4_lib import *
import os, collections
R=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
def acuerdo(g):
    try: return int(open(os.path.join(R,g,'acuerdo.txt')).read().split()[0])
    except Exception: return 1<<30
ent={}
def entrada(g):
    if g in ent: return ent[g]
    pasos=[]
    fn=os.path.join(R,g,g+'.entrada.txt')
    if not os.path.exists(fn):
        ent[g]=None; return None
    for l in open(fn):
        if l.startswith('#') or not l.strip(): continue
        n,_,r=l.partition('*')
        if not r: n,r='1',l
        pads=[p.split() for p in r.split('|')]
        pasos += [pads]*int(n)
    ent[g]=pasos; return pasos
for f in ['PlayerAxis','PlayerAxisWith','PlayerAxisWithFlag']:
    c1=collections.Counter(); ej=collections.defaultdict(list)
    for g,c in calls(f):
        if c['paso']>=acuerdo(g): continue
        e=entrada(g)
        if e is None:
            c1['sin entrada (corrida solo de botones: digital) '+g[:5]]+=1
            e=[[['0','80','80','80','80']]*2]*99999
        if c['paso']-1>=len(e): continue
        pad=e[c['paso']-1][c['args']['pad']]
        sin_stick = all(x=='80' for x in pad[1:])
        v=s32b(c,'v',True)
        k=('digital' if sin_stick else 'stick')
        c1[k]+=1
        if v:
            kk=k+' v!=0'
            if f=='PlayerAxis': kk+=' eje %d'%c['args']['axis']
            if f=='PlayerAxisWithFlag': kk+=' AIMING=%d'%bool(c['antes'].get('ctl.flags',0)&0x20)
            c1[kk]+=1
            if len(ej[kk])<3: ej[kk].append('%s@%d'%(g,c['paso']))
        if f=='PlayerAxisWithFlag' and not sin_stick and c['antes'].get('ctl.flags',0)&0x20:
            c1['stick AIMING']+=1
    print(f); [print('   %-30s %6d %s'%(k,c1[k],' '.join(ej[k]))) for k in sorted(c1)]
