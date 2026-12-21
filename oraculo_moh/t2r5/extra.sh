#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T2R5_extra
export CARGO_BUILD_JOBS=4
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2r5
: > $L/x_resumen.txt
cargo test --release -p oraculo --test t2_m02 --no-run > $L/x_build.log 2>&1
cargo test --release -p sim --lib --no-run >> $L/x_build.log 2>&1
for v in ACTUAL T2R5_ORDEN T2R5_TODOS_ANTES T2R5_ANGULOS; do
  if [ $v = ACTUAL ]; then E="T2R5_NADA=1"; else E="$v=1"; fi
  env $E cargo test --release -p oraculo --test t2_m02 -- radio_del_otro_jugador_en_la_mira vec_angles_to_al_azar vec_angles_to projectile_aim_angles mira_del_jugador objetos_que_ve_la_mira --nocapture --test-threads 3 > $L/x_n_$v.log 2>&1
  echo "$v nativo: $(grep -E '^test |test result|panicked|iguales' $L/x_n_$v.log | tr '\n' ' ')" >> $L/x_resumen.txt
  env $E cargo test --release -p sim --lib -- la_mira la_diferencia_da_la_vuelta > $L/x_s_$v.log 2>&1
  echo "$v sint: $(grep -E '^test |test result' $L/x_s_$v.log | tr '\n' ' ')" >> $L/x_resumen.txt
done
T2R5_MEDIR=1 cargo test --release -p oraculo --test t2_m02 -- radio_del_otro_jugador_en_la_mira --nocapture > $L/x_medir.log 2>&1
echo "medir: tiros $(grep -c 'T2R5 tiro' $L/x_medir.log) distintas $(grep -c 'T2R5 DISTINTA' $L/x_medir.log)" >> $L/x_resumen.txt
echo FIN >> $L/x_resumen.txt
