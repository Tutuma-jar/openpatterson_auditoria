#!/bin/bash
export ORACULO_NATIVO=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/i686-pc-windows-msvc/release/nativo_level.exe
CUE="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
O=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/release/oraculo.exe
R=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1/rehaz/h
mkdir -p $R
cd C:/Proyectos/OpenPatterson/openpatterson_rust
ls grabaciones/oraculo/nivel_*.opgrab | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); "'"$O"'" nativo "'"$CUE"'" {} '"$R"'/$n --registro 1 > '"$R"'/$n.log 2>&1'
echo hecho
