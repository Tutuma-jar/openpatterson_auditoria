#!/bin/bash
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T3R3
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3r3/migra
export ORACULO_TARGET=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_nativo
D="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
O=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision/release/oraculo.exe
cd $W
: > $L/fin.txt
for g in level2p_12_1 apuntar_level2p_12_1; do
  $O nativo "$D" grabaciones/oraculo/$g.opgrab $L > $L/$g.nativo.log 2>&1
  $O filtrar $L/$g.traza.txt $L/$g.nativo >> $L/$g.nativo.log 2>&1
  if diff -q <(tr -d '\r' < grabaciones/oraculo/$g.nativo) $L/$g.nativo >/dev/null; then echo "$g: identico" >> $L/fin.txt; else echo "$g: DISTINTO" >> $L/fin.txt; fi
done
echo FIN >> $L/fin.txt
