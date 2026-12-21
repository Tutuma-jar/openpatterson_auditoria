# Lee del .bin del disco (ISO9660, MODE2/2352) el número de animaciones (SceneDef+0x548) de los .BSD de LEVEL2P.
import struct, sys
BIN = r'C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).bin'
f = open(BIN,'rb')
def sec(n):
    f.seek(n*2352+24); return f.read(2048)
def leer(lba, size):
    out=b''
    n=(size+2047)//2048
    for i in range(n): out+=sec(lba+i)
    return out[:size]
pvd = sec(16)
root = pvd[156:156+34]
def entradas(lba,size):
    d=leer(lba,size); i=0
    while i<len(d):
        l=d[i]
        if l==0: i=((i//2048)+1)*2048; continue
        e=d[i:i+l]; nl=e[32]; name=e[33:33+nl].decode('latin1')
        yield name.split(';')[0], struct.unpack('<I',e[2:6])[0], struct.unpack('<I',e[10:14])[0], e[25]&2
        i+=l
def buscar(path):
    lba,size=struct.unpack('<I',root[2:6])[0],struct.unpack('<I',root[10:14])[0]
    for comp in path.split('\\'):
        for n,l,s,d in entradas(lba,size):
            if n.upper()==comp.upper(): lba,size=l,s; break
        else: return None
    return leer(lba,size)
for m in range(1,8):
    p=f'DATA\\MSN12\\LVL{m}\\12_{m}.BSD'
    d=buscar(p)
    if d is None: print(p,'no'); continue
    s=d[0x800:]
    print(p,'numAnims=',struct.unpack('<i',s[0x548:0x54C])[0],'animsOff=',hex(struct.unpack('<i',s[0x544:0x548])[0]))

# Las tres extras de level2p_12_1 (personajes B/GI_p1, D/WermA_p2, armas Set1) y mata2_12_5.
def extra(p):
    d=buscar(p); s=d[0x800:]
    i32=lambda o: struct.unpack('<i',s[o:o+4])[0]
    na=i32(0x548); ab=i32(0x544)
    frames=[s[ab+8*k] for k in range(na)] if ab>0 else []
    nd=struct.unpack('<I',s[0x5A4:0x5A8])[0]
    defs=[]
    for k in range(nd):
        at=0x5A8+k*0x100
        idv=struct.unpack('<I',s[at+4:at+8])[0]; p8=i32(at+8)
        lst=None
        if p8!=-1:
            n=struct.unpack('<H',s[p8:p8+2])[0]
            lst=[(i32(p8+4+4*j)//8 if i32(p8+4+4*j)!=-1 else None) for j in range(n)]
        defs.append((hex(idv),lst))
    return na,frames,defs
if __name__=='__main__':
    tot=0
    for p in ['DATA\\TWOPLAYR\\PLAYERS\\B\\GI_P1.BSD','DATA\\TWOPLAYR\\PLAYERS\\D\\WERMA_P2.BSD','DATA\\TWOPLAYR\\WEAPONS\\SET1.BSD']:
        na,fr,defs=extra(p)
        print(p,'numAnims',na,'desplazamiento en el port',tot)
        print('  frames',fr)
        for idv,l in defs:
            if l: print('  def',idv,'anim',l)
        tot+=na
