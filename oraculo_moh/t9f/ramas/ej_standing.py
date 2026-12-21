from vec import *
tally('Player_SetStanding', {
 'port>=0 (ejes, bodySpeedFactors, eyeHeightGoal)': lambda c: c['args']['port']>=0,
 'flags antes con PL_CROUCHED(2)': lambda c: c['antes']['obj.ctl.flags'] & 2,
 'flags antes con PL_PITCH_LOCK': lambda c: c['antes']['obj.ctl.flags'] & 0x400,
}, filt=lambda c: c['antes'].get('obj.ctl.standHeight',0)!=0)
