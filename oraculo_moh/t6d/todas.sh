export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
ls grabaciones/oraculo/*.opgrab | xargs -P 2 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6d\w_$n" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6d\lista.txt" --vectores-max 100000 --vectores-repetidas 1 > "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t6d\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
