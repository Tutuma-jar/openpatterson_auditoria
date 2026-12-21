#!/bin/bash
# t9e (E1 de T9R 4.ª, pwr): más corridas de piloto_pot.py buscando tres potenciadores a la vez en el mismo jugador.
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9e
( TRAMO=80 CAMBIO=5600 python piloto_pot.py pila/pila_12_3 2 7000 1 > pila/pila_12_3.log 2>&1; echo "pila_12_3 $?" ) &
( TRAMO=80 CAMBIO=5600 python piloto_pot.py pila/pila_12_4 3 7000 1 > pila/pila_12_4.log 2>&1; echo "pila_12_4 $?" ) &
( TRAMO=80 CAMBIO=5600 python piloto_pot.py pila/pila_12_5s7 4 7000 1 7 > pila/pila_12_5s7.log 2>&1; echo "pila_12_5s7 $?" ) &
wait
