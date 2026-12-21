#!/bin/bash
# T5, 3.ª vuelta: E7 (el jugador en Enemy_SetAttachments de 5_1, 7_2 y arma_fija_9_4) y E6 (la voz de alerta tras un golpe).
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
unset CARGO_TARGET_DIR
L='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t5e'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
cargo build --release -p oraculo 2>&1 | tail -1
O=./target/release/oraculo
{
echo "nivel_4_2 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "nivel_4_3 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "nivel_5_3 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "nivel_9_2 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "nivel_5_1 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "nivel_7_2 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
echo "arma_fija_9_4 set --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_set.txt --vectores-max 1500 --vectores-ctl 1 --vectores-jugador 1"
} | xargs -P 2 -L 1 sh -c 'n=$0; k=$1; shift 1; '"$O"' nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$n.opgrab "'"$L"'\w_${k}_$n" "$@" > "'"$L"'\log_${k}_$n.txt" 2>&1; echo "$n $k $?"'
echo HECHO
