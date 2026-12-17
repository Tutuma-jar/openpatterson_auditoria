#!/bin/bash
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T2R_antes
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t2
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t2r
cargo test --release -p oraculo --test t2_m02 la_bala_del_jugador -- --nocapture > $L/antes_bala.log 2>&1; echo "antes_bala $?" > $L/antes_resumen.txt
cargo test --release -p game --test disco la_granada_sale_de_la_mano -- --nocapture > $L/antes_granada.log 2>&1; echo "antes_granada $?" >> $L/antes_resumen.txt
echo FIN >> $L/antes_resumen.txt
