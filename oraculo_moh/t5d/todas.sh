export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/nivel_4_2.opgrab grabaciones/oraculo/nivel_4_3.opgrab grabaciones/oraculo/nivel_5_3.opgrab grabaciones/oraculo/nivel_9_2.opgrab | xargs -P 2 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5d\w_$n" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5d\lista.txt" --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1 > "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5d\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
