#!/bin/bash
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T2R_antes
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t2
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t2r2
: > $L/antes_resumen.txt
cargo test --release -p sim --lib la_mira_se_acerca_al_objeto_que_tapa_el_blanco > $L/antes_mira.log 2>&1; echo "antes_mira $?" >> $L/antes_resumen.txt
cargo test --release -p sim --lib el_jugador_invulnerable_no_pierde_salud > $L/antes_invuln.log 2>&1; echo "antes_invuln $?" >> $L/antes_resumen.txt
cargo test --release -p oraculo --test t2_m02 -- obj_hurt obj_trace_sphere obj_trace_line --nocapture > $L/antes_v.log 2>&1; echo "antes_v $?" >> $L/antes_resumen.txt
echo FIN >> $L/antes_resumen.txt
