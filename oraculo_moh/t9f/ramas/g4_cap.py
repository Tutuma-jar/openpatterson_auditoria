from g4_lib import *
import collections, sys, vec
for f in sys.argv[1:]:
    n=collections.Counter(); last={}
    for g,c in calls(f): n[g]+=1; last[g]=c['paso']
    cob={g:(v,p) for g,v,p in vec.cobertura(f)}
    capped=[g for g in n if n[g]>=300]
    print(f,'carpetas',len(n),'llamadas',sum(n.values()),'con 300 (cortadas):',len(capped), ' '.join('%s(ultimo paso %d, nativo %d)'%(g,last[g],cob.get(g,(0,0))[0]) for g in capped[:8]))
