# Player_Control / Player_UpdateAim: ramas en los pasos que compara partida_dos_jugadores (jugadores.txt, paso < acuerdo).
import os, collections
R = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
AIM=0x20; SCOPE_MASK=0x100; ON=0x100000; FAR=0x80000000; NOAIM=0x800000; SLOW=1<<11; FREEZE=1<<10; CROUCH=2
def i32(x):
    x &= 0xffffffff
    return x - (1<<32) if x & 0x80000000 else x
cnt = collections.Counter(); ej = collections.defaultdict(list); tot=0
for g in sorted(os.listdir(R)):
    f = os.path.join(R, g, 'jugadores.txt')
    if not os.path.exists(f): continue
    try: hasta = int(open(os.path.join(R,g,'acuerdo.txt')).read().split()[0])
    except Exception: hasta = 1<<30
    prev = {}
    for l in open(f):
        d = dict(kv.split('=') for kv in l.split()[1:]); d = {k:int(v) for k,v in d.items()}
        p, k = d['paso'], d['k']
        if p >= hasta: break
        q = prev.get(k); prev[k] = d
        if not q: continue
        tot += 1
        fl = i32(d['ctl.flags']); fq = i32(q['ctl.flags']); m = d['ctl.ctlMode']
        mov = (d['pos.x'],d['pos.z']) != (q['pos.x'],q['pos.z'])
        dyaw = (d['ctl.yaw']-q['ctl.yaw']) & 0x0FFFFFFF
        dpitch = d['ctl.pitch']!=q['ctl.pitch']
        def c(name, cond):
            if cond:
                cnt[name]+=1
                if len(ej[name])<3: ej[name].append('%s@%d k%d'%(g,p,k))
        c('A no apunta y se mueve (andar/lateral)', not fl&AIM and mov)
        c('B deja de apuntar (pos = aimAnchor)', fq&AIM and not fl&AIM)
        c('B2 empieza a apuntar (ancla)', not fq&AIM and fl&AIM)
        c('C apuntando y pos x/z cambia (asomarse)', fl&AIM and fq&AIM and mov)
        c('D POWER_SLOW y se mueve', d['ctl.powerFlags']&SLOW and mov)
        c('D2 POWER_SLOW (cualquiera)', d['ctl.powerFlags']&SLOW)
        c('E POWER_FREEZE', d['ctl.powerFlags']&FREEZE)
        c('E2 POWER_FREEZE y se mueve', d['ctl.powerFlags']&FREEZE and mov)
        c('F modo<2 y yaw cambia (mira en el borde)', m<2 and dyaw)
        c('F0 modo<2', m<2)
        c('G modo>=2 y yaw cambia (PlayerScale)', m>=2 and dyaw)
        c('G1 modo>=2, SCOPE_MASK y yaw cambia', m>=2 and fl&SCOPE_MASK and dyaw)
        c('G2 modo>=2, ON_ENEMY y yaw cambia', m>=2 and fl&ON and dyaw)
        c('G3 modo<2, ON_ENEMY y yaw cambia', m<2 and fl&ON and dyaw)
        c('H cambio de modo', m != q['ctl.ctlMode'])
        c('I pitch cambia (no comparado)', dpitch)
        c('J modo 7/8 (UpdateAim) y yaw cambia', m in (7,8) and dyaw)
        c('K modo 0/1 con PL_ANIM_NO_AIM', m<2 and fl&NOAIM)
        c('L agachado y apuntando (ojo)', fl&CROUCH and m in (0,1,7,8))
        c('M ojo cambia', d.get('ojo')!=q.get('ojo'))
        c('N modo>=2 ON_ENEMY FAR y yaw cambia', m>=2 and fl&ON and fl&FAR and dyaw)
        c('O salud baja', d['health']<q['health'])
        c('P PL_AIM_NEAR (blanco cerca: dispara desde el ojo)', fl&0x20000)
        c('P2 PL_AIM_NEAR en modo 0/1/7/8', fl&0x20000 and m in (0,1,7,8))
        c('Q PL_SCOPE_MASK (zum >= 0x191: spin 0)', fl&SCOPE_MASK)
        c('R modo 7/8, NO_AIM, agachado (ojo con spin)', m in (7,8) and fl&NOAIM and fl&CROUCH)
        c('S PL_FIRED en modo 0/1/7/8', fl&0x40000 and m in (0,1,7,8))
        c('S2 PL_FIRED con PL_AIM_NEAR', fl&0x40000 and fl&0x20000)
        c('S3 PL_FIRED sin PL_AIM_NEAR en modo 0/1/7/8', fl&0x40000 and not fl&0x20000 and m in (0,1,7,8))
print('pasos de jugador comparados:', tot)
for k in sorted(cnt): print('  %-45s %6d  %s'%(k,cnt[k],' '.join(ej[k])))
