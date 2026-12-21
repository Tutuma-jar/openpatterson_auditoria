# gen.py DIR "400 U 40 X 60": escribe DIR/entrada.txt; números = fotogramas sin nada, letras = 4 fotogramas del botón.
import sys
B = dict(U='1000', D='4000', L='8000', R='2000', X='0040', T='0010', S='0800')
d, seq = sys.argv[1], sys.argv[2].split()
out = ['@fotogramas']
gap = 40
for t in seq:
    if t.isdigit():
        out.append(f'{t}*0000')
    else:
        n = 1
        if '*' in t:
            t, n = t.split('*'); n = int(n)
        for _ in range(n):
            out.append(f'4*{B[t]}')
            out.append(f'{gap}*0000')
import os; os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'entrada.txt'), 'w').write('\n'.join(out) + '\n')
