#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T2R3_extra
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
cargo test --release -p game --test t2r3_scan -- --nocapture > C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2r3/scan.log 2>&1; echo "scan $?" >> C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2r3/scan.log
