#!/bin/bash
cd /c/Proyectos/OpenPatterson/openpatterson_rust
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/target_t9
echo "== $(git log --oneline -1)"
for t in "t4_m04 vectores_t4" "t5_m03 vectores_t5"; do set -- $t; echo "-- $1"; ORACULO_VECTORES="C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/$2" cargo test --release -j 4 -p oraculo --test $1 2>&1 | grep -E "^test result|FAILED|panicked|left:|right:" | head; done
echo "== fin"
