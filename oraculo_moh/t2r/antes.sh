#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T2R_antes
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2r
cargo test --release -p oraculo --test t2_m02 la_bala_del_jugador -- --nocapture > $L/antes_bala.log 2>&1; echo "antes_bala $?" > $L/antes_resumen.txt
cargo test --release -p game --test disco la_granada_sale_de_la_mano -- --nocapture > $L/antes_granada.log 2>&1; echo "antes_granada $?" >> $L/antes_resumen.txt
echo FIN >> $L/antes_resumen.txt
