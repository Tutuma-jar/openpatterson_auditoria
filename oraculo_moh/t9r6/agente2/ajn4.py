import json,os,collections,sys
from vec_scan import calls, keep, iv, B
inv=json.load(open('vec_inv.json'))['inv']
c=collections.Counter(); ej=collections.defaultdict(list)
for fn in ('Player_UseWeapon','Player_Fire'):
    vistos={}
    for d,s,k in inv.get(fn,[]): vistos.setdefault(k,d)
    for k,d in vistos.items():
        for x in calls(B+d+'/vectores/'+fn+'.txt', keep):
            a=x['a']
            if iv(a.get('obj.state'))&0x4000: continue
            w=iv(a.get('obj.ctl.weapon')); sl=iv(a.get('obj.ctl.slot'))
            if w in (3,7,10): continue
            clip=iv(a.get('obj.ctl.clip[%d]'%sl)); am=iv(a.get('obj.ctl.ammo[%d]'%sl))
            fire=iv(a.get('obj.vars[1]')) if fn=='Player_UseWeapon' else iv(x['args'].get('fire'))
            req=iv(a.get('obj.request'))
            key=(fn,'clip0' if clip==0 else 'clip>0','ammo0' if am==0 else 'ammo>0','fire' if fire&0xFF else 'nofire')
            c[key]+=1
            if len(ej[key])<3: ej[key].append('%s@%d'%(d,x['paso']))
for k in sorted(c): print(k,c[k],ej[k])
