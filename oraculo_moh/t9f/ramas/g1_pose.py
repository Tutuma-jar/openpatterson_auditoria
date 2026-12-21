from vec import *
import collections, math
def q(s): return [int(x) for x in s.split(',')]
for fn in ('Pose_SlerpQuarter','Pose_Blend'):
    cnt=collections.Counter(); ncalls=0; ej={}; counts=collections.Counter()
    for g,c in calls(fn):
        ncalls+=1; n=c['args']['count']&0xFF; counts[(c['args']['count']>255, n)]+=1
        for i in range(n):
            a=q(c['antes']['pa[%d]'%i]); b=q(c['antes']['pb[%d]'%i])
            d=(sum(x*y for x,y in zip(a,b))+0x800)>>12
            if 0x1000-8<=d<=0x1000+8: k='igual (copia pa)'
            else:
                neg=d<0; dd=-d if neg else d
                lin = 0x1000-dd<140
                k=('lineal' if lin else 'slerp')+(' neg' if neg else ' pos')
                if not lin:
                    s=0x1000800-dd*dd
                    if (s>>12)<=0: k+=' s<=0'
            cnt[k]+=1; ej.setdefault(k,'%s@%d'%(g,c['paso']))
    print(fn, ncalls, 'llamadas', dict(cnt), ej)
    print('  count>255?', [k for k in counts if k[0]], 'cuentas', sorted(set(k[1] for k in counts)))
