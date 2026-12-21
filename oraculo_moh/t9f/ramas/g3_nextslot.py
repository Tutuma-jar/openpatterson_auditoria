from vec import *
def am(c): return [c['antes']['obj.ctl.ammo[%d]'%k] for k in range(8) if 'obj.ctl.ammo[%d]'%k in c['antes']]
c0=next(calls('Player_NextSlot'))[1]; print(am(c0), c0['antes'].get('obj.ctl.slot'), c0['ret'])
tally('Player_NextSlot', {
 'vuelve -1 (ninguna)': lambda c: c['ret']==-1,
 'vuelve slot+1': lambda c: c['ret']==c['antes']['obj.ctl.slot']+1,
 'salta ranuras -1 (ret>slot+1)': lambda c: c['ret']>c['antes']['obj.ctl.slot']+1,
 'da la vuelta (0<=ret<slot)': lambda c: 0<=c['ret']<c['antes']['obj.ctl.slot'],
 'vuelta salta -1 tras dar la vuelta (ret>0 y ret<slot y ammo[0]==-1)': lambda c: 0<c['ret']<c['antes']['obj.ctl.slot'],
 'slot ultima (wrap inicial)': lambda c: c['antes']['obj.ctl.slot']==len(am(c))-1,
})
