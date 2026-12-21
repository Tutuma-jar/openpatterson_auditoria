import sys,subprocess,struct
a=int(sys.argv[1],16); b=int(sys.argv[2],16)
d=open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r/asm/slus.text','rb').read()[a-0x80010000:b-0x80010000]
ws=[struct.unpack('<I',d[i:i+4])[0] for i in range(0,len(d),4)]
inp='\n'.join(' '.join('0x%02x'%x for x in d[i:i+4]) for i in range(0,len(d),4))
GTE={0x01:'rtps',0x06:'nclip',0x0c:'op',0x10:'dpcs',0x11:'intpl',0x12:'mvmva',0x13:'ncds',0x14:'cdp',0x16:'ncdt',0x1b:'nccs',0x1c:'cc',0x1e:'ncs',0x20:'nct',0x28:'sqr',0x29:'dcpl',0x2a:'dpct',0x2d:'avsz3',0x2e:'avsz4',0x30:'rtpt',0x3d:'gpf',0x3e:'gpl',0x3f:'ncct'}
for i,w in enumerate(ws):
    if (w>>25)==0x25:
        f=w&0x3f; print('%08X: COP2 %s sf=%d mx=%d v=%d cv=%d lm=%d (%08X)'%(a+4*i,GTE.get(f,hex(f)),(w>>19)&1,(w>>17)&3,(w>>15)&3,(w>>13)&3,(w>>10)&1,w)); continue
    r=subprocess.run(['C:/msys64/clang64/bin/llvm-mc.exe','--disassemble','-triple=mipsel','-mcpu=mips1'],input=' '.join('0x%02x'%x for x in struct.pack('<I',w)),capture_output=True,text=True)
    t=[l.strip() for l in r.stdout.splitlines() if l.strip() and not l.strip().startswith('.text')]
    print('%08X: %s'%(a+4*i,t[0] if t else '?? %08X'%w))
