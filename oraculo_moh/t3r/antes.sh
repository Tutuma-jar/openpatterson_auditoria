#!/bin/bash
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T3R_antes
export CARGO_BUILD_JOBS=2
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t3
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t3r/antes
mkdir -p $L
: > $L/resumen.txt
cargo build --release -p replay -p oraculo --tests > $L/build.log 2>&1; echo "build $?" >> $L/resumen.txt
for v in ninguna zoom dano vista detras; do
  T3R_VAR=$v cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=2 > $L/t3_$v.log 2>&1; echo "t3_$v $?" >> $L/resumen.txt
  T3R_VAR=$v cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/oraculo_$v.log 2>&1; echo "oraculo_$v $?" >> $L/resumen.txt
done
echo FIN >> $L/resumen.txt
