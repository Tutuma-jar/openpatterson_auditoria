cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T1R_2/tools/nativo
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_nativo
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r2
cargo fmt -- --check > $L/nfmt.log 2>&1; echo "nfmt $?" >> $L/resumen.txt
cargo clippy -- -D warnings > $L/nclippy.log 2>&1; echo "nclippy $?" >> $L/resumen.txt
cargo test --release > $L/ntest.log 2>&1; echo "ntest $?" >> $L/resumen.txt
echo FIN2 >> $L/resumen.txt
