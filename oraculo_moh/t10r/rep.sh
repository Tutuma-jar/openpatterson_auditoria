#!/bin/bash
# T10R: rehace con el nativo de HEAD (o el que haya en target_revision_nativo) las 15 corridas shell_* desde las
# entradas del repo y compara el volcado filtrado con el .nativo del repo. Uso: rep.sh SALIDA
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
G=$B/worktrees/T10R_n/grabaciones/oraculo
N=$B/target_revision_nativo/i686-pc-windows-msvc/release/nativo_shell.exe
OR=$B/t10r/oraculo.exe
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
S=$B/t10r/$1; mkdir -p $S
shift
for par in "$@"; do
  d=${par%%:*}; x=${par#*:}
  P=$(grep -c '' $B/t10/$d/volcado.txt)
  V=""; [ -f $G/shell_$x.vuelta ] && V="--vuelta $G/shell_$x.vuelta"
  $N --entrada $G/shell_$x.entrada --pasos $P $V --volcado $S/$x.vol > $S/$x.log 2>&1; e=$?
  $OR filtrar-shell $S/$x.vol $S/$x.nativo > /dev/null 2>&1
  if cmp -s $S/$x.nativo $G/shell_$x.nativo; then r=igual; else r=DISTINTO; fi
  VV=""; [ -f $G/shell_$x.vuelta ] && VV=$G/shell_$x.vuelta
  $OR shell "$OPENPATTERSON_DISC" $S/$x.vol $VV > $S/$x.cmp 2>&1
  echo "$x nativo=$e repo=$r $(head -2 $S/$x.cmp | tr '\n' ' ')"
done
