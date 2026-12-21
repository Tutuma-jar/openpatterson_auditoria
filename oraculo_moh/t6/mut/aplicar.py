import sys
sys.path.insert(0, r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/mut')
from mutaciones import M, M2, M3, M4, M5, M6, M7
import os
if os.environ.get("TANDA")=="2": M=M2
if os.environ.get("TANDA")=="3": M=M3
if os.environ.get("TANDA")=="4": M=M4
if os.environ.get("TANDA")=="5": M=M5
if os.environ.get("TANDA")=="6": M=M6
if os.environ.get("TANDA")=="7": M=M7
if sys.argv[1]=='lista':
    for n,f,a,b,q in M:
        if q!='skip': print(n, q.replace(' ',','))
    sys.exit(0)
n=sys.argv[2]
for nm,f,a,b,q in M:
    if nm==n:
        s=open(f,encoding='utf-8').read()
        aa=a if isinstance(a,list) else [a]; bb=b if isinstance(b,list) else [b]
        for x,y in zip(aa,bb):
            if s.count(x)!=1: print('no aplica', n, s.count(x)); sys.exit(1)
            s=s.replace(x,y)
        open(f,'w',encoding='utf-8').write(s); sys.exit(0)
sys.exit(1)
