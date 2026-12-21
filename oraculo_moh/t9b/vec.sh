#!/bin/bash
# vec.sh OPGRAB... : corre cada grabación en el nativo de t9b (con el PickupCtl tipado) con los vectores de
# lista_t9b.txt, en la carpeta de al lado de la grabación (sin .opgrab), y saca su jugadores.txt.
. /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b/env.sh
export ORACULO_TARGET="$(cygpath -w $T9B/target_nativo)"
for f in "$@"; do
  d=${f%.opgrab}; n=$(basename $d)
  $T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w $f)" "$(cygpath -w $d)" --vectores "$(cygpath -w $T9B/lista_t9b.txt)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 > $d.out 2>&1
  python $T9B/jugadores.py $d/$n.traza.txt $d/jugadores.txt
  echo "$n $?"
done
