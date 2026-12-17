"""Las llamadas 1..60 (las de antes) y las de los pasos 1440 en adelante de un archivo de vectores."""
import sys
src, dst = sys.argv[1], sys.argv[2]
out = open(dst, 'w', encoding='utf-8', newline='')
keep = True
n = 0
for line in open(src, encoding='utf-8', newline=''):
    if line.startswith('llamada '):
        k = int(line.split()[1]); p = int(line.split('paso=')[1])
        keep = k <= 60 or p >= 1440
        n += keep
    if line.startswith('#') or keep:
        out.write(line)
print(dst, n)
