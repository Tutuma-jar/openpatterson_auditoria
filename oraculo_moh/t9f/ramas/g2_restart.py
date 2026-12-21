from vec import *
from collections import Counter
cnt=Counter()
for g,c in calls('Player_Restart'):
    a=c['antes']; d=c['despues']
    am=tuple(d.get('ctl.ammo[%d]'%i, a.get('obj.ctl.ammo[%d]'%i)) for i in range(4))
    mx=tuple(d.get('ctl.ammoMax[%d]'%i, a.get('obj.ctl.ammoMax[%d]'%i)) for i in range(4))
    sl=d.get('ctl.slot', a.get('obj.ctl.slot'))
    hp=(a.get('obj.health'),d.get('obj.health'),a.get('obj.maxHealth'))
    cnt[(g.split('_')[0], c['paso']>0, am, mx, sl)]+=1
for k,v in sorted(cnt.items(), key=str): print(v,k)
