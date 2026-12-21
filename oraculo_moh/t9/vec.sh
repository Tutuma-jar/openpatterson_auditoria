export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
B='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9'
V='C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t9'
for f in "$@"; do echo $f; done | xargs -P 1 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "'"$V"'/$n" --vectores "'"$B"'/${LISTA:-lista_a.txt}" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 > "'"$B"'/logv_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
