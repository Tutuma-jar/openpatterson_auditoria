export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
ls grabaciones/oraculo/nivel_*.opgrab | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); n=${n#nivel_}; '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t2b\w_$n" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t2b\lista_mira.txt" --vectores-max 100000 --vectores-repetidas 1 > /dev/null 2>&1; echo "$n $?"'
echo HECHO
