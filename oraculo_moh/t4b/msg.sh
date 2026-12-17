export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
for g in arma_fija_9_4 nivel_1_3; do
 ( $O nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$g.opgrab "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4b\msg_$g" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t4b\lista_msg.txt" --vectores-max 400 > /c/Users/Pablo/Documents/Proyectos/oraculo_moh/t4b/msg_$g.log 2>&1; echo "$g $?" ) &
done
wait
echo HECHO
