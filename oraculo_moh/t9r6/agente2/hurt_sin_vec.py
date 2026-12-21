# Obj_Hurt en corridas sin vectores: ¿algún jugador con DAMAGE_UP/DOWN (bits 6/7) en esos pasos?
import os,re
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/'
for d in ('t9b/dig/dig_12_1','t9b/dig/dig_12_2','t9b/dig/dig_12_4','t9b/dig/dig_12_5','t9f/cob/pila_12_5s7'):
    ll=[f for f in os.listdir(B+d) if f.endswith('llamadas.txt')][0]
    tr=[f for f in os.listdir(B+d) if f.endswith('traza.txt')][0]
    pasos=set()
    for l in open(B+d+'/'+ll,encoding='utf-8',errors='replace'):
        p,_,r=l.partition(':')
        if 'Obj_Hurt=' in r: pasos.add(int(p))
    pf={'jugador.ctl.powerFlags':0,'obj[00050004].ctl.powerFlags':0}; paso=None; hits=[]
    for l in open(B+d+'/'+tr,encoding='utf-8',errors='replace'):
        if l[0]=='@':
            if paso in pasos and any(v&0xC0 for v in pf.values()): hits.append(paso)
            paso=int(l[2:]); continue
        k,_,v=l.rstrip().partition('=')
        if k in pf: pf[k]=int(v)
    print(d,'pasos con Obj_Hurt',len(pasos),'con DAMAGE_UP/DOWN de algun jugador',hits)
