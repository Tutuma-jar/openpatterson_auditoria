"""Coteja las llamadas de AnimCmd_Query de vectores_t4/1_3 con las de la corrida independiente de T4R2 (t4r2/q13)."""
import sys
def bloques(p):
    d = {}; cur = None; buf = []
    for line in open(p, encoding='utf-8', newline=''):
        if line.startswith('llamada '):
            if cur is not None: d[cur] = ''.join(buf)
            cur = int(line.split()[1]); buf = [line]
        elif cur is not None:
            buf.append(line)
    if cur is not None: d[cur] = ''.join(buf)
    return d
a = bloques(sys.argv[1]); b = bloques(sys.argv[2])
dif = [k for k in a if a[k] != b.get(k)]
print('en vectores_t4:', len(a), 'en t4r2:', len(b), 'distintas o ausentes:', len(dif), dif[:5])
print('pasos >=1440 en vectores_t4:', sum(1 for k in a if int(a[k].split('paso=')[1].split()[0]) >= 1440))
