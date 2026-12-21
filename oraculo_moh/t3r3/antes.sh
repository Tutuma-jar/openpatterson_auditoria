#!/bin/bash
# T3R3: las pruebas de E5 y E6 fallan sin su arreglo (worktree T3R3_antes en 336bf24).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T3R3_antes
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3r3/antes
S=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3r3/variante.py
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t3
cd $W
: > $L/resumen.txt
for v in ninguna triangulo sinrama flag tope cruceta muerto; do
  git checkout -q -- crates tools
  python -I $S $v >> $L/resumen.txt 2>&1
  git diff > $L/$v.diff
  cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=2 > $L/$v.t3.log 2>&1; t=$?
  cargo test --release -p game --test disco ametralladora -- --nocapture --test-threads=2 > $L/$v.disco.log 2>&1; d=$?
  cargo run --release -q -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1; o=$?
  echo "$v t3=$t disco=$d oraculo=$o $(grep -hE '^test .*FAILED' $L/$v.t3.log $L/$v.disco.log | tr '\n' ' ')" >> $L/resumen.txt
done
git checkout -q -- crates tools
echo FIN >> $L/resumen.txt
