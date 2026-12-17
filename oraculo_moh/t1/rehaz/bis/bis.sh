#!/bin/bash
R=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t1/rehaz/bis
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
CUE="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
cargo build --release -p replay -q 2>&1 | grep -E "^error" 
for g in piloto_4_1 piloto_7_1 piloto_1_3 piloto_5_1; do
  echo "$1 $g: $(target/release/replay.exe "$CUE" grabaciones/$g.opgrab --comparar grabaciones/$g.traza 2>&1 | tail -1)"
done
