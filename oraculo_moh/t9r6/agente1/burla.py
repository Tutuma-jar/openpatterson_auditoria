# Player_UpdateDead: las llamadas que piden la vida nueva (g_LevelFlags gana 0x200/0x400) y si el otro pierde
# PL_CAN_TAUNT (0x8000000) en la memoria que escribe esa llamada.
import glob, re, os
R = r'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9'
tot = conb = 0
for f in sorted(glob.glob(R + '/*/vectores/Player_UpdateDead.txt')):
    g = f.split(os.sep)[-3] if os.sep in f else f.split('/')[-3]
    cur = None; lines = []
    def fin():
        global tot, conb
        if cur is None: return
        lf = [l for l in lines if 'g.g_LevelFlags' in l]
        if not lf: return
        m = re.search(r': (-?\d+) -> (-?\d+)', lf[0]); a, b = int(m[1]), int(m[2])
        if not ((b & 0x600) and not (a & 0x600)): return
        tot += 1
        fl = [l.strip() for l in lines if re.search(r'mem .*ctl\.flags|mem .*\+0x', l) and 'flags' in l]
        bur = [l for l in fl if 'ctl.flags' in l and (lambda mm: mm and (int(mm[1]) & 0x8000000) and not (int(mm[2]) & 0x8000000))(re.search(r': (-?\d+) -> (-?\d+)', l))]
        if bur: conb += 1
        print(g, cur, 'burla quitada:' if bur else 'sin burla', bur[:1])
    for l in open(f, encoding='utf-8', errors='replace'):
        if l.startswith('llamada '):
            fin(); cur = l.strip(); lines = []
        else: lines.append(l)
    fin()
print('peticiones', tot, 'con PL_CAN_TAUNT quitado al otro', conb)
