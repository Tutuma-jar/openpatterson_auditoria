export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t4 OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
cargo test --release -p oraculo --test t4_m04 -- --nocapture "$@" 2>&1 | grep -E "^error|-->|panicked|comparadas|motivo|^  [0-9]|^test |result" | cut -c1-500
