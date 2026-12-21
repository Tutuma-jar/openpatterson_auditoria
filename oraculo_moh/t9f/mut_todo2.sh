#!/bin/bash
# t9f, segunda pasada a ae603ac: todas menos las que ya fallaron a f088c7e (pasada1/fallan.txt), con mut3.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f
export FUENTES="mut1.py mut2.py mut3.py" SALTAR=pasada1/fallan.txt
SUF=A PARTE=0/3 python mut.py > mutA.out 2>&1 &
SUF=B PARTE=1/3 python mut.py > mutB.out 2>&1 &
SUF=C PARTE=2/3 python mut.py > mutC.out 2>&1 &
wait
cat mutA/resumen.txt mutB/resumen.txt mutC/resumen.txt | grep -v '^fin' > mut_ae603ac.txt
wc -l < mut_ae603ac.txt
