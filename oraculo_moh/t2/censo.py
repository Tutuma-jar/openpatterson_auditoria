import glob,sys,collections
fn=sys.argv[1]; campos=sys.argv[2:]
c=collections.Counter()
for f in glob.glob('*/'+fn+'.txt'):
    cur=None
    for l in open(f,encoding='utf-8'):
        l=l.strip()
        if l.startswith('llamada'):
            if cur is not None: c[tuple(cur.get(k) for k in ['desde']+campos)]+=1
            cur={}
        elif cur is None: continue
        elif l.startswith('desde'): cur['desde']=l.split()[1]
        else:
            for k in campos:
                if l.startswith(k+'='): cur[k]=l.split('=',1)[1][:40]
    if cur is not None: c[tuple(cur.get(k) for k in ['desde']+campos)]+=1
for k,v in sorted(c.items(),key=lambda x:-x[1]): print(v,k)
