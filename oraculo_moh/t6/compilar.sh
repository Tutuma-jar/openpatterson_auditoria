export OPENPATTERSON_DECOMP='C:\Users\Pablo\Documents\Proyectos\moh99_decomp'
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust/tools/nativo
cargo build --release 2>&1 | tail -3
cd ../..
cargo build --release -p oraculo 2>&1 | tail -2
