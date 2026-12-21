#!/bin/bash
# apply.sh: vectores de PlayerApplyOptions de unas corridas de vectores_t9 (en t9b/apply) y copia solo ese archivo.
. /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b/env.sh
export ORACULO_TARGET="$(cygpath -w $T9B/target_nativo)"
for n in recoger_12_2 mata2_12_6 dig_12_3 tipo_12_1_301; do
  f=$(ls /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9/$n/*.opgrab | head -1); d=$T9B/apply/$n; mkdir -p $d
  $T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w $f)" "$(cygpath -w $d)" --vectores "$(cygpath -w $T9B/lista_apply.txt)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 > $d.out 2>&1
  mkdir -p /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9/$n/vectores && cp $d/vectores/PlayerApplyOptions.txt /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9/$n/vectores/ && echo "$n $(grep -c '^llamada' $d/vectores/PlayerApplyOptions.txt)"
done
