from vec import *
tally('inl_ResetPlayer', {
 'pitch!=0 antes (lo pone a 0)': lambda c: c['antes']['ctl.pitch']!=0,
 'rot.x!=0 antes': lambda c: c['antes']['obj.rot.x']!=0,
 'aimPitch!=0 antes': lambda c: c['antes']['ctl.aimPitch']!=0,
 'pitchOff!=0 antes': lambda c: c['antes']['ctl.pitchOff']!=0,
 'lookGoal.y cambia': lambda c: 'cam.lookGoal.y' in c['despues'],
})
tally('inl_SetupPlayer', {
 'lives cambia': lambda c: 'ctl.lives' in c['despues'],
 'pad 1': lambda c: c['args'].get('opt')==1,
})
c=next(calls('inl_SetupPlayer'))[1]; print(c['args'], {k:v for k,v in c['despues'].items()})
