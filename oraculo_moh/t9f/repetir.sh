#!/bin/bash
# t9f: lo que falló (y app --lib de 166dbf1, STATUS_HEAP_CORRUPTION) en commits.sh por causas ajenas al commit: las pruebas del espacio de 0e3a9d6 y 48d322c (el enlace
# de t9_partida.exe chocó con sin_locutor.sh, que corría ese mismo ejecutable en el mismo target) y app --lib de
# 261f4cc (STATUS_STACK_BUFFER_OVERRUN, el cuelgue intermitente de app).
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
R="/c/Proyectos/Open Patterson/openpatterson_rust"
W=$B/worktrees/T9F_rep
O=$B/t9f/commits
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7'
git -C "$R" worktree add --detach $W main > /dev/null 2>&1 || exit 9
cd $W
for c in 0e3a9d6 48d322c; do
  git checkout -q --detach $c
  cargo test --profile pruebas --workspace --no-fail-fast > $O/$c.test2.log 2>&1
  echo "$c test (repetido) $?" >> $O/resumen_todo.txt
done
for c in 166dbf1 261f4cc; do
  git checkout -q --detach $c
  cargo test --profile pruebas -p app --lib > $O/$c.app_lib.log 2>&1
  echo "$c app --lib $?" >> $O/resumen_todo.txt
done
cd $B; git -C "$R" worktree remove $W
tail -4 $O/resumen_todo.txt
