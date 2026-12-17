export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
ls grabaciones/oraculo/*.opgrab | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5\w_$n" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5\lista.txt" --vectores-max 60 > "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
