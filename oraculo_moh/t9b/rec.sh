#!/bin/bash
# Las corridas rec_12_<e>: piloto_recoger.py en los mapas que se le pasan, de dos en dos.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b
for e in "$@"; do echo $e; done | xargs -P 2 -I{} sh -c 'TRAMO=60 python piloto_recoger.py rec/rec_12_{} {} 5000 1 > rec/rec_12_{}.log 2>&1; echo "rec_12_{} $?"'
