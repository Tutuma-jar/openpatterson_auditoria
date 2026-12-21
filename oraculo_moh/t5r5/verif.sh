#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R5
export CARGO_BUILD_JOBS=2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r5/verif
mkdir -p $L
: > $L/resumen.txt
cargo fmt --all -- --check > $L/fmt.log 2>&1; echo "fmt $?" >> $L/resumen.txt
cargo clippy --workspace --all-targets -- -D warnings > $L/clippy.log 2>&1; echo "clippy $?" >> $L/resumen.txt
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $L/wasm.log 2>&1; echo "wasm $?" >> $L/resumen.txt
cargo test --release --workspace --no-fail-fast > $L/test.log 2>&1; echo "test $?" >> $L/resumen.txt
ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t3 cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=4 > $L/t3.log 2>&1; echo "t3 $?" >> $L/resumen.txt
ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2 cargo test --release -p oraculo --test t2_m02 -- --nocapture --test-threads=4 > $L/t2.log 2>&1; echo "t2 $?" >> $L/resumen.txt
ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t1 cargo test --release -p oraculo --test t1_m13 -- --nocapture --test-threads=4 > $L/t1.log 2>&1; echo "t1 $?" >> $L/resumen.txt
cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones > $L/todas.log 2>&1; echo "todas $?" >> $L/resumen.txt
cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/oraculo.log 2>&1; echo "oraculo $?" >> $L/resumen.txt
ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4 cargo test --release -p oraculo --test t4_m04 -- --nocapture --test-threads=4 > $L/t4.log 2>&1; echo "t4 $?" >> $L/resumen.txt
ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5 cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 > $L/t5.log 2>&1; echo "t5 $?" >> $L/resumen.txt
git status --short >> $L/resumen.txt
echo FIN >> $L/resumen.txt
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R5/tools/nativo
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision/nativo
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
cargo fmt -- --check > $L/nfmt.log 2>&1; echo "nfmt $?" >> $L/resumen.txt
cargo clippy -- -D warnings > $L/nclippy.log 2>&1; echo "nclippy $?" >> $L/resumen.txt
cargo test --release > $L/ntest.log 2>&1; echo "ntest $?" >> $L/resumen.txt
echo FIN2 >> $L/resumen.txt
