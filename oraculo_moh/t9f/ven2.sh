#!/bin/bash
# t9f: vectores de unas funciones (LISTA) en una ventana de pasos de una grabación, sin jugadores.txt (la partida
# entera de la corrida ya se compara en su carpeta de origen): ven2.sh OPGRAB NOMBRE A-B LISTA
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
cd $B/t9f; mkdir -p ven
source $B/t9b/env.sh; export ORACULO_TARGET="$(cygpath -w ${NATIVO_T:-$T9B/target_nativo})"
n=$2
cp $1 ven/$n.opgrab
$T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w ven/$n.opgrab)" "$(cygpath -w ven/$n)" --vectores "$(cygpath -w $4)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 --vectores-pasos $3 > ven/$n.out 2>&1
r=$?
cp ven/$n.opgrab ven/$n/
echo "${3/-/ }" > ven/$n/ventana.txt
echo "$n $r"
