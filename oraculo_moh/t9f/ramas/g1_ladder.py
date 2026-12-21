from vec import *
tally('inl_LadderCheck', {
 'dentro (ladderTop cambia a top)': lambda c: c['despues'].get('pl.ctl.ladderTop', c['antes']['pl.ctl.ladderTop'])==c['antes']['obj.ctl.top'] and c['antes']['pl.ctl.ladderTop']!=c['antes']['obj.ctl.top'],
 'despues==top': lambda c: c['despues'].get('pl.ctl.ladderTop', c['antes']['pl.ctl.ladderTop'])==c['antes']['obj.ctl.top'],
 'pos.y>=top (altura ok)': lambda c: c['antes']['pl.pos.y']>=c['antes']['obj.ctl.top'],
})
import math
def d(c):
    a=c['antes']; return math.hypot((a['obj.pos.x']-a['pl.pos.x'])/65536,(a['obj.pos.z']-a['pl.pos.z'])/65536)
tally('inl_LadderCheck', {
 'radio ok (euclid aprox)': lambda c: d(c) <= c['antes']['obj.ctl.radius'],
 'radio ok y pos.y<top (rechazo por altura)': lambda c: d(c) <= c['antes']['obj.ctl.radius'] and c['antes']['pl.pos.y']<c['antes']['obj.ctl.top'],
 'cerca del borde |d-r|<3': lambda c: abs(d(c)-c['antes']['obj.ctl.radius'])<3,
})
