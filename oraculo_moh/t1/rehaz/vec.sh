#!/bin/bash
export ORACULO_NATIVO=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target/i686-pc-windows-msvc/release/nativo_level.exe
CUE="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
O=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target/release/oraculo.exe
R=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1/rehaz
cd C:/Users/Pablo/Documents/Proyectos/openpatterson_rust
for n in 1_1 2_1 5_1; do
  "$O" nativo "$CUE" grabaciones/oraculo/nivel_$n.opgrab $R/v_$n --vectores $R/lista.txt > $R/v_$n.log 2>&1 &
done
wait
echo hecho
