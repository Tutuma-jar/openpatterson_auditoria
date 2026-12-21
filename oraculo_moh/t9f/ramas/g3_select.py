from vec import *
A=lambda c,k: c['antes'].get('obj.ctl.'+k)
D=lambda c,k: c['despues'].get('obj.ctl.'+k, A(c,k))
tally('Player_SelectWeapon', {
 'con mira (SCOPE|SMOOTH_ZOOM): zum/4': lambda c: A(c,'flags') & 0x200040,
 'zum/4 < 400 -> 400': lambda c: A(c,'flags') & 0x200040 and (A(c,'zoom')>>2)<400,
 'apuntando antes (quita PL_AIMING)': lambda c: A(c,'flags') & 0x20,
 'clip de la ranura nueva ==0 (PVAR_EMPTY=1)': lambda c: A(c,'clip[%d]'%A(c,'slot'))==0,
 'agachado (height 0x96)': lambda c: A(c,'flags') & 2,
 'arma cambia (weapon distinto)': lambda c: D(c,'weapon')!=A(c,'weapon'),
 'ranura != 0': lambda c: A(c,'slot')!=0,
 'granada nueva (armFrame 0)': lambda c: D(c,'weapon') in (3,10),
 'fireDelay cambia': lambda c: D(c,'fireDelay')!=A(c,'fireDelay'),
})
