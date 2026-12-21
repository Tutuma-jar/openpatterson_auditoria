from vec import *
F=lambda c:c['antes']['obj.ctl.flags']
tally('Player_SetStanding', {
 'port>=0 (ejes, bodySpeedFactors, eyeHeightGoal)': lambda c: c['args']['port']>=0,
 'port<0 (return temprano)': lambda c: c['args']['port']<0,
 'PL_CROUCHED(2) antes (se quita)': lambda c: F(c)&2,
 'PL_PITCH_LOCK(0x10) antes (se quita)': lambda c: F(c)&0x10,
 'height cambia': lambda c: 'obj.height' in c['despues'],
 'bodySpeedFactors cambia': lambda c: any('bodySpeedFactors' in k for k in c['despues']),
 'eyeHeightGoal cambia': lambda c: 'obj.ctl.eyeHeightGoal' in c['despues'],
}, filt=lambda c: c['antes'].get('obj.ctl.standHeight',0)!=0)
tally('Player_SetStanding', {'filtradas (standHeight==0)': lambda c: True}, filt=lambda c: c['antes'].get('obj.ctl.standHeight',0)==0)
tally('Player_SetCrouching', {
 'hParent==0 (sin padre: altura 150, boundLocal.vy 0)': lambda c: c['antes']['obj.hParent']==0,
 'hParent!=0 (montado: no toca altura)': lambda c: c['antes']['obj.hParent']!=0,
 'port>=0': lambda c: c['args']['port']>=0,
 'port<0': lambda c: c['args']['port']<0,
 'PL_PITCH_LOCK antes': lambda c: F(c)&0x10,
 'PL_CROUCHED ya antes': lambda c: F(c)&2,
 'height cambia': lambda c: 'obj.height' in c['despues'],
 'eyeHeightGoal cambia': lambda c: 'obj.ctl.eyeHeightGoal' in c['despues'],
})
