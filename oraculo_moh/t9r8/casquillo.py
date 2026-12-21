# casquillo.py (T9R 8.ª): en las llamadas de Player_Fire de vectores_t9 que crean el casquillo (g_NumDelayedSounds
# sube), qué tono (ctl.pitch) y qué posición deja el nativo en el objeto nuevo, frente a la posición del tirador.
import glob, re, os, collections
V = r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
tonos = collections.Counter(); pos_igual = pos_dist = pos_falta = n = 0
for f in sorted(glob.glob(os.path.join(V, '*', 'vectores', 'Player_Fire.txt'))):
    g = f.split(os.sep)[-3]
    llam = open(f, encoding='utf-8', errors='replace').read().split('\nllamada ')
    for c in llam:
        if not re.search(r'mem g_NumDelayedSounds \(ram:8009DFA0\): (\d+) -> (\d+)', c):
            continue
        a, d = map(int, re.search(r'mem g_NumDelayedSounds \(ram:8009DFA0\): (\d+) -> (\d+)', c).groups())
        if d != a + 1:
            continue
        n += 1
        tiro = {k: int(v) for k, v in re.findall(r'\n  \*obj\.pos\.([xyz])=(-?\d+)', c)}
        h = re.search(r'mem (obj\[[0-9A-F]+\])\.ctl\.hOwner', c)
        if not h:
            pos_falta += 1; continue
        o = re.escape(h.group(1))
        t = re.search(o + r'\.ctl\.pitch: -?\d+ -> (-?\d+)', c)
        tonos[t.group(1) if t else 'sin cambio (ya lo tenía)'] += 1
        p = {k: int(v) for k, v in re.findall(o + r'\.pos\.([xyz]): -?\d+ -> (-?\d+)', c)}
        if len(p) < 3:
            pos_falta += 1
        elif p == tiro:
            pos_igual += 1
        else:
            pos_dist += 1; print(g, 'pos distinta', p, tiro)
print(f'{n} casquillos creados; ctl.pitch: {dict(tonos)}; posición = la del tirador en {pos_igual}, distinta en {pos_dist}, sin los tres campos en {pos_falta}')
