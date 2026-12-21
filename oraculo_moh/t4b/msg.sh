export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
for g in arma_fija_9_4 nivel_1_3; do
 ( $O nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$g.opgrab "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4b\msg_$g" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4b\lista_msg.txt" --vectores-max 400 > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4b/msg_$g.log 2>&1; echo "$g $?" ) &
done
wait
echo HECHO
