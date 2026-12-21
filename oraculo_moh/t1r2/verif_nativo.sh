cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T1R_2/tools/nativo
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_nativo
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export OPENPATTERSON_DECOMP=C:/Proyectos/OpenPatterson/moh99_decomp
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r2
cargo fmt -- --check > $L/nfmt.log 2>&1; echo "nfmt $?" >> $L/resumen.txt
cargo clippy -- -D warnings > $L/nclippy.log 2>&1; echo "nclippy $?" >> $L/resumen.txt
cargo test --release > $L/ntest.log 2>&1; echo "ntest $?" >> $L/resumen.txt
echo FIN2 >> $L/resumen.txt
