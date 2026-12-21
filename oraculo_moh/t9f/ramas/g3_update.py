# Player_Update: ramas vistas en los pasos que compara partida_dos_jugadores (jugadores.txt, paso < acuerdo).
import os, collections
from vec import RAIZ
base = os.path.join(RAIZ, 'vectores_t9')
def jug(g):
    d = {}
    for l in open(os.path.join(base, g, 'jugadores.txt')):
        kv = dict(x.split('=') for x in l.split()[1:])
        kv = {k: int(v) for k, v in kv.items()}
        d[(kv['paso'], kv['k'])] = kv
    return d
def acuerdo(g):
    p = os.path.join(base, g, 'acuerdo.txt')
    if not os.path.exists(p): return 10**9
    return int(open(p).read().split()[0])
def main():
    global B,E,total
    B = collections.Counter(); E = collections.defaultdict(list); total = 0
    def hit(k, g, p):
        nonlocal_dummy=0
        B[k] += 1
        if len(E[k]) < 3: E[k].append('%s@%d' % (g, p))
    for g in sorted(os.listdir(base)):
        if not os.path.exists(os.path.join(base, g, 'jugadores.txt')): continue
        J = jug(g); hasta = acuerdo(g)
        for (p, k), v in sorted(J.items()):
            if p >= hasta: continue
            total += 1
            pr = J.get((p - 1, k))
            f = v['ctl.flags']
            if v['pos.y'] > 0x13880000: hit('caida mortal pos.y>5000', g, p)
            if v['health'] <= 0: hit('muerto (health<=0)', g, p)
            if pr and pr['health'] > 0 and v['health'] <= 0: hit('muere en el paso (ST_DIED->StartDeath)', g, p)
            if f & 0x20: hit('PL_AIMING', g, p)
            if f & 0x40: hit('PL_SCOPE (francotirador)', g, p)
            if f & 0x200000: hit('PL_SMOOTH_ZOOM', g, p)
            if f & 0x8000000: hit('PL_CAN_TAUNT', g, p)
            if f & 0x6000000: hit('burla pedida (PL_TAUNT_MASK)', g, p)
            if not pr: continue
            pf = pr['ctl.flags']
            if (f & 2) and not (pf & 2): hit('se agacha (CTL_CROUCH, sin PL_CROUCHED)', g, p)
            if (pf & 2) and not (f & 2): hit('se levanta (Player_SetStanding)', g, p)
            if v['ctl.slot'] != pr['ctl.slot']: hit('cambia de ranura', g, p)
            if v['ojo'] != pr['ojo']: hit('el ojo se mueve hacia eyeHeightGoal', g, p)
            if v['height'] != pr['height']: hit('cambia height', g, p)
            dy = v['pos.y'] - pr['pos.y']
            if dy < -0x100000 and v['health'] > 0: hit('salto (dy<-16 unidades)', g, p)
            if dy < -0x40000 and v['health'] > 0 and v['ctl.powerFlags'] & (1 << 8): hit('salto con POWER_AIR', g, p)
            if v['ctl.powerFlags'] & (1 << 15): hit('POWER_BLINK puesto', g, p)
            dxz = abs(v['pos.x'] - pr['pos.x']) + abs(v['pos.z'] - pr['pos.z'])
            if dxz > 0x2000000 and v['health'] > 0 and pr['health'] > 0: hit('salto de posicion (transporte BLINK)', g, p)
            if v['ctl.numPowerups'] != pr['ctl.numPowerups']: hit('cambia numPowerups', g, p)
    print('pasos de jugador comparados:', total)
    for k in sorted(B): print('  %-45s %6d %s' % (k, B[k], ' '.join(E[k])))
if __name__ == '__main__':
    main()
