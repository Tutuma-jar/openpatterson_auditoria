#!/bin/bash
set -u
R=/c/Users/Pablo/Documents/Proyectos/openpatterson_rust
V=C:/Users/Pablo/Documents/Proyectos/oraculo_moh
export CARGO_TARGET_DIR="$V/t9/target_t9"
cd $R
echo "-- fmt"; cargo fmt --all --check && echo fmt OK
echo "-- clippy"; cargo clippy --release -j 4 --workspace --all-targets -- -D warnings 2>&1 | grep -E "^(warning|error)|Finished" | head
echo "-- clippy wasm32"; cargo clippy --release -j 4 -p app --target wasm32-unknown-unknown -- -D warnings 2>&1 | grep -E "^(warning|error)|Finished" | head
bash $V/t9/verificar.sh
echo "-- nativo"; cd $R/tools/nativo
export OPENPATTERSON_DECOMP='C:\Users\Pablo\Documents\Proyectos\moh99_decomp' OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue' CARGO_TARGET_DIR="$V/target"
cargo fmt --check && echo nativo fmt OK
cargo clippy --release -j 4 --all-targets -- -D warnings 2>&1 | grep -E "^(warning|error)|Finished" | head
cargo test --release -j 4 2>&1 | grep -E "^test result|FAILED|panicked" | sort | uniq -c
echo "== fin final"
