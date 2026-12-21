import sys
sys.path.insert(0, r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6r/mut')
from mutaciones import M
if sys.argv[1]=='lista':
    sel=sys.argv[2:] 
    for n,f,a,b,q in M:
        if not sel or n in sel: print(n, q)
    sys.exit(0)
n=sys.argv[2]
for nm,f,a,b,q in M:
    if nm==n:
        s=open(f,encoding='utf-8',newline='').read()
        aa=a if isinstance(a,list) else [a]; bb=b if isinstance(b,list) else [b]
        for x,y in zip(aa,bb):
            if s.count(x)!=1: print('no aplica', n, repr(x[:40]), s.count(x)); sys.exit(1)
            s=s.replace(x,y)
        open(f,'w',encoding='utf-8',newline='').write(s); sys.exit(0)
sys.exit(1)
