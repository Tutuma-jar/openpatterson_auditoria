#!/bin/bash
# r8c1_resto.sh (T9R 8.ª): r8c1 (tono del casquillo 0x1_4001) y r8c2 (posición x+1) frente a las demás pruebas de
# tanda que pueden ver el disparo (t3_m01, t7_m06, t2_m02 con sus vectores) y replay oraculo, en worktrees/T9R8_muta.
set -u
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9R8_muta
O=$B/t9r8/resto; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9r8\target_muta'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
T=$B/t9r8/target_muta/pruebas
F=crates/sim/src/proyectil.rs
cd $W
git checkout -q -- .
for m in r8c1 r8c2; do
  if [ $m = r8c1 ]; then sed -i 's/            self.casquillo(pos, 0x1_4000);/            self.casquillo(pos, 0x1_4001);/' $F
  else sed -i 's/            self.casquillo(pos, 0x1_4000);/            self.casquillo({ let mut q = pos; q.x.0 += 1; q }, 0x1_4000);/' $F; fi
  git diff --stat > $O/$m.diff.txt
  for t in "t2_m02 vectores_t2" "t3_m01 vectores_t3" "t7_m06 vectores_t7"; do
    set -- $t
    ORACULO_VECTORES="$V\\$2" cargo test --profile pruebas -p oraculo --test $1 --no-fail-fast > $O/${m}_$1.log 2>&1; echo "$m $1 $?" >> $O/estado.txt
  done
  cargo build --profile pruebas -p replay > $O/${m}_build.log 2>&1
  $T/replay.exe oraculo "$OPENPATTERSON_DISC" > $O/${m}_oraculo.log 2>&1; echo "$m replay_oraculo $?" >> $O/estado.txt
  $T/replay.exe todas "$OPENPATTERSON_DISC" grabaciones > $O/${m}_todas.log 2>&1; echo "$m replay_todas $?" >> $O/estado.txt
  git checkout -q -- .
done
git status --short > $O/status.txt
echo fin >> $O/estado.txt
