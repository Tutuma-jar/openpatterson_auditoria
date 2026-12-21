#!/bin/bash
# F1: vectores del nativo con trucos (CHEAT_*) en LEVEL. Uso: vec.sh <nombre> <nivel> <trucos> [pasos]
set -e
F="/c/Proyectos/Open Patterson/openpatterson_auditoria/oraculo_moh/f1"
R="/c/Proyectos/Open Patterson/openpatterson_rust"
D="C:/Proyectos/Open Patterson/MOH/Medal of Honor (USA).cue"
n=$1; nivel=$2; t=$3; pasos=${4:-1800}
G="$F/vectores_f1/$n"; mkdir -p "$G"
cd "$R"
cargo run -q -p replay --release -- generar "$G/$n.opgrab" --nivel "$nivel" --pasos "$pasos" --semilla 1 --piloto "$D" --mando 1 --trucos "$t"
ORACULO_TARGET="$F/target_nativo" cargo run -q -p oraculo --release -- nativo "$D" "$G/$n.opgrab" "$G" --vectores "$F/${LISTA:-lista.txt}" --vectores-max 400 --vectores-repetidas 1 --vectores-ctl 1
