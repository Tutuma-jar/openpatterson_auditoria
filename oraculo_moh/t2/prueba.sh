export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\vectores_t2'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
cargo test --release -p oraculo --test t2_m02 -- "$@" --nocapture --test-threads 4 2>&1 | grep -v "^\s*Compiling\|^warning: unused" 
