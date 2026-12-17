export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/*.opgrab | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t6c\w_$n" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t6c\lista.txt" --vectores-max 5000 --vectores-mem 100000 > "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t6c\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
