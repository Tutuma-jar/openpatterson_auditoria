# Monta T6.md: el borrador con la tabla de mutaciones, la de funciones, la verificación y lo de compilar.
import subprocess, sys
B = 'C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/'
s = open(B + 'T6_borrador.md', encoding='utf-8').read()
s = s.replace('[TABLAMUT]', open(B + 'mut/tabla_mut.md', encoding='utf-8').read().rstrip('\n'))
s = s.replace('[TABLA]', open(B + 'csv/tabla.md', encoding='utf-8').read().rstrip('\n'))
s = s.replace('[VERIFICACION]', open(B + 'verif_texto.md', encoding='utf-8').read().rstrip('\n'))
s = s.replace('[COMPILA]', open(B + 'compila_texto.md', encoding='utf-8').read().rstrip('\n'))
assert '[' + 'TABLA' not in s and '[MUT' not in s and '[VERIF' not in s and '[COMPILA' not in s and '[REPLAY' not in s, 'quedan huecos'
open('C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/informes/T6.md', 'w', encoding='utf-8').write(s)
print(len(s.splitlines()), 'líneas')
