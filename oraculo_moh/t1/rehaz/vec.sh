#!/bin/bash
export ORACULO_NATIVO=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/i686-pc-windows-msvc/release/nativo_level.exe
CUE="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
O=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/release/oraculo.exe
R=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1/rehaz
cd C:/Proyectos/OpenPatterson/openpatterson_rust
for n in 1_1 2_1 5_1; do
  "$O" nativo "$CUE" grabaciones/oraculo/nivel_$n.opgrab $R/v_$n --vectores $R/lista.txt > $R/v_$n.log 2>&1 &
done
wait
echo hecho
