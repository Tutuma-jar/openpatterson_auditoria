#!/bin/bash
# t9e (E1 de T9R 4.ª): pila_12_<nivel> con piloto_pot.py, el 0 se deja matar hasta CAMBIO y luego el 1.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9e
for e in 1 4; do ( TRAMO=60 CAMBIO=3600 python piloto_pot.py pila/pila_12_$((e+1)) $e 6000 1 > pila/pila_12_$((e+1)).log 2>&1; echo "pila_12_$((e+1)) $?" ) & done
wait
