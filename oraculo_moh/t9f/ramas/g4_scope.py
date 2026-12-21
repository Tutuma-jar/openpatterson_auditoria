from g4_lib import *
import collections
for f in ['Player_GetCtlMode','PlayerAxisWithFlag','PlayerScale']:
    c1=collections.Counter()
    for g,c in calls(f):
        fl=c['antes'].get('ctl.flags', c['antes'].get('obj.ctl.flags'))
        if fl is None: continue
        if fl&0x100: c1['scope_mask '+g]+=1
        if fl&0x40: c1['scope '+g]+=1
    print(f, dict(c1))
