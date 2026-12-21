import os,collections,json
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
rows=[l.split('\t') for l in open('dirs_all.txt').read().splitlines()]
L2=[r[0] for r in rows if r[1]=='level2p' or (r[2]=='L2')]
FN='Powerup_ShowRefused Player_ThrowGrenade Player_Fire Player_NextSlot CtlLoadSchemeAltered ResetLevelStats Match_ShowResults Player_PickSpawnPoint Powerup_OnTouchDrop Powerup_OnTouchSwapAmmo Powerup_Grant Powerup_Expire Player_DropPowerup Powerup_InitAmmo SoundQueue_Push Player_SetCrouching PlayerBody_StartDeath PlayerBody_UpdateDead Player_CenterCrosshair Player_SelectWeapon Obj_Hurt Player_OnTouch Powerup_OnTouchRandom Powerup_OnTouchBlink Powerup_OnTouchFreeze Powerup_OnTouchSlow Powerup_OnTouchAir Powerup_OnTouchDamageUp Powerup_OnTouchDamageDown Powerup_OnTouchFireRate Powerup_OnTouchForce Match_ReadLimits Player_UseWeapon Player_Restart Player_StartDeath AnnounceLeader Player_Taunt Pickup_Create Player_HolsterWeapon Player_Reload CtlAxisSetStick'.split()
tot=collections.defaultdict(list)
for d in L2:
    fs=[f for f in os.listdir(B+d) if f.endswith('cobertura.txt')]
    if not fs: continue
    for l in open(B+d+'/'+fs[0],encoding='utf-8',errors='replace'):
        t=l.rstrip('\n').split('\t')
        if len(t)>=3 and t[0] in FN:
            n=int(t[1])
            if n>0: tot[t[0]].append((d,n,int(t[2])))
for f in FN:
    v=tot.get(f,[])
    print(f, 'corridas',len(v),'llamadas',sum(x[1] for x in v), v[:4] if len(v)<=4 else '')
json.dump(tot,open('cob.json','w'))
