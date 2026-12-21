export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=./target/release/oraculo
for g in apuntar_1_1 apuntar_stick_1_1 arma_fija_9_4 lanzar_stick_1_1 level2p_12_1 apuntar_level2p_12_1; do
  $O nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$g.opgrab "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4\extra\\$g" > /dev/null 2>&1; echo "$g $?"
done
echo HECHO
