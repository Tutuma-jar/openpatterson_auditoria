#!/bin/bash
cd /c/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T7R_check
export CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target_revision_tmp'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t7r/check_commits.txt
: > $O
for c in $(git -C /c/Users/Pablo/Documents/Proyectos/openpatterson_rust rev-list --reverse 093c5c7..4420653); do
  git checkout -q -f --detach $c
  cargo check --workspace --all-targets > /dev/null 2>&1; echo "$(git log --oneline -1 $c | cut -c1-60) -> $?" >> $O
done
echo FIN >> $O
