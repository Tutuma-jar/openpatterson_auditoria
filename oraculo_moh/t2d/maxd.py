import glob,struct,re,collections
mx=0;n=0;desde=collections.Counter();top=[]
for f in glob.glob('w_*/vectores/Vec_AnglesTo.txt'):
    fr=to=None;d=None
    for line in open(f):
        line=line.strip()
        if line.startswith('llamada'): fr=to=None;paso=line
        elif line.startswith('desde'): d=line.split()[1]
        elif line.startswith('*from['): fr=bytes.fromhex(line.split('=')[1])
        elif line.startswith('*to['):
            to=bytes.fromhex(line.split('=')[1])
            a=struct.unpack('<3i',fr[:12]);b=struct.unpack('<3i',to[:12])
            dx=((b[0]-a[0])&0xffffffff);dx=(dx-(1<<32) if dx>=1<<31 else dx)>>16
            dz=((b[2]-a[2])&0xffffffff);dz=(dz-(1<<32) if dz>=1<<31 else dz)>>16
            m=max(abs(dx),abs(dz));n+=1;desde[d]+=1
            top.append((m,f,paso,d,dx,dz))
top.sort(reverse=True)
print(n,desde);print(*top[:5],sep='\n')
