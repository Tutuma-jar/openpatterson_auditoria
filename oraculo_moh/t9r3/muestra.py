# muestra.py: la muestra del 10 % de la 3.ª T9R (semilla 20261219), de las «igual» y de las excepciones de T9.
import csv, math, random, sys
r = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
t = sorted([x for x in r if x['tanda'] == 'T9'], key=lambda x: x['id'])
igual = [x for x in t if x['resultado'] == 'igual']
exc = [x for x in t if x['excepcion']]
rnd = random.Random(20261219)
mi = rnd.sample(igual, math.ceil(len(igual) / 10))
me = rnd.sample(exc, math.ceil(len(exc) / 10))
print(len(t), 'filas;', len(igual), 'igual;', len(exc), 'con excepción')
for titulo, m in (('IGUAL', mi), ('EXCEPCION', me)):
    print('==', titulo)
    for x in m:
        print(x['funcion'], '|', x['id'], '|', x['equivalente_port'][:60], '|', x['prueba'][:140], '|', x['excepcion'][:200])
