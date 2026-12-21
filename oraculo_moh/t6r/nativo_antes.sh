B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6r
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T6R_n
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree add --detach $W 093c5c7 > /dev/null 2>&1
cd $W
git checkout -q 0c8309a~1 -- tools/nativo/src/mem.rs
git status --porcelain > $B/nativo_antes.log
cd tools/nativo
OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue' CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_nativo_antes' cargo test --release --test arma_fija -- --nocapture >> $B/nativo_antes.log 2>&1
echo "salida $?" >> $B/nativo_antes.log
cd /c/Proyectos/OpenPatterson/openpatterson_rust
git worktree remove --force $W
