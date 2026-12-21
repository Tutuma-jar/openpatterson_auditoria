#!/bin/bash
export ORACULO_NATIVO=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/i686-pc-windows-msvc/release/nativo_level.exe
CUE="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
O=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target/release/oraculo.exe
R=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1/rehaz
cd C:/Proyectos/OpenPatterson/openpatterson_rust
"$O" nativo "$CUE" grabaciones/oraculo/nivel_1_1.opgrab $R/vn_1_1 --vectores $R/lista_vn.txt > $R/vn_1_1.log 2>&1 &
mkdir -p $R/r_8_1
$ORACULO_NATIVO --disco "$CUE" --mision 8 --nivel 1 --pasos 700 --vectores $R/lista_rand.txt --vectores-dir $R/r_8_1 --vectores-max 2000 --cobertura $R/r_8_1/cob.txt > $R/r_8_1.log 2>&1 &
wait; echo hecho
