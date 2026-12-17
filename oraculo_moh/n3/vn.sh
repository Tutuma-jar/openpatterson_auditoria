# Verificación de tools/nativo (salida en n3/vn.out).
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust/tools/nativo
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/vn.out
: > $O
cargo fmt --check >> $O 2>&1; echo "fmt rc=$?" >> $O
cargo clippy --release -- -D warnings >> $O 2>&1; echo "clippy rc=$?" >> $O
cargo clippy --release --all-targets -- -D warnings >> $O 2>&1; echo "clippy-all rc=$?" >> $O
cargo test --release >> $O 2>&1; echo "test rc=$?" >> $O
