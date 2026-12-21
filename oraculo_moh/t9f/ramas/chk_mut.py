# Comprueba las mutaciones de un archivo MUT: OLD aparece una vez exactamente en el archivo del port, ids únicos.
# Uso: python chk_mut.py mut1.py
import sys, os, runpy
PORT = r'C:\Proyectos\Open Patterson\openpatterson_rust'
TESTS = {'t9_level2p', 't9_jugador', 't9_recogibles', 't9_partida', 'sim'}
m = runpy.run_path(sys.argv[1])['MUT']
ids = set()
mal = 0
for t in m:
    i, d, f, old, new, tests = t
    p = os.path.join(PORT, f)
    s = open(p, encoding='utf-8').read()
    n = s.count(old)
    prob = []
    if i in ids:
        prob.append('id repetido')
    ids.add(i)
    if n != 1:
        prob.append('OLD aparece %d veces' % n)
    if old == new:
        prob.append('OLD==NEW')
    if not set(tests) <= TESTS:
        prob.append('tests raros %s' % tests)
    if prob:
        mal += 1
        print('MAL', i, f, prob)
print('%d mutaciones, %d mal' % (len(m), mal))
