export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust/tools/nativo
cargo build --release 2>&1 | tail -3
cd ../..
cargo build --release -p oraculo 2>&1 | tail -2
