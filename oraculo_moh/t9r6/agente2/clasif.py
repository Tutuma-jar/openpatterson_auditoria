import os,re,collections
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
L2=[];LV=[]
for p in open('cob_list.txt').read().split():
    t=open(B+p,encoding='utf-8',errors='replace').read()
    n2=t.count('src/level2p/'); n1=len(re.findall(r'src/level/',t))
    d=os.path.dirname(B+p)
    (L2 if n2>0 else LV).append(p)
print('L2',len(L2),'LV',len(LV))
for p in LV: print('LEVEL',p)
open('l2_cob.txt','w').write('\n'.join(L2))
