export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
O=./target/release/oraculo
B='C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t9'
V='C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t9'
for f in "$@"; do echo $f; done | xargs -P 1 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$V"'/$n" --vectores "'"$B"'/${LISTA:-lista_a.txt}" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 > "'"$B"'/logv_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
