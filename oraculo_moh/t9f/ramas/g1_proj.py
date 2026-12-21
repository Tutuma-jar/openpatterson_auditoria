from vec import *
import collections
A=lambda c,k: c['antes'].get(k)
filt=lambda c: A(c,'shooter.flags') is not None and A(c,'shooter.flags')&1
tally('Projectile_Create', {
 'modelHash==-1': lambda c: c['args']['modelHash']==-1,
 'modelHash==0': lambda c: c['args']['modelHash']==0,
 'modelHash otro (con modelo)': lambda c: c['args']['modelHash'] not in (0,-1),
 'shooter OBJ2_PLAYER1 (hereda)': lambda c: A(c,'shooter.flags2')&0x1000,
 'shooter OBJ2_PLAYER2 (hereda)': lambda c: A(c,'shooter.flags2')&0x2000,
 'vuelve.flags2 lleva PLAYER1/2': lambda c: A(c,'vuelve.flags2')&0x3000,
}, filt=filt)
print(collections.Counter(c['desde'] for g,c in calls('Projectile_Create') if filt(c)))
print(collections.Counter(A(c,'shooter.ctl.slot') for g,c in calls('Projectile_Create') if filt(c)))
