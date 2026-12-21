from vec import *
A=lambda c,k: c['antes'].get('obj.'+k)
def pw(c, desp=False):
    d=c['despues'] if desp else c['antes']
    n=c['antes'].get('obj.ctl.numPowerups',0)
    return [(c['antes'].get('obj.ctl.powerups[%d].kind'%i), c['antes'].get('obj.ctl.powerups[%d].time'%i)) for i in range(n)]
tally('Player_Reset', {
 'pad==1 (flags2 jugador 2)': lambda c: A(c,'ctl.pad')==1,
 'full!=0 (SetStanding con ejes)': lambda c: c['args']['full']!=0,
 'numPowerups>0 antes': lambda c: A(c,'ctl.numPowerups')>0,
 'potenciador corriendo (time>=0) -> Powerup_Expire': lambda c: any(t>=0 for k,t in pw(c)),
 'potenciador pausado (time<0) -> Resume': lambda c: any(t<0 for k,t in pw(c)),
 'scoreShown!=0 (HideScore)': lambda c: A(c,'ctl.scoreShown')!=0,
 'lastHitBy!=-1': lambda c: A(c,'ctl.lastHitBy')!=-1,
 'slot!=0': lambda c: A(c,'ctl.slot')!=0,
 'pitch!=0': lambda c: A(c,'ctl.pitch')!=0,
 'flags con bits distintos de SLOW/ZOOM (se borran)': lambda c: A(c,'ctl.flags') & ~0x480000,
 'boundRadius!=200': lambda c: A(c,'boundRadius')!=200,
 'mem de rival powerups cambia (Resume del rival)': lambda c: any('powerups' in k and not k.startswith('obj[0004') for k,a,d in c['memlist']),
})
for g,c in calls('Player_Reset'):
    if A(c,'ctl.numPowerups')>0: print(g,c['paso'],c['desde'],pw(c), [m for m in c['memlist'] if 'power' in m[0]][:6])
