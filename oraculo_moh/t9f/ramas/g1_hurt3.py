from vec import *
for g, bit in (('mata2_12_5',0x40),('recoger_12_3',0x40),('radar_12_3',0x40),('expira_12_2_1292',0x80),('expira_12_2_1891',0x80),('toma_12_2_633',0x80)):
    iv = traza_intervalos(g, r'ctl\.powerFlags$', lambda v: v & bit)
    ps = pasos('Obj_Hurt', g).get(g, {})
    for k, tr in iv.items():
        dentro = [p for p in ps if any(a <= p < b for a, b in tr)]
        print(g, hex(bit), k, tr, 'Obj_Hurt en esos pasos:', len(dentro), sorted(dentro)[:8])
