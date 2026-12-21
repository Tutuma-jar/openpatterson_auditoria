from g4_lib import *
import vec
res={}
for g,c in calls('Match_ShowResults'): res.setdefault(g,[]).append(c)
def acabada(c): return any(r['paso']<c['paso'] for r in res.get(c['g'],[]))
def lim(c): return any(r['paso']==c['paso'] and r['desde']=='Player_AddKills' for r in res.get(c['g'],[]))
a=lambda c,k: c['antes']['obj.ctl.'+k]
def bloq(c): return a(c,'kills')==0 and i32(c['paso']-a(c,'killsBlockUntil'))<0 and c['args']['kills']>0
tally('Player_AddKills',{
 'partida acabada (return, trivial)': acabada,
 'bloqueo: kills==0, espera, kills>0 -> killsBlockUntil=tick': lambda c: not acabada(c) and bloq(c),
 'suma kills>0 (PL_CAN_TAUNT)': lambda c: not acabada(c) and not bloq(c) and c['args']['kills']>0,
 'suma kills<0 y queda >=0': lambda c: not acabada(c) and not bloq(c) and c['args']['kills']<0 and a(c,'kills')+c['args']['kills']>=0,
 'suma kills<0 y queda <0 (kills=0, espera 150)': lambda c: not acabada(c) and not bloq(c) and c['args']['kills']<0 and a(c,'kills')+c['args']['kills']<0,
 'llega al limite (Match_ShowResults desde AddKills)': lim,
 'kills>0 sin CAN_TAUNT antes': lambda c: not acabada(c) and not bloq(c) and c['args']['kills']>0 and not a(c,'flags')&0x8000000,
})
HOL=0x800
tally('Player_HolsterWeapon',{
 'guarda (PL_HOLSTERING despues, NextSlot!=-1)': lambda c: c['despues'].get('ctl.flags',c['antes']['ctl.flags'])&HOL and not c['antes']['ctl.flags']&HOL,
 'switching=1 despues': lambda c: c['despues'].get('ctl.switching',c['antes']['ctl.switching'])==1,
 'NextSlot==-1 (nada)': lambda c: not c['despues'].get('ctl.flags',c['antes']['ctl.flags'])&HOL,
 'sonido (mem de canal/voz)': lambda c: any('Sound' in k or 'snd' in k.lower() or 'voice' in k.lower() for k in c['mem']),
 'animIdx despues': lambda c: 'obj.chan[0].animIdx' in c['despues'],
})
