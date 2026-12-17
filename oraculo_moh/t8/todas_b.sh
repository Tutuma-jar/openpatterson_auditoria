export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
B='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t8'
ls grabaciones/oraculo/*.opgrab | grep -v shell_ | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$B"'\vb_$n" --vectores "'"$B"'\lista_b.txt" --vectores-max 300 --vectores-repetidas 1 --vectores-mem 3000 > "'"$B"'\logvb_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
