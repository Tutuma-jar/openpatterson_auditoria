#!/bin/bash
# t9e: app --lib solo (3 veces) en b0f9e25 y 77ec0ca, y luego la verificación completa de a367122.
R="/c/Proyectos/Open Patterson/openpatterson_rust"
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9E_app
O=$B/t9e/app_lib; mkdir -p $O; : > $O/resumen.txt
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
git -C "$R" worktree remove --force $W 2>/dev/null
git -C "$R" worktree add --detach $W b0f9e25 > /dev/null 2>&1 || exit 9
cd $W
for c in b0f9e25 77ec0ca; do
  git checkout -q --detach $c
  cargo build --release -p app --lib --tests > $O/$c.build.log 2>&1
  for i in 1 2 3; do
    cargo test --release -p app --lib > $O/$c.$i.log 2>&1; rc=$?
    echo "$c vez $i rc $rc $(grep 'test result' $O/$c.$i.log)" >> $O/resumen.txt
  done
done
cd $B; git -C "$R" worktree remove --force $W
git -C "$R" worktree remove --force $B/worktrees/T9C_t9e 2>/dev/null
rm -rf $B/t9c/verif_t9e
bash $B/t9c/verif_wt.sh a367122 t9e nativo > $B/t9e/verif.out 2>&1
cat $O/resumen.txt; cat $B/t9c/verif_t9e/estado.txt
