import json,collections
from vec_scan import calls, iv, B
def keep(k): return True
inv=json.load(open('vec_inv.json'))['inv']
def alen2(dx,dz):
    dx=abs(dx);dz=abs(dz)
    return dx+dz-(min(dx,dz)>>1)
def trunc_div(a,b):
    q=abs(a)//abs(b); return q if (a>=0)==(b>0) else -q
def ash(x,n): return x>>n
vistos={}
for d,s,k in inv['Player_OnTouch']: vistos.setdefault(k,d)
mal=[]; n=0; top=0; ej=[]; mx=0; dmin=10**9; nd=0
for k,d in vistos.items():
    for x in calls(B+d+'/vectores/Player_OnTouch.txt', keep):
        a=x['a']; ar=x['args']
        if ar.get('obj')!='obj[00040003]' or ar.get('other')!='obj[00050004]': continue
        if iv(a.get('obj.flags'))&0x20000000 or iv(a.get('other.flags'))&0x20000000: continue
        dx=iv(a.get('obj.pos.x'))-iv(a.get('other.pos.x')); dz=iv(a.get('obj.pos.z'))-iv(a.get('other.pos.z'))
        dd=alen2(dx,dz)
        if dd>0x012C0000: continue
        n+=1; dmin=min(dmin,dd>>16)
        kk=trunc_div(0x9600,dd>>16)
        for dv in (dx,dz):
            r=abs(ash(dv,2)*kk); s_=(r>>6)+(r>>10)
            p= s_-(dv>>1) if dv>0 else s_+(dv>>1)
            mx=max(mx,p)
            if p>0x320000:
                top+=1
                if len(ej)<8: ej.append('%s@%d d=%d push=%x'%(d,x['paso'],dd>>16,p))
        # comprobar contra el vector
        b=x['d']
        if 'obj.move.x' in b:
            exp=[]
            for dv in (dx,dz):
                r=abs(ash(dv,2)*kk); s_=(r>>6)+(r>>10)
                p= s_-(dv>>1) if dv>0 else s_+(dv>>1)
                p=min(p,0x320000)
                exp.append(p if dv>0 else -p)
            got=(iv(b.get('obj.move.x'))-iv(a.get('obj.move.x')), iv(b.get('obj.move.z',a.get('obj.move.z')))-iv(a.get('obj.move.z')))
            nd+=1
            if tuple(exp)!=got: mal.append((d,x['paso'],exp,got))
print('llamadas con choque',n,'pasos con tope (eje)',top,'max push %x'%mx,'dmin',dmin,'con despues',nd)
print(ej)
print('no cuadran',len(mal),mal[:3])
