import glob,re,math,sys
for f in sorted(glob.glob(sys.argv[1]+'/*/Attachment_Launch.txt')):
    cur=None
    calls=[]
    for line in open(f,encoding='utf-8',errors='replace'):
        if line.startswith('llamada'):
            cur={'h':line.strip()}; calls.append(cur); continue
        if cur is None: continue
        m=re.match(r'\s+(?:arg )?\*?([\w\.\[\]]+)(?::\w+)?=(-?\d+)\s*$',line)
        if m and m.group(1) not in cur: cur[m.group(1)]=int(m.group(2))
    for c in calls:
        fl=c.get('flags',0)&0xFFFFFFFF; sp=c.get('speed')
        br='drop' if fl&0x20000000 else ('prev' if sp==-1 else ('scatter' if fl&0x80000000 else 'fwd'))
        rx=c.get('obj.rot.x',0)>>16; ry=c.get('obj.rot.y',0)>>16
        m02=c.get('obj.m.m[0][2]'); m22=c.get('obj.m.m[2][2]')
        print(f.split('\\')[-2] if '\\' in f else f.split('/')[-2], c['h'], br, 'rot.x',rx,'rot.y',ry,'m02',m02,'m22',m22, 'speed', (sp>>16) if sp not in (None,-1) else sp)
