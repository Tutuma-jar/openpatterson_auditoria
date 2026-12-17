#!/bin/bash
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/target_t9
echo "== $(git log --oneline -1)"
for t in "t4_m04 vectores_t4" "t5_m03 vectores_t5"; do set -- $t; echo "-- $1"; ORACULO_VECTORES="C:/Users/Pablo/Documents/Proyectos/oraculo_moh/$2" cargo test --release -j 4 -p oraculo --test $1 2>&1 | grep -E "^test result|FAILED|panicked|left:|right:" | head; done
echo "== fin"
