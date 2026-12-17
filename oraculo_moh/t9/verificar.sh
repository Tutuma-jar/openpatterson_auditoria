#!/bin/bash
# verificar.sh: en el árbol de trabajo (target_t9): pruebas del espacio (vectores_t7), las de cada tanda con sus datos,
# replay todas y replay oraculo.
set -u
R=/c/Users/Pablo/Documents/Proyectos/openpatterson_rust
V=C:/Users/Pablo/Documents/Proyectos/oraculo_moh
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR="$V/t9/target_t9"
cd $R
echo "== $(git log --oneline -1) $(git status --short | wc -l) cambios"
ORACULO_VECTORES="$V/vectores_t7" cargo test --release -j 4 --workspace --no-fail-fast 2>&1 | grep -E "^test result|FAILED|panicked|^error" | sort | uniq -c
for t in "t1_m13 vectores_t1" "t2_m02 vectores_t2" "t3_m01 vectores_t3" "t6_m05 vectores_t6" "t6_carga vectores_t6c" "t8_m07 vectores_t8" "t9_level2p vectores_t9"; do
  set -- $t
  echo "-- $1 ($2)"; ORACULO_VECTORES="$V/$2" cargo test --release -j 4 -p oraculo --test $1 2>&1 | grep -E "^test result|FAILED|panicked|left:|right:" | head -12
done
cargo build -q --release -j 4 -p replay
echo "-- todas"; "$CARGO_TARGET_DIR/release/replay.exe" todas "$OPENPATTERSON_DISC" grabaciones 2>&1 | tail -3
echo "-- oraculo"; "$CARGO_TARGET_DIR/release/replay.exe" oraculo "$OPENPATTERSON_DISC" 2>&1 | tail -1
echo "== fin"
