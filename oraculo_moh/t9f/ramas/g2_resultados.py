from vec import *
import struct
def bajas(c,t):
    b=b''
    for o in range(0,0x20,4):
        n=t if o==0 else '%s+0x%X'%(t,o)
        x=next((v for k,v in c['mem'].items() if k==n or k.startswith(n+' (')),None)
        if x is None: break
        b+=struct.pack('<I', x[1]&0xffffffff)
    s=b.split(b'\0')[0].decode('latin1').split()
    return int(s[-1]) if s else None
def voces(c):
    x=next((v for k,v in c['mem'].items() if k.startswith('g_SoundQueueTail')),None)
    return 0 if not x else (x[1]-x[0])%8
tally('Match_ShowResults', {
 'g_MatchOver 0->1 (rama larga)': lambda c: c['mem'].get('g.g_MatchOver',(0,0))[1]==1,
 'ya acabada (vuelve sin hacer nada)': lambda c: 'g.g_MatchOver' not in c['mem'],
 'empate (sin voces)': lambda c: bajas(c,'g_ResultText1')==bajas(c,'g_ResultText2'),
 'gana P1': lambda c: bajas(c,'g_ResultText1')>bajas(c,'g_ResultText2'),
 'gana P2': lambda c: bajas(c,'g_ResultText1')<bajas(c,'g_ResultText2'),
 'voces==3': lambda c: voces(c)==3,
 'desde Player_AddKills (limite de bajas)': lambda c: c['desde']=='Player_AddKills',
})
for g,c in calls('Match_ShowResults'):
    print(g,c['paso'],c['desde'],bajas(c,'g_ResultText1'),bajas(c,'g_ResultText2'),voces(c), c['antes'].get('g_pPlayerObj.ctl.kills'))
