from vec import *
import collections
k=collections.Counter(); r={}
for g,c in calls('Player_GetCtlMode'):
    w=c['antes']['ctl.weapon']; a=bool(c['antes']['ctl.flags']&0x20)
    k[(w,a)]+=1; r[(w,a)]=c['ret']
for w in range(13):
    print(w, 'sin apuntar', k[(w,False)], r.get((w,False)), '| apuntando', k[(w,True)], r.get((w,True)))
