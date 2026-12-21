# PlayerAxis*: llamadas con *v distinto de 0 en las corridas solo de botones (dig_, centro_, modos_, ojo_, mira0_), antes de acuerdo.
from g4_lib import *
import os, collections
R=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
def acuerdo(g):
    try: return int(open(os.path.join(R,g,'acuerdo.txt')).read().split()[0])
    except Exception: return 1<<30
BOT=('dig_','centro_','modos_','ojo_','mira0_')
for f in ['PlayerAxis','PlayerAxisWith','PlayerAxisWithFlag']:
    c1=collections.Counter(); ej=collections.defaultdict(list)
    for g,c in calls(f):
        v=s32b(c,'v',True)
        k='botones' if g.startswith(BOT) else 'con sticks'
        if c['paso']>=acuerdo(g): k+=' (tras acuerdo)'
        c1[k+' total']+=1
        if v: 
            c1[k+' v!=0']+=1
            if f=='PlayerAxis': c1[k+' v!=0 eje %d'%c['args']['axis']]+=1
            if f=='PlayerAxisWithFlag' and c['antes'].get('ctl.flags',0)&0x20: c1[k+' v!=0 PL_AIMING']+=1
        if f=='PlayerAxisWithFlag' and c['antes'].get('ctl.flags',0)&0x20: c1[k+' PL_AIMING']+=1
    print(f); [print('   ',k,c1[k]) for k in sorted(c1)]
