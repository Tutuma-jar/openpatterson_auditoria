#!/bin/bash
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T7R_check
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t7r2/check_commits.txt
: > $O
for c in 3ad29e3 c9b7c83 e2435e0 7e54383 1fe7fe2 f422602 d6abaf8; do
  git checkout -q --detach $c
  cargo check --workspace --all-targets > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t7r2/check_$c.log 2>&1
  echo "$c $?" >> $O
done
echo FIN >> $O
