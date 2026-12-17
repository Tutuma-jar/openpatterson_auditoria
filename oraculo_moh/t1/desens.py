import sys,subprocess
a=int(sys.argv[1],16); b=int(sys.argv[2],16)
d=open('slus.text','rb').read()[a-0x80010000:b-0x80010000]
out=[]
for i in range(0,len(d),4):
    w=d[i:i+4]
    r=subprocess.run(['C:/msys64/clang64/bin/llvm-mc.exe','--disassemble','-triple=mipsel','-mcpu=mips1'],input=' '.join('0x%02x'%x for x in w),capture_output=True,text=True)
    t=[l.strip() for l in r.stdout.splitlines() if l.strip() and not l.strip().startswith('.text')]
    print('%08X: %08X  %s'%(a+i,int.from_bytes(w,'little'),t[0] if t else '?? '+r.stderr.strip()[:40]))
