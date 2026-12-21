# Verificación de tools/nativo (salida en n3/vn.out).
cd /c/Proyectos/OpenPatterson/openpatterson_rust/tools/nativo
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/n3/vn.out
: > $O
cargo fmt --check >> $O 2>&1; echo "fmt rc=$?" >> $O
cargo clippy --release -- -D warnings >> $O 2>&1; echo "clippy rc=$?" >> $O
cargo clippy --release --all-targets -- -D warnings >> $O 2>&1; echo "clippy-all rc=$?" >> $O
cargo test --release >> $O 2>&1; echo "test rc=$?" >> $O
