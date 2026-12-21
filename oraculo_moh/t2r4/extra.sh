#!/bin/bash
cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T2R4_extra
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t2
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t2r4
: > $L/x_resumen.txt
cargo test --release -p oraculo --test t2_m02 --no-run > $L/x_build.log 2>&1
cargo test --release -p sim --lib --no-run >> $L/x_build.log 2>&1
for v in ACTUAL T2R4_RADIO T2R4_BOX2 T2R4_V2; do
  if [ $v = ACTUAL ]; then E=""; else E="$v=1"; fi
  env $E cargo test --release -p oraculo --test t2_m02 -- mira_del_jugador objetos_que_ve_la_mira radio_del_otro_jugador_en_la_mira --nocapture --test-threads 3 > $L/x_n_$v.log 2>&1
  echo "$v nativo: $(grep -E '^test |test result' $L/x_n_$v.log | tr '\n' ' ')" >> $L/x_resumen.txt
  env $E cargo test --release -p sim --lib -- proyectil::tests::la_mira > $L/x_s_$v.log 2>&1
  echo "$v sint: $(grep -E '^test |test result' $L/x_s_$v.log | tr '\n' ' ')" >> $L/x_resumen.txt
done
echo FIN >> $L/x_resumen.txt
