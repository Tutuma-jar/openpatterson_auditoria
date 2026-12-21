from vec import *
def pide(c):
    x=c['mem'].get('g.g_LevelFlags')
    return x and (x[1] & 0x600) and not (x[0] & 0x600) if x else False
def pide_bit(c,b):
    x=c['mem'].get('g.g_LevelFlags'); return bool(x and x[1]&b and not x[0]&b)
A=lambda c:c['antes']
tally('Player_UpdateDead', {
 'OBJ_BROKEN puesto': lambda c: A(c)['obj.flags'] & 0x100000,
 'pide vida nueva (LVL_RESPAWN_P1/P2)': pide,
 '  por tiempo (paso>=respawnTime)': lambda c: pide(c) and c['paso']>=A(c)['obj.ctl.respawnTime'],
 '  antes, con boton y BODY_ENDED': lambda c: pide(c) and c['paso']<A(c)['obj.ctl.respawnTime'],
 '  P1 (bit 0x200)': lambda c: pide_bit(c,0x200),
 '  P2 (bit 0x400)': lambda c: pide_bit(c,0x400),
 'quita PL_CAN_TAUNT al otro (mem cambia algo con flags)': lambda c: pide(c),
 'side<0 (gira 180)': lambda c: A(c)['obj.side']<0,
 'BODY_ENDED antes sin pedir (espera)': lambda c: A(c)['obj.ctl.bodyAnimFlags']&2 and not pide(c),
 'onGround!=0': lambda c: A(c)['obj.onGround']!=0,
 'bodyAnim cambia en la llamada': lambda c: 'obj.ctl.bodyAnim' in c['despues'],
 'PL_FALL_SOUND se enciende': lambda c: (c['despues'].get('obj.ctl.flags',0)&0x40000000) and not (A(c)['obj.ctl.flags']&0x40000000),
 'bodyAnim 0x27/0x28 con BODY_ENDED (-> fin de pared)': lambda c: A(c)['obj.ctl.bodyAnim'] in (0x27,0x28) and A(c)['obj.ctl.bodyAnimFlags']&2,
 'ST_HIT_WALL en el aire con lanzado': lambda c: A(c)['obj.onGround']==0 and A(c)['obj.state']&0x18000 and A(c)['obj.ctl.bodyAnim'] in (0x25,0x26),
 'g_MatchTimeLimit!=-1 y tick&31==0 (marcador)': lambda c: c['paso']%32==0,
})
