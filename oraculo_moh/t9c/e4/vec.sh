#!/bin/bash
# vec.sh OPGRAB... : como t9b/vec.sh, con el nativo de t9c/e4/target_nativo (el de t9b más los campos propios del
# DropCtl en los vectores, --vectores-ctl) y la lista de t9b; deja la carpeta de al lado de la grabación y su
# jugadores.txt.
. /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b/env.sh
E4=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9c/e4
export ORACULO_TARGET="$(cygpath -w $E4/target_nativo)"
for f in "$@"; do
  d=${f%.opgrab}; n=$(basename $d)
  $T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w $f)" "$(cygpath -w $d)" --vectores "$(cygpath -w $T9B/lista_t9b.txt)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 > $d.out 2>&1
  python $T9B/jugadores.py $d/$n.traza.txt $d/jugadores.txt
  echo "$n $?"
done
