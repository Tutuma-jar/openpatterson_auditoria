# ajn1/ajn2: disparos (baja el cargador) con POWER_FIRE_RATE (bit 3) activo, en todas las trazas únicas
import json,os,re
from multiprocessing import Pool
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
def scan(t):
    pref={'jugador.ctl.':'p0'}; st={'p0':{},'p1':{}}; prev=None; paso=None; act=0; shots=[]
    def ev():
        for p in ('p0','p1'):
            S=st[p]
            if S.get('powerFlags',0)&8:
                nonlocal act; act+=1
                if prev and any(S.get('clip[%d]'%i,0)<prev[p].get('clip[%d]'%i,0) for i in range(4)) and S.get('slot')==prev[p].get('slot'):
                    shots.append('%d%s w=%s fireShift=%s'%(paso,p,S.get('weapon'),S.get('fireShift')))
    for l in open(B+t,encoding='utf-8',errors='replace'):
        if l[0]=='@':
            if paso is not None:
                ev(); prev={p:dict(st[p]) for p in st}
            paso=int(l[2:]); continue
        if l.startswith('g.g_pPlayerObj2='):
            pref[l.rstrip().split('=')[1]+'.ctl.']='p1'
        for pr,p in pref.items():
            if l.startswith(pr):
                k,_,v=l[len(pr):].rstrip().partition('=')
                if k in ('powerFlags','slot','weapon','fireShift') or k.startswith('clip['):
                    try: st[p][k]=int(v)
                    except: pass
    return t,act,shots
if __name__=='__main__':
    tr=json.load(open('trazas_unicas.json'))
    A=0;S=[]
    with Pool(10) as pool:
        for t,a,s in pool.imap_unordered(scan,tr):
            A+=a
            if s: S.append((t,len(s),s[:3]))
    print('pasos con FIRE_RATE',A); print('disparos con FIRE_RATE',sum(x[1] for x in S)); [print(x) for x in S]
