#!/bin/bash
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T4R2
L=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4r2/antes
mkdir -p $L; : > $L/resumen.txt
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4
export CARGO_BUILD_JOBS=2
cd $W
for v in ninguna e1 e2 x; do
  git checkout -- crates/sim/src/enemigo.rs
  [ $v != ninguna ] && python -I C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4r2/variante.py $v crates/sim/src/enemigo.rs
  git diff --stat -- crates/sim/src/enemigo.rs > $L/$v.diff.txt
  cargo test --release -p oraculo --test t4_m04 -- --nocapture --test-threads 2 personaje_al_nacer anim_cmd_get_quadrant anim_cmd_find_scene_point anim_cmd_send_msg_self ai_find_scene_point > $L/$v.test.log 2>&1
  echo "$v test $?" >> $L/resumen.txt
  cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones > $L/$v.todas.log 2>&1
  echo "$v todas $?" >> $L/resumen.txt
  cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1
  echo "$v oraculo $?" >> $L/resumen.txt
  mkdir -p $L/$v.estado; cp grabaciones/oraculo/*.estado $L/$v.estado/ 2>/dev/null
  git checkout -- grabaciones
done
git checkout -- crates/sim/src/enemigo.rs
echo FIN >> $L/resumen.txt
