export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
B='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8'
ls grabaciones/oraculo/*.opgrab | grep -v shell_ | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$B"'\va_$n" --vectores "'"$B"'\lista_a.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 --vectores-ctl 1 > "'"$B"'\logva_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
