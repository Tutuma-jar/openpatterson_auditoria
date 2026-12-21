# Índice: para las funciones de las 16 mutaciones, cobertura y vectores en todas las corridas LEVEL2P.
import os, sys, re
R = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh'
F = ['LoadExtraObjDefs','Projectile_Create','PlayerBody_UpdateDead','Player_NewLife','Player_UpdateDead','Player_Respawn',
     'ObjDef_InitFromTSP','PlayerAxisWith','PlayerAxisWithFlag','Player_Fire','Player_HolsterWeapon','Player_ThrowGrenade','Player_Update',
     'Player_PickSpawnPoint','Player_Reset','Bullet_Create','Grenade_Create','Obj_Hurt','Player_OnDamage']
bases = ['vectores_t9','vectores_t9x','t9b','t9c','t9d','t9e','t9f/cob','t9f/ven','t9f/ven2']
for b in bases:
    for root, dirs, files in os.walk(os.path.join(R,b)):
        if 'moh99_native_making' in root or 'target' in root: dirs[:]=[]; continue
        for f in files:
            if f.endswith('.cobertura.txt'):
                cob = {}
                for l in open(os.path.join(root,f),encoding='utf-8',errors='replace'):
                    p = l.rstrip('\n').split('\t')
                    if len(p)>=3 and p[0] in F: cob[p[0]]=(p[1],p[2])
                vec = set(os.listdir(os.path.join(root,'vectores'))) if os.path.isdir(os.path.join(root,'vectores')) else set()
                jug = os.path.exists(os.path.join(root,'jugadores.txt'))
                s = []
                for fn in F:
                    if fn in cob and cob[fn][0]!='0':
                        s.append(f"{fn}={cob[fn][0]}@{cob[fn][1]}{'V' if fn+'.txt' in vec else ''}")
                print(os.path.relpath(root,R).replace('\\','/'), 'J' if jug else '-', ' '.join(s))
