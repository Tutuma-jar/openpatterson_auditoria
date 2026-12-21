export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
ls grabaciones/oraculo/nivel_4_2.opgrab grabaciones/oraculo/nivel_4_3.opgrab grabaciones/oraculo/nivel_5_3.opgrab grabaciones/oraculo/nivel_9_2.opgrab | xargs -P 2 -I{} sh -c 'n=$(basename {} .opgrab); '"$O"' nativo "$OPENPATTERSON_DISC" {} "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t5d\w_$n" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t5d\lista.txt" --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1 > "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t5d\log_$n.txt" 2>&1; echo "$n $?"'
echo HECHO
