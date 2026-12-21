from vec import *
import collections
print(collections.Counter((c['desde'],c['args']['kills']) for g,c in calls('Player_AddKills')))
print([ (g,c['paso']) for g,c in calls('Player_AddKills') if c['desde']=='Obj_Hurt' and c['args']['kills']<0])
# potenciadores de daño en la traza
import re,os
for g,p,_ in folders():
    t=os.path.join(p,g+'.traza.txt')
    if not os.path.exists(t): continue
    hits=collections.Counter(); paso=0; first={}
    for l in open(t,encoding='utf-8',errors='replace'):
        if l.startswith('@ '): paso=int(l[2:]); continue
        if '.ctl.powerFlags=' in l:
            v=int(l.split('=')[1])
            for b,n in ((0x40,'UP'),(0x80,'DOWN')):
                if v&b and n not in first: first[n]=paso
        if '.invulnFrames=' in l and not l.rstrip().endswith('=0') and 'inv' not in first: first['inv']=paso
    if first: print(g, first)
