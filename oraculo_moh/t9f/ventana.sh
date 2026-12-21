#!/bin/bash
# t9f: vectores de toda lista_t9b en una ventana de pasos de una corrida de piloto: ventana.sh GRAB NOMBRE A-B
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
cd $B/t9f; mkdir -p ven
source $B/t9b/env.sh; export ORACULO_TARGET="$(cygpath -w $T9B/target_nativo)"
g=$1; n=$2
cp $B/t9e/pila/$g.opgrab ven/$n.opgrab
$T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w ven/$n.opgrab)" "$(cygpath -w ven/$n)" --vectores "$(cygpath -w ${LISTA:-$T9B/lista_t9b.txt})" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 --vectores-pasos $3 > ven/$n.out 2>&1
r=$?
python $T9B/jugadores.py ven/$n/$n.traza.txt ven/$n/jugadores.txt
echo "$n $r"
