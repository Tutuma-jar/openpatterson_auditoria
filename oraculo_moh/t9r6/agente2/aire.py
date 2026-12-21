import sys,collections
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
for path,pref in (('t9e/pila/pila_12_4/tramo.traza','jugador.'),('t9f/cob/pila_12_5s7/pila_12_5s7.traza.txt','obj[00050004].')):
    st={};paso=None;prev={};out=collections.Counter();ej=[]
    def ev(paso):
        pf=st.get('ctl.powerFlags',0)
        if not (pf&(1<<8)) or st.get('flags',0)&0x20000000: return
        out['air_vivo']+=1
        vy=st.get('vel.y',0); og=st.get('onGround',0); pog=prev.get('onGround',0)
        if pog and not og: out['despega']+=1; ej.append((paso,'despega vy=%d'%vy))
        if vy<-200000: out['vy<-200000']+=1; ej.append((paso,'vy=%d og=%d'%(vy,og)))
    for l in open(B+path,encoding='utf-8',errors='replace'):
        if l[0]=='@':
            if paso is not None: ev(paso); prev=dict(st)
            paso=int(l[2:]); continue
        if l.startswith(pref):
            k,_,v=l[len(pref):].rstrip('\n').partition('=')
            k=k.replace('obj.','',1) if k.startswith('obj.') else k
            if k in ('ctl.powerFlags','flags','vel.y','onGround','pos.y','ctl.flags'):
                try: st[k]=int(v)
                except: pass
    print(path,dict(out),ej[:15])
