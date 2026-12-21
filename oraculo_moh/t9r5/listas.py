# listas.py: por cada llamada a Powerups_Update de las carpetas dadas, flag, jugador (obj) y la lista antes/después.
import re, sys, glob, os
for d in sys.argv[1:]:
    f = os.path.join(d, 'vectores', 'Powerups_Update.txt')
    cur = None
    def show(c):
        if c is None: return
        def lst(pre):
            n = c.get(pre + 'numPowerups', 0)
            return [(c.get(f'{pre}powerups[{i}].kind'), c.get(f'{pre}powerups[{i}].time')) for i in range(n)]
        a, b = lst('a.'), lst('d.')
        if a or b:
            print(os.path.basename(d), 'paso', c['paso'], 'flag', c.get('flag'), 'obj', c.get('obj'), a, '->', b)
    for l in open(f, encoding='utf-8', errors='replace'):
        m = re.match(r'llamada (\d+) paso=(\d+)', l)
        if m:
            show(cur); cur = {'paso': int(m.group(2))}; continue
        m = re.match(r'  arg (\w+):[^=]*=(\S+)', l)
        if m: cur[m.group(1)] = m.group(2); continue
        m = re.match(r'  (despues )?\*obj\.ctl\.(numPowerups|powerups\[\d\]\.(kind|time))=(-?\d+)', l)
        if m:
            cur[('d.' if m.group(1) else 'a.') + m.group(2)] = int(m.group(4))
    show(cur)
