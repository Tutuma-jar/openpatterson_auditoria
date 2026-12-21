export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
date
./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/nivel_1_3.opgrab "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4c\q13" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4c\lista_q.txt" --vectores-max 6000 > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4c/q13.log 2>&1; echo "fin $?"
date
