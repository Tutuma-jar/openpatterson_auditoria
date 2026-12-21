#!/bin/bash
# t9f: todas las mutaciones (las de E1-E3 y antes, y las del barrido) en tres trozos a la vez.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f
SUF=A PARTE=0/3 python mut.py > mutA.out 2>&1 &
SUF=B PARTE=1/3 python mut.py > mutB.out 2>&1 &
SUF=C PARTE=2/3 python mut.py > mutC.out 2>&1 &
wait
cat mutA/resumen.txt mutB/resumen.txt mutC/resumen.txt | grep -v '^fin' > mut_todas.txt
grep -c . mut_todas.txt
