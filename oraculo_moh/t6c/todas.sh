export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/*.opgrab | xargs -P 3 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6c\w_$n" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6c\lista.txt" --vectores-max 5000 --vectores-mem 100000 > "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6c\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
