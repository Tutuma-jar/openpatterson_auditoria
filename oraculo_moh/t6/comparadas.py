# Llamadas de cada función de T6 dentro del tramo que comparan las pruebas de los guiones (antes del corte de cada
# corrida: el paso `hasta` o el de la vida nueva del nativo), de los registros de llamadas de las 28 corridas.
import glob, os, json, re
CORTE={'1_3':420,'4_1':1718,'4_2':1576,'4_3':790,'5_1':448,'5_3':1181,'5_4':908,'7_1':859,'7_2':1508,'9_2':427,'arma_fija_9_4':135}
fs=[l.strip() for l in open('lista.txt') if l.strip()]
tot={f:0 for f in fs}; dentro={f:0 for f in fs}; grab={f:set() for f in fs}
for p in [q for q in glob.glob('w_*/*.llamadas.txt') if not re.search('cabeceo|largo|agachado', q)]:
    g=os.path.basename(p).replace('.llamadas.txt','')
    c=g.replace('nivel_','')
    lim=CORTE.get(c, 10**9)
    for line in open(p):
        k,_,rest=line.partition(':')
        try: paso=int(k)
        except: continue
        for kv in rest.split():
            f,_,n=kv.rpartition('=')
            if f in tot:
                n=int(n); tot[f]+=n
                if paso<lim: dentro[f]+=n; grab[f].add(c)
json.dump({f:[tot[f],dentro[f],len(grab[f])] for f in fs}, open('comparadas.json','w'), indent=0)
for f in fs: print(f, tot[f], dentro[f], len(grab[f]))
