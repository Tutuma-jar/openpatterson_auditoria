# Disparos de Player_Fire vistos a través de Player_UseWeapon (player_use_weapon llama a Armas::usar -> disparar).
from vec import *
import collections
A=lambda c,k: c['antes'].get('obj.ctl.'+k)
w=collections.Counter(); ej={}
for g,c in calls('Player_UseWeapon'):
    if c['antes']['obj.vars[1]'] & 0xFF and A(c,'weapon') not in (3,10,7):
        cl=A(c,'clip[%d]'%A(c,'slot'))
        k=(A(c,'weapon'), 'cadencia' if A(c,'powerFlags')&8 else '-', 'mira' if A(c,'flags')&0x200040 else '-', 'clip<=0' if cl<=0 else 'clip>0', 'recoil>0' if A(c,'recoilAdd')>0 else '')
        w[k]+=1; ej.setdefault(k,'%s@%d'%(g,c['paso']))
for k,v in sorted(w.items()): print(k,v,ej[k])
