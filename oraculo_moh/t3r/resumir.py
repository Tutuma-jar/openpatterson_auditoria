import re,sys
for v in sys.argv[1:]:
    print('==',v)
    cur=None; d={}
    for line in open(f'oraculo_{v}.log',encoding='utf-8',errors='replace'):
        m=re.match(r'grabaciones/oraculo.(\S+)\.opgrab: CAMBIA',line)
        if m: cur=m.group(1); d[cur]={'antes':[], 'ahora':[]}; continue
        m=re.match(r'\s+(antes|ahora):\s+(jugador\.\S+): desde el paso (\d+)',line)
        if m and cur: d[cur][m.group(1)].append((int(m.group(3)),m.group(2)))
    for k,x in d.items():
        a=min(x['antes']) if x['antes'] else None; b=min(x['ahora']) if x['ahora'] else None
        ya=[s for s,n in x['antes'] if n=='jugador.ctl.yaw']; yb=[s for s,n in x['ahora'] if n=='jugador.ctl.yaw']
        print(f'{k}: primera del jugador antes {a} ahora {b}; yaw antes {ya} ahora {yb}')
