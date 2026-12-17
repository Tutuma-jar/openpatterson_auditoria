#!/bin/bash
export ORACULO_NATIVO=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target/i686-pc-windows-msvc/release/nativo_level.exe
CUE="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
O=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target/release/oraculo.exe
R=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1/rehaz/h
mkdir -p $R
cd C:/Users/Pablo/Documents/Proyectos/openpatterson_rust
ls grabaciones/oraculo/nivel_*.opgrab | xargs -P 4 -I{} sh -c 'n=$(basename {} .opgrab); "'"$O"'" nativo "'"$CUE"'" {} '"$R"'/$n --registro 1 > '"$R"'/$n.log 2>&1'
echo hecho
