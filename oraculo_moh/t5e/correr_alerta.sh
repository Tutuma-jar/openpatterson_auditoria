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
echo "nivel_4_1 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 118-215"
echo "nivel_4_2 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 352-385"
echo "nivel_5_1 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 443-475"
echo "nivel_5_3 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 251-290"
echo "nivel_7_1 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 216-335"
echo "nivel_9_2 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 1103-1175"
echo "nivel_3_1 alerta --vectores C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e/lista_alerta.txt --vectores-max 4000 --vectores-repetidas 1 --vectores-pasos 886-916"
} | xargs -P 2 -L 1 sh -c 'n=$0; k=$1; shift 1; '"$O"' nativo "$OPENPATTERSON_DISC" grabaciones/oraculo/$n.opgrab "'"$L"'\w_${k}_$n" "$@" > "'"$L"'\log_${k}_$n.txt" 2>&1; echo "$n $k $?"'
echo HECHO
