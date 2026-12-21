#!/bin/bash
# t9f: el último commit (08f82f8) por separado y app --lib a 166dbf1 solo (el cuelgue STATUS_HEAP_CORRUPTION).
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
cd $B
bash t9f/commits.sh 8ab5e77 08f82f8
cat t9f/commits/resumen_18.txt t9f/commits/resumen.txt > t9f/commits/resumen_todo.txt
R="/c/Proyectos/Open Patterson/openpatterson_rust"
W=$B/worktrees/T9F_commits
cd $W && git checkout -q --detach 166dbf1
CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits' \
  cargo test --profile pruebas -p app --lib > $B/t9f/commits/166dbf1.app_lib.log 2>&1
echo "166dbf1 app --lib $?" >> $B/t9f/commits/resumen_todo.txt
cd $B; git -C "$R" worktree remove $W
cat t9f/commits/resumen_todo.txt | cut -c1-200
