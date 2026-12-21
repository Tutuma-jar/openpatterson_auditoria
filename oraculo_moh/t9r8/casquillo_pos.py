# casquillo_pos.py (T9R 8.ª): la posición de cada casquillo de Player_Fire frente a la del tirador al final del paso
# (jugadores.txt, de la traza del nativo), que es la que compara partida_dos_jugadores con el port.
import glob, re, os
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
igual = dist = sin = 0
for f in sorted(glob.glob(os.path.join(V, '*', 'vectores', 'Player_Fire.txt'))):
    d = os.path.dirname(os.path.dirname(f)); g = os.path.basename(d)
    jt = os.path.join(d, 'jugadores.txt')
    js = {}
    if os.path.exists(jt):
        for l in open(jt, encoding='utf-8'):
            m = dict(x.split('=', 1) for x in l.split()[1:] if '=' in x)
            if 'paso' in m and 'pos.x' in m:
                js[(int(m['paso']), int(m['k']))] = (int(m['pos.x']), int(m['pos.y']), int(m['pos.z']))
    for c in open(f, encoding='utf-8', errors='replace').read().split('\nllamada ')[1:]:
        if not re.search(r'g_NumDelayedSounds \(ram:8009DFA0\): (\d+) -> \1', c) and 'g_NumDelayedSounds' not in c:
            continue
        h = re.search(r'mem (obj\[[0-9A-F]+\])\.ctl\.hOwner', c)
        if not h: continue
        o = re.escape(h.group(1))
        p = dict(re.findall(o + r'\.pos\.([xyz]): -?\d+ -> (-?\d+)', c))
        if len(p) < 3: continue
        p = tuple(int(p[k]) for k in 'xyz')
        paso = int(re.match(r'\d+ paso=(\d+)', c).group(1))
        cand = [js.get((paso, k)) for k in (0, 1)]
        if not any(cand):
            sin += 1; continue
        if p in cand: igual += 1
        else: dist += 1; print(g, paso, p, cand)
print(f'casquillos con jugadores.txt: {igual} en la posición del tirador al final del paso, {dist} distintos; {sin} sin jugadores.txt')
