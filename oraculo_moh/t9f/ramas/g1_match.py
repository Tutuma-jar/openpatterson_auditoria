from vec import *
import collections
tally('Match_CharacterName', {'player==0': lambda c: (c['args']['player']&255)==0, 'player!=0': lambda c: (c['args']['player']&255)!=0})
# personajes distintos entre jugadores? leer entrada/opgrab no; contar vueltas distintas por carpeta
d=collections.defaultdict(set)
for g,c in calls('Match_CharacterName'): d[g].add((c['args']['player']&255, c['ret']))
dif=[g for g in d if len({r for p,r in d[g] if p==0} ^ {r for p,r in d[g] if p!=0})>0]
print('carpetas con nombre distinto j0/j1:', len(dif), 'de', len(d), dif[:5])
tally('Match_WeaponSet', {'ret!=0': lambda c: c['ret']!=0})
print(collections.Counter(c['ret'] for g,c in calls('Match_WeaponSet')))
