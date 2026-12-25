import sys,zlib,struct
D=[[-4,0,-3,1],[2,-2,3,-1],[-3,1,-4,0],[3,-1,2,-2]]
C=(23,26,41)  # color de escena deducido de la captura de 1_1
def step(d,up): return d
def col(line):
    up=(240-line)/30; i=int(up); t=up-i
    h=[c>>1 for c in C]; d=[(c-b)>>2 for c,b in zip(C,h)]
    k=i-5
    return [b+dd*k+dd*t for b,dd in zip(h,d)] if 0<=k<3 else [0,0,0]
ex=lambda m:(m<<3)|(m>>2)
W,H,E=150,88,4; gap=8
def px(modo,x,l):
    c=[int(v+.5) for v in col(l+.5)]
    if modo==0:return [ex(v>>3) for v in c]
    if modo==1:return [ex(max(0,min(255,v+D[l&3][x&3]))>>3) for v in c]
    return c
rows=[]
for br in (1,3):
    for l in range(H):
        r=bytearray()
        for m in range(3):
            for x in range(W): r+=bytes(min(255,v*br) for v in px(m,x,l))*E
            if m<2: r+=bytes([200]*3)*gap
        rows+= [bytes(r)]*E
    if br==1: rows+=[bytes([200])*len(r)]*gap
w=len(rows[0])//3
raw=b''.join(b'\0'+r for r in rows)
ch=lambda t,b:struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
open(sys.argv[1],'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,len(rows),8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
print([tuple(int(v) for v in col(l)) for l in (0,45,88)])
