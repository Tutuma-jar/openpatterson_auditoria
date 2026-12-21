#!/bin/bash
# t9g (sexto REHAZ de T9): vectores de unas funciones (LISTA, una por línea) en una ventana de pasos de una grabación,
# con el nativo de t9b/target_nativo_verif (como t9f/ven2.sh). Uso: ven.sh OPGRAB NOMBRE A-B LISTA
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
cd $B/t9g; mkdir -p ven
source $B/t9b/env.sh; export ORACULO_TARGET="$(cygpath -w $T9B/target_nativo_verif)"
n=$2
cp $1 ven/$n.opgrab
$T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w ven/$n.opgrab)" "$(cygpath -w ven/$n)" --vectores "$(cygpath -w $4)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 --vectores-pasos $3 ${EXTRA:-} > ven/$n.out 2>&1
r=$?
cp ven/$n.opgrab ven/$n/
echo "${3/-/ }" > ven/$n/ventana.txt
echo "$n $r"
