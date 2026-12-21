#!/bin/bash
# T3R3: regenera con el nativo las dos grabaciones del stick y compara con los .nativo del repo.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T3R3
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3r3/nat
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision
export CARGO_BUILD_JOBS=2
export ORACULO_TARGET=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_nativo
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
cd $W
cargo build --release -q -p oraculo > $L/build.log 2>&1 || { echo FALLO_BUILD > $L/fin.txt; exit 1; }
O=$CARGO_TARGET_DIR/release/oraculo.exe
for g in apuntar_stick_1_1 lanzar_stick_1_1; do
  $O entrada grabaciones/oraculo/$g.opgrab $L/$g.entrada.txt > $L/$g.entrada.log 2>&1
  $O nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$g.opgrab $L > $L/$g.nativo.log 2>&1
  $O filtrar $L/$g.traza.txt $L/$g.nativo >> $L/$g.nativo.log 2>&1
  if cmp -s $L/$g.nativo grabaciones/oraculo/$g.nativo; then echo "$g: identico" >> $L/fin.txt; else echo "$g: DISTINTO" >> $L/fin.txt; fi
done
echo FIN >> $L/fin.txt
