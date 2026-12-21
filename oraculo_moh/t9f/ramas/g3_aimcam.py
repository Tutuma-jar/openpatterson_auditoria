from vec import *
def s16(v): return v>>16
tally('Player_AimCamera', {
 'lookGoal.x<0 (a=-a)': lambda c: s16(c['antes']['cam.lookGoal.x'])<0,
 'lookGoal.z<0 (b=-b)': lambda c: s16(c['antes']['cam.lookGoal.z'])<0,
 'a<b (m=a)': lambda c: abs(s16(c['antes']['cam.lookGoal.x']))<abs(s16(c['antes']['cam.lookGoal.z'])),
 'pitch>0': lambda c: c['antes']['ctl.pitch']>0,
 'pitch<0': lambda c: c['antes']['ctl.pitch']<0,
 'pitch==0': lambda c: c['antes']['ctl.pitch']==0,
})
