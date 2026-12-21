from g4_lib import *
p0={}
for g,c in calls('Player_Init'):
    p0.setdefault(g,c['args']['obj'])
tally('inl_Rival',{
 'obj == g_pPlayerObj (devuelve el 2)': lambda c: c['args']['obj']==p0[c['g']],
 'obj == g_pPlayerObj2 (devuelve el 1)': lambda c: c['args']['obj']!=p0[c['g']],
})
