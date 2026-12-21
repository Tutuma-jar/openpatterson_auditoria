#!/bin/bash
# t9f: agh5, aho1 y aho2 a abda022 (la prueba de las bajas y de las voces de los resultados).
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9f
SUF=D FUENTES="mut1.py mut2.py" python mut.py ${IDS:-agh5 aho1 aho2} > mutD.out 2>&1
cat mutD/resumen.txt
