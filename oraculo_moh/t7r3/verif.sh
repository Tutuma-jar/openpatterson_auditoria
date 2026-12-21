#!/bin/bash
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T7R
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t7r3
echo "HEAD $(git rev-parse --short HEAD)" > $O/resumen.txt
cargo fmt --all -- --check > $O/fmt.log 2>&1; echo "fmt $?" >> $O/resumen.txt
cargo clippy --workspace --all-targets -- -D warnings > $O/clippy.log 2>&1; echo "clippy $?" >> $O/resumen.txt
cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $O/wasm.log 2>&1; echo "wasm $?" >> $O/resumen.txt
cargo test --release --workspace > $O/test.log 2>&1; echo "test $?" >> $O/resumen.txt
cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones > $O/todas.log 2>&1; echo "todas $?" >> $O/resumen.txt
cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" grabaciones/oraculo > $O/oraculo.log 2>&1; echo "oraculo $?" >> $O/resumen.txt
python /c/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/herramientas/comprobar_funciones.py > $O/comprobar.log 2>&1; echo "comprobar $?" >> $O/resumen.txt
echo FIN >> $O/resumen.txt
