#!/bin/bash
# verificar_commit.sh COMMIT|aqui: pruebas del espacio (vectores_t7), t8_m07 (vectores_t8), replay todas y replay oraculo;
# un commit va en un worktree temporal (target_t8w); «aqui», en el árbol de trabajo (target_t8).
set -u
C=$1
R=/c/Users/Pablo/Documents/Proyectos/openpatterson_rust
W=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/t8_commit
V=C:/Users/Pablo/Documents/Proyectos/oraculo_moh
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
if [ "$C" = aqui ]; then
  export CARGO_TARGET_DIR="$V/target_t8"; cd $R
else
  export CARGO_TARGET_DIR="$V/target_t8w"; cd $R
  git worktree remove --force $W 2>/dev/null
  git worktree add --detach $W $C >/dev/null 2>&1 || { echo "no worktree"; exit 2; }
  cd $W
fi
echo "== $C $(git log --oneline -1)"
ORACULO_VECTORES="$V/vectores_t7" cargo test --release --workspace --no-fail-fast 2>&1 | grep -E "^test result|FAILED|panicked|^error" | sort | uniq -c
echo "-- t8_m07"; ORACULO_VECTORES="$V/vectores_t8" cargo test --release -p oraculo --test t8_m07 2>&1 | grep -E "^test result|FAILED|panicked"
cargo build -q --release -p replay
echo "-- todas"; "$CARGO_TARGET_DIR/release/replay.exe" todas "$OPENPATTERSON_DISC" grabaciones 2>&1 | tail -1
echo "-- oraculo"; "$CARGO_TARGET_DIR/release/replay.exe" oraculo "$OPENPATTERSON_DISC" 2>&1 | tail -1
if [ "$C" != aqui ]; then cd $R; git worktree remove --force $W; git worktree prune; fi
echo "== fin $C"
