L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r3
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T1R_3_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t1
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
cargo test --release -p oraculo --test t1_m13 obj_def_find -- --nocapture > $L/antes_objdef.log 2>&1; echo "antes_objdef $?" > $L/antes_resumen.txt
echo FIN >> $L/antes_resumen.txt
