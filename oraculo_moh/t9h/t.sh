#!/bin/bash
# t.sh PRUEBA [FILTRO]: una prueba t9 con vectores_t9 en el checkout principal; registro en t9h/log/PRUEBA_FILTRO.log
cd "/c/Proyectos/Open Patterson/openpatterson_rust"
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9h\target'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
L=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9h/log/$1_${2:-todo}.log
cargo test --profile pruebas -p oraculo --test "$1" --no-fail-fast -- --nocapture ${2:-} > $L 2>&1
echo "rc $?" >> $L
grep -E "^test |test result|rc |panicked|^[a-z_]+: [0-9]" $L | tail -40
