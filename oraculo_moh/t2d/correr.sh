export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/*.opgrab | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); n=${n#nivel_}; '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t2d\w_$n" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t2d\lista.txt" --vectores-max 100000 --vectores-repetidas 1 > /dev/null 2>&1; echo "$n $?"'
echo HECHO
