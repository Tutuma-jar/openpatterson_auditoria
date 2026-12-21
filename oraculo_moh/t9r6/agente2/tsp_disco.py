# Lee el ISO (MODE2/2352, form1: 24 bytes de cabecera, 2048 de datos) y mira numNormals (palabra 7, 0x1C) de cada .TSP
import struct,sys,collections
BIN=r'C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).bin'
f=open(BIN,'rb')
def sec(n,cnt=1):
    out=b''
    for i in range(cnt):
        f.seek((n+i)*2352+24); out+=f.read(2048)
    return out
pvd=sec(16)
assert pvd[1:6]==b'CD001'
root=pvd[156:156+34]
def walk(lba,size,path):
    d=sec(lba,(size+2047)//2048); i=0
    while i<len(d):
        l=d[i]
        if l==0:
            i=(i//2048+1)*2048; continue
        rec=d[i:i+l]; i+=l
        elba=struct.unpack('<I',rec[2:6])[0]; esz=struct.unpack('<I',rec[10:14])[0]
        fl=rec[25]; nl=rec[32]; name=rec[33:33+nl]
        if name in (b'\x00',b'\x01'): continue
        name=name.decode('latin1').split(';')[0]
        if fl&2: yield from walk(elba,esz,path+'/'+name)
        else: yield path+'/'+name,elba,esz
files=list(walk(struct.unpack('<I',root[2:6])[0],struct.unpack('<I',root[10:14])[0],''))
tsp=[x for x in files if x[0].upper().endswith('.TSP')]
print('archivos',len(files),'TSP',len(tsp))
c=collections.Counter(); nz=[]
for p,lba,sz in tsp:
    h=sec(lba,1)[:0x40]
    w=struct.unpack('<16i',h)
    c[w[7]]+=1
    if w[7]!=0: nz.append((p,w[7]))
print('numNormals (palabra 7):',dict(c))
print('distintos de 0:',nz[:20])
# tambien numVerts (palabra 5) para ver que la cabecera se lee bien
print('ejemplo',tsp[0][0],struct.unpack('<16i',sec(tsp[0][1],1)[:64]))
