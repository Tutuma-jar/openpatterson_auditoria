import runpy,sys
B=r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f/ramas/'
M={}
for f in ['mut1.py','mut2.py','mut3.py']:
    for t in runpy.run_path(B+f)['MUT']: M[t[0]]=t
ids='agc1 agc2 bdp7 bex3 bgr3 bia3 ahq2 aho1 akt3 agh1 agh2 agh3 agh6 brf1 bdr1 bdr2 bdr4 bsw6 bsw1 bsw2 bsw5 ahp3 ahk2 ahk3 ahb5 aks1 akx3 akc1 akc2 ajn1 ajn2 ajn4 aje1 aje2 m3e ajb3 ajk1 ajk4 agk1 ahr2 ahr3 ahr5 m3c ajo1 ajo2 ahc1 ajm1 ajm2 ajc1 ajc12 ajc14 ajc3 ajc6 ajc7 ajc8 ajc9 aku5 ajd1 ajd2 ahe1 agv1 ahm1'.split()
for i in ids:
    t=M.get(i)
    if not t: print(i,'NO ENCONTRADA');continue
    print('=====',i,'|',t[1],'|',t[2]);print('OLD:',t[3]);print('NEW:',t[4])
