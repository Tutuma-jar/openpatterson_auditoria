from vec import *
from collections import Counter
def nz_before(c, pat):
    return any(a not in (0,None) for k,a,d in memk(c,pat))
tally('ResetLevelStats', {
 'algun g_Level* distinto de 0 antes (efecto real)': lambda c: nz_before(c, r'g_Level'),
 'algun kills de g_Weapons distinto de 0 antes': lambda c: nz_before(c, r'kills'),
 'cualquier mem cambia': lambda c: len(c['memlist'])>0,
})
print(Counter(k for g,c in calls('ResetLevelStats') for k,a,d in c['memlist']).most_common(8))
tally('Decals_Reset', {
 'alguna marca con flags!=0 antes': lambda c: nz_before(c, r'flags'),
 'g_DecalIdx != -1 antes': lambda c: any(a!=-1 for k,a,d in memk(c,'DecalIdx')),
})
lim=Counter()
for g,c in calls('Match_ReadLimits'):
    lim[(c['mem'].get('g.g_MatchKillLimit',(None,None))[1], c['mem'].get('g.g_MatchTimeLimit',(None,None))[1])]+=1
print('Match_ReadLimits limites:', lim)
tally('Player_NewLife', {'respawn!=0': lambda c: c['args']['respawn']!=0, 'respawn==0': lambda c: c['args']['respawn']==0})
tally('Player_Respawn', {'todas': lambda c: True,
  'g_LevelFlags cambia': lambda c: bool(memk(c,'LevelFlags')),
  'ret!=0': lambda c: c['ret']!=0,
  'potenciadores antes no vacios (powerFlags)': lambda c: c['antes'].get('obj.ctl.powerFlags',0)!=0,
})
for g,c in calls('Player_Respawn'):
    print(g,c['paso'],c['ret'],memk(c,'LevelFlags'), [ (k,v) for k,v in c['antes'].items() if 'ower' in k][:6]); break
