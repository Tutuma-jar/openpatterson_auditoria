export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/nivel_*.opgrab | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); n=${n#nivel_}; '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t3\rep\w_$n" --vectores "C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t3\rep\lista.txt" --vectores-max 2000 --vectores-repetidas 1 > /dev/null 2>&1; echo "$n $?"'
echo HECHO
