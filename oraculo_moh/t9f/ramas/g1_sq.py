from vec import *
import collections
def tail(c):
    for k,a,d in c['memlist']:
        if k.startswith('g_SoundQueueTail'): return (a,d)
print('Push:', collections.Counter((c['desde'], tail(c), c['args']['delay']) for g,c in calls('SoundQueue_Push')))
print('Update:', collections.Counter((c['paso'], tuple(sorted((k,a,d) for k,a,d in c['memlist']))) for g,c in calls('SoundQueue_Update')))
print('Push pasos:', {g:sorted(d)[:6] for g,d in pasos('SoundQueue_Push').items() if len(d)>1})
