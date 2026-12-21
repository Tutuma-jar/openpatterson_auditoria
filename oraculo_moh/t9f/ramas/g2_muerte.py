from vec import *
F=lambda c:c['antes']['obj.ctl.flags']
murio=lambda c: c['antes']['obj.state'] & 0x4000
tally('Player_StartDeath', {
 'ST_DIED (vuelve 1, rama larga)': murio,
 'sin ST_DIED (vuelve 0)': lambda c: not murio(c),
 'muere con PL_HURT_HARD (lanzado/derribado)': lambda c: murio(c) and F(c)&0x400,
 'muere sin HURT_HARD (de pie, 1 de 3 al azar)': lambda c: murio(c) and not F(c)&0x400,
 'muere con PL_AIMING/SCOPE (se quitan)': lambda c: murio(c) and F(c)&0x60,
 'muere con PL_MOUNTED': lambda c: murio(c) and F(c)&0x4000,
 'suelta algo (objeto nuevo en la tabla)': lambda c: murio(c) and any(k.startswith('g.g_ObjectTable[') for k,a,d in c['memlist']),
 'g_pDropOwner cambia': lambda c: murio(c) and 'g.g_pDropOwner' in c['mem'],
 'semilla cambia': lambda c: murio(c) and any('800CA2A4' in k for k in c['mem']),
 'scoreShown pasa a !=0': lambda c: murio(c) and c['despues'].get('obj.ctl.scoreShown',0)!=0,
 'muere con potenciadores propios': lambda c: murio(c) and c['antes'].get('obj.ctl.powerFlags',0)!=0,
})
tally('Powerups_Pause', {
 'desde Player_StartDeath': lambda c: c['desde']=='Player_StartDeath',
 'algun potenciador corriendo (time>0) antes': lambda c: any(c['antes'].get('obj.ctl.powerups[%d].time'%i,0)>0 and c['antes'].get('obj.ctl.powerups[%d].kind'%i,0)!=0 for i in range(8)),
})
