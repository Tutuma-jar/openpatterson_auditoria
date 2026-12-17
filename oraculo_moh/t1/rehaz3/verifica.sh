#!/bin/bash
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t1
L=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t1/rehaz3/verif
mkdir -p $L
r() { n=$1; shift; "$@" > $L/$n.log 2>&1; echo "$n: $?"; }
r fmt cargo fmt --all -- --check
r clippy cargo clippy --workspace --all-targets -- -D warnings
r clippy_wasm cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings
r test cargo test --release --workspace
r todas cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones
r oraculo cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC"
cd tools/nativo
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target
r n_fmt cargo fmt --check
r n_clippy cargo clippy -- -D warnings
r n_test cargo test --release
