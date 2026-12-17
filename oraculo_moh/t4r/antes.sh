#!/bin/bash
# T4R: en HEAD (5822934), quita cada arreglo por separado y corre las pruebas; la variante «perro» pone al perro como el C.
W=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T4R
L=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t4r/antes
mkdir -p $L
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t4
export CARGO_BUILD_JOBS=2
cd $W
for v in ninguna f1 f2 f3 f4 perro; do
  git checkout -- crates/sim/src/enemigo.rs
  [ $v != ninguna ] && python C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t4r/variante.py $v
  cargo test --release -p oraculo --test t4_m04 -- --nocapture --test-threads 2 obj_angle_to soldado_ > $L/$v.test.log 2>&1
  echo "$v test $?" >> $L/resumen.txt
  cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1
  echo "$v oraculo $?" >> $L/resumen.txt
done
git checkout -- crates/sim/src/enemigo.rs
echo FIN >> $L/resumen.txt
