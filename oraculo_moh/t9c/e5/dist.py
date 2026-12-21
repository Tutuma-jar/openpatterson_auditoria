import math
def line(p,q):
    d=[q[i]-p[i] for i in range(3)]; n=math.sqrt(sum(x*x for x in d)); return p,[x/n for x in d]
def dist(L,c):
    p,d=L; v=[c[i]-p[i] for i in range(3)]; t=sum(v[i]*d[i] for i in range(3))
    w=[v[i]-t*d[i] for i in range(3)]; return t, math.sqrt(sum(x*x for x in w)), math.hypot(w[0],w[2])
nat=line((-161144832/65536,47013888/65536,170364928/65536),(-156434432/65536,46399488/65536,137625600/65536))
por=line((-2592,737,3231),(-2470,720,2625))
parts={0:((-2498,691,2504),50),1:((-2489,623,2335),30),2:((-2496,691,2329),70),3:((-2498,815,2336),70),
 'bound':((-2483,777,2330),200),'pos':((-2482,877,2330),100)}
for k,(c,r) in parts.items():
    for nm,L in (('nat',nat),('port',por)):
        t,d3,dxz=dist(L,c); print(k,nm,'r=%d t=%.0f d3=%.1f dxz=%.1f'%(r,t,d3,dxz))
for nm,L in (('nat',nat),('port',por)):
    d=L[1]; print(nm,'rumbo', math.degrees(math.atan2(d[0],d[2]))*4096/360%4096)
# intersección en planta de las dos rectas (¿el mismo punto de mira?)
a=(-2549,3221); b=(-2592,3231)
import math
def dv(u): r=math.radians(u*360/4096); return (math.sin(r),math.cos(r))
d1=dv(1954.85); d2=(122/math.hypot(122,606),-606/math.hypot(122,606))
det=d1[0]*(-d2[1])-(-d2[0])*d1[1]
rx,rz=b[0]-a[0],b[1]-a[1]
t=(rx*(-d2[1])-(-d2[0])*rz)/det; s=(d1[0]*rz-d1[1]*rx)/det
print('cruce t=%.0f s=%.0f punto=(%.0f,%.0f)'%(t,s,a[0]+t*d1[0],a[1]+t*d1[1]))
