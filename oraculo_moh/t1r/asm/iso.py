import struct,sys
B=open(r"C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).bin",'rb')
def sec(n):
    B.seek(n*2352+24); return B.read(2048)
pvd=sec(16); root=pvd[156:156+34]
lba,size=struct.unpack('<I',root[2:6])[0],struct.unpack('<I',root[10:14])[0]
d=b''.join(sec(lba+i) for i in range((size+2047)//2048))
i=0
while i<len(d):
    l=d[i]
    if l==0: i=(i//2048+1)*2048; continue
    nl=d[i+32]; name=d[i+33:i+33+nl].decode('latin1')
    if name.startswith('SLUS'):
        fl,fs=struct.unpack('<I',d[i+2:i+6])[0],struct.unpack('<I',d[i+10:i+14])[0]
        data=b''.join(sec(fl+k) for k in range((fs+2047)//2048))[:fs]
        print(name,fs)
        tx=struct.unpack('<I',data[0x18:0x1c])[0]; ts=struct.unpack('<I',data[0x1c:0x20])[0]
        print(hex(tx),ts)
        open('slus.text','wb').write(data[0x800:0x800+ts])
    i+=l
