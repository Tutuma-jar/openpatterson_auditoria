export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
B='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t7'
ls grabaciones/oraculo/*.opgrab | grep -v shell_ | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$B"'\vb_$n" --vectores "'"$B"'\lista_b.txt" --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1 > "'"$B"'\logvb_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
