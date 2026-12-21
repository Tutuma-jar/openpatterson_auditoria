# Cada arreglo de T4 sin él: worktree en el commit anterior con la prueba final, que debe fallar.
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/target_t4
export CARGO_BUILD_JOBS=4
R=/c/Proyectos/OpenPatterson/openpatterson_rust
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees
T=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4/t4_m04_final.rs
for par in "f1 8a86315" "f2 4172efd" "f3 595c152" "f4 628a349"; do
  set -- $par
  n=$1; c=$2
  base=$(git -C $R rev-parse --short $c^)
  git -C $R worktree remove --force $W/t4_$n > /dev/null 2>&1
  git -C $R worktree add -f --detach $W/t4_$n $base > /dev/null 2>&1
  cp $T $W/t4_$n/tools/oraculo/tests/t4_m04.rs
  echo "== $n: arreglo $c, base $base"
  (cd $W/t4_$n && cargo test --release -p oraculo --test t4_m04 -- --test-threads 2 obj_angle_to soldado_ 2>&1 | grep -E "^test |test result|panicked|^nivel|Obj_AngleTo|^  [0-9]" | cut -c1-300 | head -20)
done
echo HECHO
