import sys
lado=int(sys.argv[1]); out=sys.argv[2]; INI=int(sys.argv[3]) if len(sys.argv)>3 else 240
L=[]
for i in range(3000):
    b=0; ry=0x80
    if i in (40,60,80): b|=0x20
    if 100<=i<130: ry=0xFF
    k=(i-130)%90
    if 130<=i<400 and k<6: b|=0x40
    c=0
    if INI<=i<INI+lado: c|=0x8
    if INI+lado<=i<800: c|=0x1000
    L.append((b,ry,c))
open(out,'w').write(''.join('%04X 80 %02X 80 80 | %04X 80 80 80 80\n'%(b,ry,c) for b,ry,c in L))
