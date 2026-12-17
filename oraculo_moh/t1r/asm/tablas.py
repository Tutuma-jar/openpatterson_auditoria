import struct,math
from fractions import Fraction
t=open('slus.text','rb').read()
def h(addr,n): o=addr-0x80010000; return list(struct.unpack('<%dh'%n,t[o:o+2*n]))
# quarter sine table 0x800347EC
q=h(0x800347EC,1025)
import decimal
decimal.getcontext().prec=50
def rs(a):
    a&=0xFFF
    if a<=0x400: return q[a]
    if a<=0x800: return q[0x800-a]
    if a<=0xC00: return -q[a-0x800]
    return -q[0x1000-a]
# exact round(sin*4096)
mpi=decimal.Decimal('3.14159265358979323846264338327950288419716939937510')
def dsin(x):
    s=decimal.Decimal(0);term=x;k=1;s=x
    for k in range(1,40):
        term=-term*x*x/((2*k)*(2*k+1)); s+=term
    return s
bad=[i for i in range(1025) if q[i]!=int((dsin(mpi*i/2048)*4096+decimal.Decimal('0.5')).to_integral_value(rounding=decimal.ROUND_FLOOR))]
print('cuarto seno distintos de round:',bad[:10],len(bad))
# rotmatrix table 0x8003040C: words sin|cos<<16 for 0..4095
w=struct.unpack('<4096I',t[0x8003040C-0x80010000:0x8003040C-0x80010000+4*4096])
bs=[a for a in range(4096) if ((w[a]&0xFFFF)^0x8000)-0x8000!=rs(a) or ((w[a]>>16)^0x8000)-0x8000!=rs(a+0x400)]
print('tabla RotMatrix distinta de rsin/rcos:',len(bs),bs[:5])
# sqrt table
s=h(0x8003440C,192)
bq=[k for k in range(192) if s[k]!=math.isqrt((k+64)<<18)]
print('sqrt distintos:',len(bq),bq[:5])
# negative k reads
allh=h(0x8003040C,8192+192)
def rt(k):
    if 0<=k<=191: return math.isqrt((k+64)<<18)
    if -2048<=k<=-1:
        ang=0x1000+(k>>1); return rs(ang) if k%2==0 else rs(ang+0x400)
    return 0
bn=[k for k in range(-2048,192) if allh[8192+k]!=rt(k)]
print('raiz_tabla distinta en -2048..191:',len(bn),bn[:5])
# ratan table: compare port fallback? just print checks
