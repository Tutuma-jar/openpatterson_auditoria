#!/bin/sh
# correr.sh DIR PASOS: corre nativo_shell con DIR/entrada.txt (y DIR/vuelta.txt si está) y compara con el port.
set -e
D=$1; P=${2:-600}
B=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
V=""; [ -f "$D/vuelta.txt" ] && V="--vuelta $D/vuelta.txt"
$B/target/i686-pc-windows-msvc/release/nativo_shell.exe --entrada $D/entrada.txt --pasos $P --volcado $D/volcado.txt --cobertura $D/cobertura.txt $V > $D/nativo.log 2>&1 || { tail -5 $D/nativo.log; exit 1; }
VV=""; [ -f "$D/vuelta.txt" ] && VV="$D/vuelta.txt"
$B/target/pruebas/oraculo.exe shell "$OPENPATTERSON_DISC" $D/volcado.txt $VV > $D/comparacion.txt 2>&1 || true
head -c 3000 $D/comparacion.txt
