L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r2
W=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T1R_2_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t1
cd $W/tools/nativo
CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_nativo_antes cargo test --release --test gte_cruzado -- --nocapture > $L/antes_gc.log 2>&1; echo "gc $?" > $L/antes_resumen.txt
cd $W
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
cargo test --release -p app --lib pausa -- --nocapture > $L/antes_pausa.log 2>&1; echo "pausa $?" >> $L/antes_resumen.txt
cargo test --release -p oraculo --test t1_m13 inl_rand -- --nocapture > $L/antes_rand.log 2>&1; echo "rand $?" >> $L/antes_resumen.txt
cargo test --release -p sim --lib rand -- --nocapture > $L/antes_rand_sim.log 2>&1; echo "rand_sim $?" >> $L/antes_resumen.txt
echo FIN >> $L/antes_resumen.txt
