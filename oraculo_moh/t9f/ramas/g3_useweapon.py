from vec import *
A=lambda c,k: c['antes'].get('obj.ctl.'+k)
D=lambda c,k: c['despues'].get('obj.ctl.'+k)
vivo=lambda c: not (c['antes']['obj.state'] & 0x4000)
fire=lambda c: c['antes']['obj.vars[1]']
tally('Player_UseWeapon', {
 'ST_DIED (no comparado salvo PVAR_FIRE)': lambda c: not vivo(c),
 'granada (3/10) -> ThrowGrenade': lambda c: vivo(c) and A(c,'weapon') in (3,10),
 'granada y PVAR_FIRE!=0': lambda c: vivo(c) and A(c,'weapon') in (3,10) and fire(c),
 'saludo (7)': lambda c: vivo(c) and A(c,'weapon')==7,
 'saludo y PVAR_FIRE!=0 (autoFire/fireWait)': lambda c: vivo(c) and A(c,'weapon')==7 and fire(c),
 'otra arma -> Player_Fire': lambda c: vivo(c) and A(c,'weapon') not in (3,10,7),
 'otra arma y PVAR_FIRE!=0 (dispara)': lambda c: vivo(c) and A(c,'weapon') not in (3,10,7) and fire(c),
 'dispara y clip baja': lambda c: vivo(c) and A(c,'weapon') not in (3,10,7) and fire(c) and D(c,'clip[%d]'%A(c,'slot')) is not None,
 'PVAR_FIRE!=0 antes (se borra)': lambda c: fire(c)!=0,
})
