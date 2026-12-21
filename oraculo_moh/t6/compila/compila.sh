# Cada commit de T6 compila solo: cargo check --workspace --all-targets en un worktree, commit a commit.
C=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/compila
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t6_compila
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t6w'
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree add -q $W 7e53ddd
cd $W
: > $C/resumen.txt
for c in $(git -C /c/Proyectos/OpenPatterson/openpatterson_rust rev-list --reverse 7e53ddd..093c5c7); do
  git checkout -q $c
  cargo check --workspace --all-targets > $C/check_$c.log 2>&1; r=$?
  extra=""
  if git diff --name-only $c^ $c | grep -q "^tools/nativo"; then
    (cd tools/nativo && CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target' OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' cargo check --all-targets > $C/nativo_$c.log 2>&1); extra=" nativo $?"
  fi
  echo "$(git log -1 --format='%h %s') -> $r$extra" >> $C/resumen.txt
done
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree remove --force $W
echo FIN >> $C/resumen.txt
