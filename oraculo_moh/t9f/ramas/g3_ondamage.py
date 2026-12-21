from vec import *
A=lambda c,k: c['antes'].get(k)
D=lambda c,k: c['despues'].get(k, c['antes'].get(k))
def rnum(v): return int(str(v).split()[0])
t=lambda c: A(c,'src.type')
proy=lambda c: 0x13F0<=t(c)<0x13FA
yo=lambda c: int(c['args']['self'][4:12],16)
propio=lambda c: proy(c) and A(c,'src.ctl.hShooter')==yo(c)
perd=lambda c: D(c,'self.health')!=A(c,'self.health')
tally('Player_OnDamage', {
 'arma fija (inalcanzable)': lambda c: t(c)==0x13B or 'FIXED' in str(t(c)),
 'soldado/perro (inalcanzable)': lambda c: t(c) in (2,3),
 'propio proyectil -> ret 0': lambda c: propio(c),
 'proyectil de otro': lambda c: proy(c) and not propio(c),
 'explosion': lambda c: t(c)==0x31,
 'explosion con hit==0 (cuenta 1)': lambda c: t(c)==0x31 and c['args']['hit']==0,
 'explosion a >=128 (daño /2^dist)': lambda c: t(c)==0x31 and perd(c) and True,
 'otro jugador (golpe)': lambda c: t(c)==1,
 'pierde salud (knock, lastHitBy...)': lambda c: not propio(c) and perd(c),
 'no pierde salud (invulnerable etc)': lambda c: not propio(c) and not perd(c),
 'pierde salud, causante jugador (PART_NORMAL, melee)': lambda c: perd(c) and t(c)==1,
 'pierde salud, causante no jugador (HIT_A/B)': lambda c: perd(c) and t(c)!=1,
 'pierde y hurtAccum>0x5FFFF (PL_HURT_HARD)': lambda c: perd(c) and D(c,'self.ctl.hurtAccum')>0x5FFFF,
 'pierde y hurtAccum<=0x5FFFF (PL_HURT)': lambda c: perd(c) and D(c,'self.ctl.hurtAccum')<=0x5FFFF,
 'otro tipo': lambda c: not proy(c) and t(c) not in (1,0x31),
})
import collections; print(collections.Counter(t(c) for g,c in calls('Player_OnDamage')))
import collections
sh=collections.Counter()
for g,c in calls('Player_OnDamage'):
    if t(c)==0x31:
        dx=abs((A(c,'self.pos.x')-A(c,'src.pos.x'))>>16); dz=abs((A(c,'self.pos.z')-A(c,'src.pos.z'))>>16)
        dd=dx+dz-(min(dx,dz)>>1)
        sh[(dd>>7, perd(c))]+=1
print('explosiones (dist>>7, pierde):', sorted(sh.items()))
