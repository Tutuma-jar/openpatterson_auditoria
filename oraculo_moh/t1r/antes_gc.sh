cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T1R_antes/tools/nativo
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_nativo_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Users/Pablo/Documents/Proyectos/moh99_decomp
cargo test --release --test gte_cruzado -- --nocapture > C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r/antes_gc.log 2>&1
echo "fin $?"
cp "$CARGO_TARGET_DIR"/i686-pc-windows-msvc/release/build/../../tmp/gte_cruzado.txt C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r/antes_gte_cruzado.txt 2>/dev/null
find "$CARGO_TARGET_DIR" -name gte_cruzado.txt -exec cp {} C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t1r/antes_gte_cruzado.txt \;
