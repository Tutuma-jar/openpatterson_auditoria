from vec import *
import struct
def by(c,k,desp=False):
    s=(c['despues'] if desp else c['antes']).get(k+'[0..32]')
    if s is None and desp: s=c['antes'].get(k+'[0..32]')
    return bytes(int(x,16) for x in s.split())
def v3(c):
    return struct.unpack('<3i', by(c,'v')[:12])
def dv(c):
    x,y,z=[abs(t) for t in v3(c)]; return x,y,z
tally('inl_DistV', {
 'x<y (intercambia)': lambda c: dv(c)[0]<dv(c)[1],
 'max(x,y)<z (intercambia con z)': lambda c: max(dv(c)[0],dv(c)[1])<dv(c)[2],
 'alguna componente negativa (abs)': lambda c: min(v3(c))<0,
 'y,z no nulos (suma >>2 cuenta)': lambda c: sorted(dv(c))[1]>0,
})
A=lambda c:c['args']
tally('inl_ApproxLen2', {
 'x<0': lambda c: A(c)['x']<0, 'z<0': lambda c: A(c)['z']<0,
 '|x|<|z| (m=x)': lambda c: abs(A(c)['x'])<abs(A(c)['z']),
 '|x|>=|z| (m=z)': lambda c: abs(A(c)['x'])>=abs(A(c)['z']),
 'm impar (>>1 trunca)': lambda c: min(abs(A(c)['x']),abs(A(c)['z']))%2==1,
})
tally('inl_MinOf', {'a>b (recorta al tope)': lambda c: A(c)['a']>A(c)['b'], 'a<=b': lambda c: A(c)['a']<=A(c)['b'], 'a<0': lambda c: A(c)['a']<0})
def vs(c): return struct.unpack('<3i', by(c,'v')[:12])
tally('inl_ToSV', {
 'componente negativa (>>16 aritmetico)': lambda c: min(vs(c))<0,
 'componente con |v>>16|>=0x8000 (trunca a s16)': lambda c: any(abs(t>>16)>=0x8000 for t in vs(c)),
 'componente con fraccion !=0': lambda c: any(t & 0xFFFF for t in vs(c)),
 'pad (s[6..8]) != 0': lambda c: by(c,'s')[6:8]!=b'\0\0',
})
