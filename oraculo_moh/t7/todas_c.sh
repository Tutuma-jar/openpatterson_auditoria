export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
B='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t7'
ls grabaciones/oraculo/{apuntar_1_1,apuntar_level2p_12_1,apuntar_stick_1_1,level2p_12_1,nivel_1_1,nivel_4_1,nivel_4_2,nivel_4_3,nivel_5_1,nivel_5_3,nivel_7_1,nivel_7_2,nivel_9_2}.opgrab | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$B"'\vc_$n" --vectores "'"$B"'\lista_c.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 > "'"$B"'\logvc_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
