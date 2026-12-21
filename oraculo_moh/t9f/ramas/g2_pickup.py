from vec import *
from collections import Counter
# Pickup_FindKind: encontrada = outIdx cambia o el nativo escribe; los bytes son *outIdx[0..32]; vec.py no los guarda: leer a mano
import re
def raw(func):
    for g,p,_ in folders():
        f=os.path.join(p,'vectores',func+'.txt')
        if not os.path.exists(f): continue
        cur=None
        for l in open(f,encoding='utf-8',errors='replace'):
            if l.startswith('llamada '):
                if cur: yield g,cur
                cur={'paso':int(l.split('paso=')[1]),'lines':[]}
            elif cur is not None: cur['lines'].append(l.rstrip())
        if cur: yield g,cur
found=nf=0; ex=[]
for g,c in raw('Pickup_FindKind'):
    a={}; d={}
    for l in c['lines']:
        m=re.match(r'\s+\*(outIdx|outModel)\[0\.\.32\]=(.*)',l)
        if m: a[m.group(1)]=m.group(2).split()[:4]
        m=re.match(r'\s+despues \*(outIdx|outModel)\[0\.\.32\]=(.*)',l)
        if m: d[m.group(1)]=m.group(2).split()[:4]
    i=d.get('outIdx',a.get('outIdx'))
    idx=int(''.join(reversed(i)),16)
    if idx>=0x2B or idx<0: nf+=1; ex.append((g,c['paso'],idx))
    else: found+=1
print('Pickup_FindKind encontrada(idx<43 tras la llamada)=%d  no(idx basura)=%d'%(found,nf), ex[:3])
tally('Pickup_Create', {
 'ret!=0 (se crea)': lambda c: c['ret'] not in (0,None),
 'ret==0 (life 0 / Obj_Create NULL)': lambda c: c['ret'] in (0,None),
 'modelHash==-1': lambda c: c['args']['modelHash']==-1,
 'modelHash!=-1': lambda c: c['args']['modelHash']!=-1,
 'sin suelo: onUpdate=Powerup_UpdateFalling': lambda c: c['antes'].get('vuelve.onUpdate')=='&Powerup_UpdateFalling',
 'con suelo: onUpdate=Powerup_Update': lambda c: c['antes'].get('vuelve.onUpdate')=='&Powerup_Update',
 'edef.offscreen!=0': lambda c: c['antes']['edef.offscreen']!=0,
 'respawns!=0': lambda c: c['antes']['edef.hdr.respawns']!=0,
 'respawns==0 (respawn -1)': lambda c: c['antes']['edef.hdr.respawns']==0,
 'trae vuelve.ctl.timer (comparado)': lambda c: 'vuelve.ctl.timer' in c['antes'],
 'paso>0': lambda c: c['paso']>0,
})
print(Counter((c['antes'].get('vuelve.ctl.kind'),c['antes'].get('vuelve.ctl.life'),c['antes'].get('vuelve.ctl.timer')) for g,c in calls('Pickup_Create')).most_common(12))
tally('Pickup_CreateForEntity', {
 'ret!=0 (var5 vale)': lambda c: c['ret'] not in (0,None),
 'ret==0 (otro juego de armas)': lambda c: c['ret'] in (0,None),
})
