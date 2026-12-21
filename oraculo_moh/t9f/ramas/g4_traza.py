# Recorre la traza del nativo (solo el primer jugador, "jugador.*") y cuenta pasos con condiciones de Player_Control y
# PlayerScale*; da carpeta y paso de los primeros, para --vectores-pasos.
import os, collections, sys
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
ON=0x100000; FAR=0x80000000; SCM=0x100; SLOW=1<<11; FREEZE=1<<10; AIM=0x20
cnt=collections.Counter(); ej=collections.defaultdict(list)
keys={'jugador.ctl.flags':'fl','jugador.ctl.ctlMode':'m','jugador.ctl.powerFlags':'pf','jugador.ctl.yaw':'yaw','jugador.obj.pos.x':'x','jugador.obj.pos.z':'z','jugador.ctl.aimYaw':'ay','jugador.ctl.aimPitch':'ap','jugador.ctl.crossX':'cx'}
for g in sorted(os.listdir(R)):
    t=os.path.join(R,g,g+'.traza.txt')
    if not os.path.exists(t): continue
    st={}; prev=None; paso=None
    def fin():
        global prev
        if paso is None or 'fl' not in st or 'm' not in st: return
        fl=st['fl']&0xffffffff; m=st['m']; pf=st.get('pf',0)
        dyaw = prev is not None and prev.get('yaw')!=st.get('yaw')
        mov = prev is not None and (prev.get('x'),prev.get('z'))!=(st.get('x'),st.get('z'))
        def c(n,cond):
            if cond:
                cnt[n]+=1
                if len(ej[n])<40: ej[n].append('%s@%d'%(g,paso))
        c('modo<2 ON_ENEMY FAR yaw cambia', m<2 and fl&ON and fl&FAR and dyaw)
        c('modo<2 ON_ENEMY FAR', m<2 and fl&ON and fl&FAR)
        c('modo<2 ON_ENEMY', m<2 and fl&ON)
        c('modo>=2 SCOPE_MASK yaw cambia', m>=2 and fl&SCM and dyaw)
        c('modo>=2 SCOPE_MASK', m>=2 and fl&SCM)
        c('POWER_SLOW y se mueve', pf&SLOW and mov)
        c('POWER_FREEZE', pf&FREEZE)
        c('modo>=2 ON_ENEMY FAR yaw cambia', m>=2 and fl&ON and fl&FAR and dyaw)
        c('modo<2 aimPitch cambia (cabeceo en la mira movil)', m<2 and prev is not None and prev.get('ap')!=st.get('ap'))
        c('modo<2 aimPitch cambia, sin L3 (aimPitch no a 3/4)', m<2 and prev is not None and prev.get('ap') not in (None,st.get('ap')) and st.get('ap')!=(prev.get('ap')*3)>>2)
        prev=dict(st)
    for l in open(t,encoding='utf-8',errors='replace'):
        if l.startswith('@ '):
            fin(); paso=int(l[2:]); continue
        k,_,v=l.rstrip('\n').partition('=')
        if k in keys:
            try: st[keys[k]]=int(v)
            except: pass
    fin()
for k in sorted(cnt): print('%-40s %7d  %s'%(k,cnt[k],' '.join(ej[k])))
