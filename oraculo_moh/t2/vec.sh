set -e
export OPENPATTERSON_DECOMP='C:\Users\Pablo\Documents\Proyectos\moh99_decomp'
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust/tools/nativo
cargo build --release 2>&1 | tail -3
cd ..; cd ..
unset CARGO_TARGET_DIR
cargo build --release -p oraculo 2>&1 | tail -2
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
for n in 1_1 2_1 5_1; do
  ./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/nivel_$n.opgrab 'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t2\v_'$n --vectores 'C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t2\lista.txt' &
done
wait
echo HECHO
