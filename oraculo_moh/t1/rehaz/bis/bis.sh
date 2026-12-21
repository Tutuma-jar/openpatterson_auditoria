#!/bin/bash
R=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1/rehaz/bis
cd /c/Proyectos/OpenPatterson/openpatterson_rust
CUE="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
cargo build --release -p replay -q 2>&1 | grep -E "^error" 
for g in piloto_4_1 piloto_7_1 piloto_1_3 piloto_5_1; do
  echo "$1 $g: $(target/release/replay.exe "$CUE" grabaciones/$g.opgrab --comparar grabaciones/$g.traza 2>&1 | tail -1)"
done
