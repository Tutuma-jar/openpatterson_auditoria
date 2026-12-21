#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T1R_3
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t1
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r3
cargo fmt --all -- --check > $L/fmt.log 2>&1; echo "fmt $?" > $L/resumen.txt
cargo clippy --workspace --all-targets -- -D warnings > $L/clippy.log 2>&1; echo "clippy $?" >> $L/resumen.txt
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $L/wasm.log 2>&1; echo "wasm $?" >> $L/resumen.txt
cargo test --release --workspace > $L/test.log 2>&1; echo "test $?" >> $L/resumen.txt
cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones > $L/todas.log 2>&1; echo "todas $?" >> $L/resumen.txt
cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/oraculo.log 2>&1; echo "oraculo $?" >> $L/resumen.txt
echo FIN >> $L/resumen.txt
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T1R_3/tools/nativo
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_nativo
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r3
cargo fmt -- --check > $L/nfmt.log 2>&1; echo "nfmt $?" >> $L/resumen.txt
cargo clippy -- -D warnings > $L/nclippy.log 2>&1; echo "nclippy $?" >> $L/resumen.txt
cargo test --release > $L/ntest.log 2>&1; echo "ntest $?" >> $L/resumen.txt
echo FIN2 >> $L/resumen.txt
