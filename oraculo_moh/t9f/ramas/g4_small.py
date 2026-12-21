from g4_lib import *
SLOW=0x80000; ON=0x100000; SCOPE=None
import re
# PL_SCOPE_MASK
src=open(r'C:\Proyectos\OpenPatterson\moh99_decomp\src\level\level.h',encoding='utf-8',errors='replace').read()
SCOPE=int(re.search(r'#define PL_SCOPE_MASK\s+(0x[0-9A-Fa-f]+)',src).group(1),16)
AIMING=int(re.search(r'#define PL_AIMING\s+(0x[0-9A-Fa-f]+)',src).group(1),16)
print('SCOPE',hex(SCOPE),'AIMING',hex(AIMING))
fl=lambda c: i32(c['antes']['ctl.flags'])
v0=lambda c: s32b(c,'v')
tally('PlayerScale',{
 'v!=0': lambda c: v0(c)!=0,
 'SCOPE (v>>3)': lambda c: fl(c)&SCOPE and v0(c)!=0,
 'no scope, ctlMode<2 (ScaleAim)': lambda c: not fl(c)&SCOPE and c['antes']['ctl.ctlMode']<2 and v0(c)!=0,
 'no scope, mode>=2, ON_ENEMY, flags<0': lambda c: not fl(c)&SCOPE and c['antes']['ctl.ctlMode']>=2 and fl(c)&ON and fl(c)<0 and v0(c)!=0,
 'no scope, mode>=2, ON_ENEMY, flags>=0': lambda c: not fl(c)&SCOPE and c['antes']['ctl.ctlMode']>=2 and fl(c)&ON and fl(c)>=0 and v0(c)!=0,
 'no scope, mode>=2, sin ON_ENEMY': lambda c: not fl(c)&SCOPE and c['antes']['ctl.ctlMode']>=2 and not fl(c)&ON and v0(c)!=0,
 'ctlMode<2 & ON_ENEMY (v!=0)': lambda c: not fl(c)&SCOPE and c['antes']['ctl.ctlMode']<2 and fl(c)&ON and v0(c)!=0,
 'sin SLOW_AIM': lambda c: not fl(c)&SLOW,
})
tally('PlayerScaleAim',{
 'v!=0': lambda c: v0(c)!=0,
 'SLOW_AIM v!=0': lambda c: fl(c)&SLOW and v0(c)!=0,
 'sin SLOW_AIM': lambda c: not fl(c)&SLOW,
 'ON_ENEMY flags<0 v!=0': lambda c: fl(c)&ON and fl(c)<0 and v0(c)!=0,
 'ON_ENEMY flags>=0 v!=0': lambda c: fl(c)&ON and fl(c)>=0 and v0(c)!=0,
 'ON_ENEMY, |v|>=4': lambda c: fl(c)&ON and abs(v0(c))>=4,
})
tally('PlayerPitch',{
 'v!=0': lambda c: v0(c)!=0,
 'clamp arriba (pitch - v/2 > 0x2AA0000)': lambda c: v0(c)!=0 and c['antes']['ctl.pitch']-(v0(c)>>1) > 0x2AA0000,
 'clamp abajo': lambda c: v0(c)!=0 and c['antes']['ctl.pitch']-(v0(c)>>1) < -0x2AA0000,
})
def cc_t(c):
    return None
tally('Player_CenterCrosshair',{
 'aimYaw!=0': lambda c: c['antes']['ctl.aimYaw']!=0,
 'aimPitch!=0': lambda c: c['antes']['ctl.aimPitch']!=0,
 'crossX despues en el borde (rango)': lambda c: abs(c['despues'].get('ctl.crossX',c['antes']['ctl.crossX'])-0x100)==c['antes']['ctl.crossRangeX'],
 'crossY despues en el borde': lambda c: abs(c['despues'].get('ctl.crossY',c['antes']['ctl.crossY'])-0x47)==c['antes']['ctl.crossRangeY'],
 'crossX borde y aimYaw>0': lambda c: c['despues'].get('ctl.crossX',c['antes']['ctl.crossX'])-0x100==c['antes']['ctl.crossRangeX'] and c['antes']['ctl.aimYaw']>0,
 'crossX borde y aimYaw<0': lambda c: 0x100-c['despues'].get('ctl.crossX',c['antes']['ctl.crossX'])==c['antes']['ctl.crossRangeX'] and c['antes']['ctl.aimYaw']<0,
 'crossY borde arriba': lambda c: c['despues'].get('ctl.crossY',c['antes']['ctl.crossY'])-0x47==c['antes']['ctl.crossRangeY'],
 'crossY borde abajo': lambda c: 0x47-c['despues'].get('ctl.crossY',c['antes']['ctl.crossY'])==c['antes']['ctl.crossRangeY'],
})
tally('PlayerPitchCenter',{
 'pitch!=0': lambda c: c['antes']['ctl.pitch']!=0,
 'cerca |p>>2|<=0x27FFFF (3/4)': lambda c: c['antes']['ctl.pitch']!=0 and abs(c['antes']['ctl.pitch']>>2)<=0x27FFFF,
 'lejos (7/8)': lambda c: abs(c['antes']['ctl.pitch']>>2)>0x27FFFF,
})
