#!/bin/bash
# regenerar.sh: reescribe las trazas de regresión de grabaciones/ y los .estado de replay oraculo con el port del árbol.
set -u
R=/c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/target_t9
cd $R
cargo build -q --release -j 4 -p replay || exit 1
for g in grabaciones/*.opgrab; do "$CARGO_TARGET_DIR/release/replay.exe" "$OPENPATTERSON_DISC" "$g" --traza "${g%.opgrab}.traza" > /dev/null || echo "falló $g"; done
"$CARGO_TARGET_DIR/release/replay.exe" todas "$OPENPATTERSON_DISC" grabaciones 2>&1 | tail -1
"$CARGO_TARGET_DIR/release/replay.exe" oraculo "$OPENPATTERSON_DISC" grabaciones/oraculo --actualizar 1 2>&1 | tail -1
