# donde.py (t9g): para cada id, la última corrida (mut, mutb, mutc, mutv1..3): resultado, la prueba que falla y su
# mensaje (la primera línea tras «panicked at»). Uso: python donde.py id...
import os, re, sys
ORD = ['mut', 'mutb', 'mutc', 'mutv1', 'mutv2', 'mutv3']
def ultima(mid):
    r = None
    for d in ORD:
        f = os.path.join(d, 'resumen.txt')
        if not os.path.exists(f): continue
        for l in open(f, encoding='utf-8'):
            if l.startswith(mid + ' '): r = (d, l.strip())
    return r
for mid in sys.argv[1:]:
    u = ultima(mid)
    if not u: print(mid, 'SIN CORRER'); continue
    d, l = u
    est = l.split()[1]
    msg = ''
    lg = os.path.join(d, mid + '.log')
    if est == 'FALLA' and os.path.exists(lg):
        t = open(lg, encoding='utf-8', errors='replace').read().splitlines()
        for i, x in enumerate(t):
            if 'panicked at' in x:
                msg = (t[i + 1] if i + 1 < len(t) else '')[:230]; break
    pr = re.findall(r'(t9_\w+|sim) rc 101', l)
    print(f'{mid}\t{d}\t{est}\t{",".join(pr)}\t{msg}')
