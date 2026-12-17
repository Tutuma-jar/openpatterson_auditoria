import sys,os,re
base=sys.argv[1]
def leer(f):
    out=[];cur=None
    for l in open(f,encoding='utf-8',errors='replace'):
        if l.startswith('llamada'):
            p=l.split(); cur={'n':int(p[1]),'paso':int(p[2][5:]),'l':[]}; out.append(cur)
        elif cur: cur['l'].append(l.rstrip())
    return out
for g in sorted(os.listdir(base)):
    d=os.path.join(base,g)
    try:
        sr=leer(os.path.join(d,'Script_Run.txt')); md=leer(os.path.join(d,'Msg_SendMessageDirectly.txt'))
    except FileNotFoundError: continue
    md.sort(key=lambda c:c['n']); ns=[c['n'] for c in md]
    import bisect
    cnt=0; eff=0
    for c in sr:
        if not any('desde Msg_SendMessageDirectly' in x for x in c['l']): continue
        i=bisect.bisect_left(ns,c['n'])-1
        if i<0: continue
        m=md[i]
        if not any('desde UnregisterObjectMessages' in x for x in m['l']): continue
        cnt+=1
        mems=[x for x in c['l'] if x.strip().startswith('mem') and 'g_ScriptStack' not in x]
        if mems:
            eff+=1
            if eff<4: print(g,c['paso'],mems[:6])
    print(g,'REMOVED corridos',cnt,'con efectos',eff)
