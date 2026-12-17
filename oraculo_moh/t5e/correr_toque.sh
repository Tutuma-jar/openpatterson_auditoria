#!/bin/bash
# T5, 3.ª vuelta: Enemy_OnTouch entero en 2_1 y 2_2 (en la corrida 3 se cortó en 1500).
export OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
unset CARGO_TARGET_DIR
L='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\t5e'
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
{
echo "nivel_2_1 toque --vectores C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t5e/lista_toque.txt --vectores-max 4000 --vectores-repetidas 1"
echo "nivel_2_2 toque --vectores C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t5e/lista_toque.txt --vectores-max 4000 --vectores-repetidas 1"
} | xargs -P 2 -L 1 sh -c 'n=$0; k=$1; shift 1; '"$O"' nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$n.opgrab "'"$L"'\w_${k}_$n" "$@" > "'"$L"'\log_${k}_$n.txt" 2>&1; echo "$n $k $?"'
echo HECHO
