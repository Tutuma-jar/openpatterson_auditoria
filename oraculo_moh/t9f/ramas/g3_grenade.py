from vec import *
A=lambda c,k: c['antes'].get('obj.ctl.'+k)
rel=lambda c: c['args']['released']&0xFF
clip=lambda c: A(c,'clip[%d]'%A(c,'slot'))
start=lambda c: rel(c) and clip(c)!=0 and A(c,'throwTimer')==0
tally('Player_ThrowGrenade', {
 'soltado y clip!=0 y throwTimer==0 (arranca)': start,
 'arranca corto (carga<0xC)': lambda c: start(c) and c['args']['throwCharge']<0xC,
 'arranca largo (carga>=0xC)': lambda c: start(c) and c['args']['throwCharge']>=0xC,
 'arranca con granada alemana (10)': lambda c: start(c) and A(c,'weapon')==10,
 'alemana larga (0xF)': lambda c: start(c) and A(c,'weapon')==10 and c['args']['throwCharge']>=0xC,
 'alemana corta (0x12)': lambda c: start(c) and A(c,'weapon')==10 and c['args']['throwCharge']<0xC,
 'soltado con clip==0': lambda c: rel(c) and clip(c)==0,
 'soltado con lanzamiento en marcha': lambda c: rel(c) and clip(c)!=0 and A(c,'throwTimer')!=0,
 'throwTimer==0 sin arrancar (vuelve)': lambda c: not start(c) and A(c,'throwTimer')==0,
 'en marcha, espera (timer<delay)': lambda c: A(c,'throwTimer')!=0 and A(c,'throwTimer')<A(c,'throwDelay'),
 'sale la granada (timer>=delay)': lambda c: A(c,'throwTimer')!=0 and A(c,'throwTimer')>=A(c,'throwDelay'),
})
