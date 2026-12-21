from vec import *
A=lambda c,k: c['antes'].get('obj.ctl.'+k)
f=lambda c: c['args']['fire']&0xFF
clip=lambda c: A(c,'clip[%d]'%A(c,'slot'))
sh=lambda c: f(c) and clip(c)>0
fr=lambda c: A(c,'powerFlags') & 8
tally('Player_Fire', {
 'fire==0 (nada)': lambda c: not f(c),
 'fire y clip<=0 (nada)': lambda c: f(c) and clip(c)<=0,
 'dispara': sh,
 'dispara modo alt=1 (0,1,7,8)': lambda c: sh(c) and A(c,'ctlMode') in (0,1,7,8),
 'dispara modo alt=0': lambda c: sh(c) and A(c,'ctlMode') not in (0,1,7,8),
 'dispara subfusil (1,6,11): recoilAdd': lambda c: sh(c) and A(c,'weapon') in (1,6,11),
 'subfusil con recoilAdd>0 antes (tope 0x10000)': lambda c: sh(c) and A(c,'weapon') in (1,6,11) and A(c,'recoilAdd')>0,
 'dispara escopeta (4)': lambda c: sh(c) and A(c,'weapon')==4,
 'dispara bazooka (2)': lambda c: sh(c) and A(c,'weapon')==2,
 'dispara francotirador (5)': lambda c: sh(c) and A(c,'weapon')==5,
 'dispara garand (12)': lambda c: sh(c) and A(c,'weapon')==12,
 'dispara pistola (0/8/9)': lambda c: sh(c) and A(c,'weapon') in (0,8,9),
 'dispara con mira (SCOPE|SMOOTH: sin fogonazo)': lambda c: sh(c) and A(c,'flags') & 0x200040,
 'deja el cargador a 0 (PVAR_EMPTY)': lambda c: sh(c) and clip(c)==1,
 'cadencia: |delay|>1<<shift': lambda c: sh(c) and fr(c) and abs(A(c,'fireDelay'))>(1<<A(c,'fireShift')),
 'cadencia: r>0 corto (1,1)': lambda c: sh(c) and fr(c) and not abs(A(c,'fireDelay'))>(1<<A(c,'fireShift')) and A(c,'fireDelay')>0,
 'cadencia: r<=0 corto (-1,1)': lambda c: sh(c) and fr(c) and not abs(A(c,'fireDelay'))>(1<<A(c,'fireShift')) and A(c,'fireDelay')<=0,
 'sin cadencia, fireDelay<0 (abs)': lambda c: sh(c) and not fr(c) and A(c,'fireDelay')<0,
})
