export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export OPENPATTERSON_DECOMP='C:\Users\Pablo\Documents\Proyectos\moh99_decomp'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust/tools/nativo
CARGO_TARGET_DIR="$ORACULO_TARGET" cargo build --release 2>&1 | tail -2
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
B='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t7'
ls grabaciones/oraculo/*.opgrab | grep -v shell_ | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$B"'\w_$n" --vectores "'"$B"'\lista.txt" --vectores-max 60 --presentacion 1 > "'"$B"'\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
