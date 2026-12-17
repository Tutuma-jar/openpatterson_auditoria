# Construye los tres programas del nativo (salida en n3/build.out).
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust/tools/nativo
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
timeout 590 cargo build --release > /c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/build.out 2>&1; rc=$?
echo build rc=$rc
grep -E "^(error|warning)" -A8 /c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/build.out | grep -v 'note: "C' | head -40
