import os,sys,re,collections
base=sys.argv[1]
cnt=collections.Counter(); ej={}
for niv in sorted(os.listdir(base)):
    d=os.path.join(base,niv)
    if not os.path.isdir(d): continue
    for fn in ["AnimCmd_Query.txt","AnimCmd_SetOnObj.txt","AnimCmd_GetQuadrant.txt"]:
        p=os.path.join(d,fn)
        if not os.path.exists(p): continue
        cur=None
        for l in open(p,encoding='utf-8',errors='replace'):
            if l.startswith('llamada '):
                cur={'h':l.strip()}
            elif cur is not None and l.startswith('  *obj.flags='):
                f=int(l.split('=')[1])
                cnt[(niv,fn,'total')]+=1
                if f & 0x20000000:
                    cnt[(niv,fn,'muerto')]+=1
                    ej.setdefault((niv,fn),cur['h'])
for k,v in sorted(cnt.items()):
    if k[2]=='muerto': print(k,v,'de',cnt[(k[0],k[1],'total')],ej[(k[0],k[1])])
print('total muertos',sum(v for k,v in cnt.items() if k[2]=='muerto'),'de',sum(v for k,v in cnt.items() if k[2]=='total'))
