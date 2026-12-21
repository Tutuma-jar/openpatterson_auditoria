from vec import *
def obj(c):
    for k,a,d in c['memlist']:
        if k.endswith('.entity') and d==c['args']['entity']: return k[:-7]
tally('SpawnEntityPickup', {
 'obj==NULL (no se crea)': lambda c: obj(c) is None,
 'se crea': lambda c: obj(c) is not None,
 'cae (Powerup_UpdateFalling)': lambda c: obj(c) and c['mem'].get(obj(c)+'.onUpdate',(0,0))[1]=='Powerup_UpdateFalling',
 'entity.flags ENT_SPAWNED puesto': lambda c: any(k.endswith('flags') and 'obj[' not in k for k,a,d in c['memlist']),
})
