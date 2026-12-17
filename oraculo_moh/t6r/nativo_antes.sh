B=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t6r
W=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T6R_n
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
git worktree add --detach $W 093c5c7 > /dev/null 2>&1
cd $W
git checkout -q 0c8309a~1 -- tools/nativo/src/mem.rs
git status --porcelain > $B/nativo_antes.log
cd tools/nativo
OPENPATTERSON_DECOMP='C:\Users\Pablo\Documents\Proyectos\moh99_decomp' OPENPATTERSON_DISC='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue' CARGO_TARGET_DIR='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target_revision_nativo_antes' cargo test --release --test arma_fija -- --nocapture >> $B/nativo_antes.log 2>&1
echo "salida $?" >> $B/nativo_antes.log
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
git worktree remove --force $W
