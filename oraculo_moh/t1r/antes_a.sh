cd C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T1R_antes
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t1
cargo test --release -p oraculo --test t1_m13 --no-fail-fast -- --nocapture --test-threads=1 > C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t1r/antes_a_t1.log 2>&1
echo "fin $?"
