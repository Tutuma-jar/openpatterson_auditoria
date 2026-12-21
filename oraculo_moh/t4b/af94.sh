export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
ls -la target/release/oraculo.exe
./target/release/oraculo nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/arma_fija_9_4.opgrab "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4b\af94" --vectores "C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t4b\lista.txt" --vectores-max 400 > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4b/af94.log 2>&1; echo "fin $?"
