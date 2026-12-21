import os,hashlib,json,collections
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
rows=[l.split('\t') for l in open('dirs_all.txt').read().splitlines()]
dirs=[r[0] for r in rows if r[1]=='level2p' or r[2]=='L2' or 'jugadores.txt' in r[3]]
# añadir carpetas con vectores/ aunque no tengan traza ni cobertura (p.ej. vectores_t9/modos_*, azar_12_6)
extra=set()
for d in list(dirs):
    pass
for base in ['vectores_t9','vectores_t9x','t9f/vectores_t9_sin_locutor','t9b/vt_modos','t9b/vt_ojo']:
    for n in os.listdir(B+base):
        if os.path.isdir(B+base+'/'+n+'/vectores'): extra.add(base+'/'+n)
dirs=sorted(set(dirs)|extra)
# quitar las de LEVEL
lv=set(r[0] for r in rows if r[2]=='LV')
dirs=[d for d in dirs if d not in lv]
inv=collections.defaultdict(list)   # funcion -> [(dir, size, key)]
seen={}
for d in dirs:
    vd=B+d+'/vectores'
    if not os.path.isdir(vd): continue
    for f in os.listdir(vd):
        if not f.endswith('.txt'): continue
        p=vd+'/'+f; s=os.path.getsize(p)
        with open(p,'rb') as h:
            a=h.read(32768); h.seek(max(0,s-32768)); b=h.read()
        k=(f,s,hashlib.md5(a+b).hexdigest())
        inv[f[:-4]].append((d,s,'|'.join(map(str,k))))
json.dump({'dirs':dirs,'inv':inv},open('vec_inv.json','w'))
print(len(dirs))
for fn in ['CtlLoadSchemeAltered','Powerup_OnTouchDrop','Powerup_OnTouchSwapAmmo','Powerup_Grant','Player_UseWeapon','Player_OnTouch','Player_NextSlot','Powerup_InitAmmo','Pickup_Create','Obj_Hurt','Player_PickSpawnPoint','PlayerScale','Player_CenterCrosshair','Player_SetCrouching','Player_StartDeath','PlayerBody_StartDeath','Match_ShowResults','SoundQueue_Push','Player_SelectWeapon','Player_GetCtlMode','Player_ThrowGrenade','Player_Restart','Player_UpdateDead','PlayerBody_UpdateDead','Player_Fire','Powerup_Expire','Player_DropPowerup','ResetLevelStats','Match_ReadLimits','ObjDef_InitFromTSP']:
    v=inv.get(fn,[]); u=len(set(x[2] for x in v))
    print(fn,len(v),'unicos',u, round(sum(x[1] for x in {x[2]:x for x in v}.values())/1e6),'MB')
