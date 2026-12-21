#!/bin/bash
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
: > $B/t9d/mut/resumen.txt
python $B/t9d/mut/mut.py > $B/t9d/mut/salida.log 2>&1
cat $B/t9d/mut/resumen.txt
bash $B/t9d/commits.sh 4f79cff > $B/t9d/commits.out 2>&1
cat $B/t9d/commits/resumen.txt
