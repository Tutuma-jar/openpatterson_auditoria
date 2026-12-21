#!/bin/bash
# Las corridas mata_12_<e>: piloto_recoger.py (el que se deja no se cura) en los mapas que se le pasan, de dos en dos.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b
mkdir -p mata
for e in "$@"; do echo $e; done | xargs -P 2 -I{} sh -c 'TRAMO=60 python piloto_recoger.py mata/mata_12_{} {} 6000 1 > mata/mata_12_{}.log 2>&1; echo "mata_12_{} $?"'
