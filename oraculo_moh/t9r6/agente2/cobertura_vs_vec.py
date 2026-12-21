import os,json,hashlib,collections,sys
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
inv=json.load(open('vec_inv.json'))
dirs=inv['dirs']
grupos=collections.defaultdict(list); cobs={}
for d in dirs:
    fs=[f for f in os.listdir(B+d) if f.endswith('cobertura.txt')]
    if not fs: continue
    t=open(B+d+'/'+fs[0],encoding='utf-8',errors='replace').read()
    if 'src/level2p/' not in t: continue
    h=hashlib.md5(t.encode()).hexdigest()
    grupos[h].append(d)
    if h not in cobs:
        c={}
        for l in t.splitlines():
            x=l.split('\t')
            if len(x)>=3 and x[1].isdigit(): c[x[0]]=(int(x[1]),int(x[2]))
        cobs[h]=c
print('corridas distintas (por cobertura):',len(grupos))
json.dump({'grupos':grupos,'cobs':cobs},open('grupos.json','w'))
def tiene_vec(ds,fn):
    for d in ds:
        p=B+d+'/vectores/'+fn+'.txt'
        if os.path.exists(p) and os.path.getsize(p)>200: return d
    return None
def tiene_traza(ds):
    for d in ds:
        for f in os.listdir(B+d):
            if f.endswith('traza.txt') and os.path.getsize(B+d+'/'+f)>0: return d
    return None
for fn in sys.argv[1:]:
    tot=0;cub=0;sin=[];maxn=0
    for h,ds in grupos.items():
        n=cobs[h].get(fn,(0,-1))[0]
        if n==0: continue
        tot+=n; maxn=max(maxn,n)
        v=tiene_vec(ds,fn)
        if v: cub+=n
        else: sin.append((ds[0],n,cobs[h][fn][1],'traza' if tiene_traza(ds) else 'SIN TRAZA'))
    print('==',fn,'llamadas en corridas distintas',tot,'con vectores',cub,'max/corrida',maxn)
    for s in sin: print('    sin vectores:',s)
