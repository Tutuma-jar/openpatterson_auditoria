import sys
rows=[]
for l in open(sys.argv[1]):
    l=l.strip()
    if not l or l.startswith('#') or l.startswith('@'): continue
    n=1
    if '*' in l.split()[0]:
        a,b=l.split('*',1); n=int(a); l=b
    rows += [l]*n
a,b=int(sys.argv[2]),int(sys.argv[3])
for i in range(a,b+1): print(i, rows[i-1])
