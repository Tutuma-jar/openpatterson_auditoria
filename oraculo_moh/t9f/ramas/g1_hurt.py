from vec import *
A=lambda c,k: c['antes'].get(k)
D=lambda c,k: c['despues'].get(k, c['antes'].get(k))
def eff(c): return A(c,'obj.health')-D(c,'obj.health')
def vivo_tras(c): return D(c,'obj.health')>0
filt=lambda c: isinstance(c['args'].get('obj'),str) and (A(c,'obj.flags') or 0)&1
def shooter(c):
    if A(c,'other.flags') is None: return None
    if A(c,'other.flags')&1: return 'pl'
    if A(c,'other.flags2')&0x1000: return 'p1'
    if A(c,'other.flags2')&0x2000: return 'p2'
    return None
def murio(c): return not (A(c,'obj.flags')&0x20000000) and D(c,'obj.flags')&0x20000000
tally('Obj_Hurt', {
 'invulnFrames>0 (rechazo)': lambda c: A(c,'obj.invulnFrames')>0,
 'causante OBJ_PLAYER': lambda c: shooter(c)=='pl',
 'causante OBJ2_PLAYER1': lambda c: shooter(c)=='p1',
 'causante OBJ2_PLAYER2': lambda c: shooter(c)=='p2',
 'sin causante': lambda c: shooter(c) is None,
 'other.ctl DAMAGE_UP': lambda c: (A(c,'other.ctl.powerFlags') or 0)&0x40,
 'other.ctl DAMAGE_DOWN': lambda c: (A(c,'other.ctl.powerFlags') or 0)&0x80,
 'daño efectivo > dmg (UP, vivo)': lambda c: A(c,'obj.invulnFrames')<=0 and vivo_tras(c) and eff(c)>c['args']['dmg'],
 'daño efectivo < dmg (DOWN, vivo)': lambda c: A(c,'obj.invulnFrames')<=0 and vivo_tras(c) and eff(c)<c['args']['dmg'],
 'muere (health<=0 y no OBJ_DEAD)': murio,
 'health<=0 ya muerto': lambda c: A(c,'obj.invulnFrames')<=0 and A(c,'obj.flags')&0x20000000,
 'muere, causante P1/P2 (baja)': lambda c: murio(c) and (A(c,'other.flags2') or 0)&0x3000,
 'muere por sí mismo (-1)': lambda c: murio(c) and ((A(c,'other.flags2') or 0)&0x1000 and c['args']['obj']==c['args']['other'] or False),
 'other HIT_COUNTED': lambda c: (A(c,'other.flags') or 0)&0x10000000,
}, filt=filt)
