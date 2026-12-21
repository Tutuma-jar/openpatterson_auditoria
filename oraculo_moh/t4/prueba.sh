export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4 OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
cd /c/Proyectos/OpenPatterson/openpatterson_rust
cargo test --release -p oraculo --test t4_m04 -- --nocapture "$@" 2>&1 | grep -E "^error|-->|panicked|comparadas|motivo|^  [0-9]|^test |result" | cut -c1-500
