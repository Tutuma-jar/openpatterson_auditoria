export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t2'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
cargo test --release -p oraculo --test t2_m02 -- "$@" --nocapture --test-threads 4 2>&1 | grep -v "^\s*Compiling\|^warning: unused" 
