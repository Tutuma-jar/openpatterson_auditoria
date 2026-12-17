import difflib,glob,sys
sel=sys.argv[1:] 
for f in sorted(glob.glob('*.nd.txt')):
    g=f[:-7]
    if sel and g not in sel: continue
    for k in ('d','c'):
        a=[l.split(' ',1)[1] for l in open(f'{g}.n{k}.txt')]
        b=[l.split(' ',1)[1] for l in open(f'{g}.p{k}.txt')]
        pa=[l.split(' ',1)[0] for l in open(f'{g}.n{k}.txt')]
        pb=[l.split(' ',1)[0] for l in open(f'{g}.p{k}.txt')]
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        ops=[o for o in sm.get_opcodes() if o[0]!='equal']
        print(g,k,'iguales',sum(o[2]-o[1] for o in sm.get_opcodes() if o[0]=='equal'),'de',len(a),len(b))
        for t,i1,i2,j1,j2 in ops[:8]:
            for i in range(i1,min(i2,i1+4)): print('   N',pa[i],a[i].strip().replace('None','-').replace('Some',''))
            if i2-i1>4: print('   N ...',i2-i1)
            for j in range(j1,min(j2,j1+4)): print('   P',pb[j],b[j].strip().replace('None','-').replace('Some',''))
            if j2-j1>4: print('   P ...',j2-j1)
