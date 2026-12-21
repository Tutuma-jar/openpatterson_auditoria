from vec import *
D=lambda c,k: c['despues'].get('obj.'+k, c['antes'].get('obj.'+k))
tally('Player_Init', {
 'jugador 2 (pad=1)': lambda c: D(c,'ctl.pad')==1,
 'ctlMode (antes) < AIM_SNIPER (pitchOff con aimPitch*4)': lambda c: c['antes']['obj.ctl.ctlMode']<2,
 'ctlMode final == AIM_ROCKET (crossX 0x10E)': lambda c: D(c,'ctl.ctlMode')==5,
 'crossX final 0x10E': lambda c: D(c,'ctl.crossX')==0x10E,
 'scopeDef==0': lambda c: D(c,'ctl.scopeDef') in (0,None),
})
import collections
print(collections.Counter((D(c,'ctl.ctlMode'), c['antes']['obj.ctl.ctlMode'], D(c,'ctl.crossX'), D(c,'ctl.lives')) for g,c in calls('Player_Init')))
