cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T1R_antes/tools/nativo
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_nativo_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
cargo test --release --test gte_cruzado -- --nocapture > C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r/antes_gc.log 2>&1
echo "fin $?"
cp "$CARGO_TARGET_DIR"/i686-pc-windows-msvc/release/build/../../tmp/gte_cruzado.txt C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r/antes_gte_cruzado.txt 2>/dev/null
find "$CARGO_TARGET_DIR" -name gte_cruzado.txt -exec cp {} C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r/antes_gte_cruzado.txt \;
