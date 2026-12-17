import os,sys,collections
base=sys.argv[1]
res=collections.Counter(); ej=[]
spec={"AnimCmd_Query.txt":("op",1,"ctx"),"AnimCmd_SetOnObj.txt":("op",1,"mask"),"AnimCmd_GetQuadrant.txt":("cmd",0,"ctx")}
for niv in sorted(os.listdir(base)):
    d=os.path.join(base,niv)
    if not os.path.isdir(d): continue
    for fn,(opn,ti,mk) in spec.items():
        p=os.path.join(d,fn)
        if not os.path.exists(p): continue
        calls=[];cur=None
        for l in open(p,encoding='utf-8',errors='replace'):
            if l.startswith('llamada '):
                cur={'h':l.strip()};calls.append(cur)
            elif cur is not None and l.startswith('  '):
                s=l.strip()
                if s.startswith('arg '+mk+':'): cur['mask']=int(s.split('=')[1])
                elif s.startswith('*obj.type='): cur['type']=int(s.split('=')[1])
                elif s.startswith('*obj.flags='): cur['flags']=int(s.split('=')[1])
                elif s.startswith('*obj.instance='): cur['inst']=int(s.split('=')[1])
                elif s.startswith('*%s.arg[%d]='%(opn,ti)) and 'targ' not in cur: cur['targ']=int(s.split('=')[1])
                elif s.startswith('*%s.h.flags='%opn) and 'hf' not in cur: cur['hf']=int(s.split('=')[1])
        for c in calls:
            res[(fn,'total')]+=1
            if c.get('mask',0)!=0: res[(fn,'mask')]+=1; continue
            t=c.get('targ')
            if t is None: res[(fn,'sin_op')]+=1; continue
            if t==c.get('type'):
                res[(fn,'tipo_propio')]+=1
                ej.append((niv,fn,c['h'],'inst',c.get('inst'),'hf',hex(c.get('hf',0)),'muerto',bool(c.get('flags',0)&0x20000000)))
            res[(fn,'tipo=%d'%t)]+=1
for k,v in sorted(res.items()): print(k,v)
for e in ej[:30]: print(e)
