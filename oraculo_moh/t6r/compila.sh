# cargo check de cada commit de T6 en el worktree T6R_c (y del nativo en los que lo tocan)
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6r/compila
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T6R_c
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree add --detach $W 7e53ddd > /dev/null 2>&1
cd $W
: > $B/resumen.txt
for c in $(git rev-list --reverse 7e53ddd..093c5c7); do
  git checkout -q --detach $c
  s=$(git log -1 --format=%h); 
  CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_tmp' cargo check --workspace --all-targets > $B/$s.log 2>&1; r=$?
  n=-
  if git diff --name-only $c~1 $c | grep -q '^tools/nativo'; then
    (cd tools/nativo && OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_nativo_antes' cargo check --all-targets > $B/${s}_nativo.log 2>&1); n=$?
  fi
  echo "$s $r $n" >> $B/resumen.txt
done
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree remove --force $W
echo FIN >> $B/resumen.txt
