V=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6r/verif
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision'
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T6R
git rev-parse HEAD > $V/head.txt; git status --porcelain >> $V/head.txt
r() { n=$1; shift; "$@" > $V/$n.log 2>&1; echo "$n $?" >> $V/resumen.txt; }
: > $V/resumen.txt
r fmt cargo fmt --all -- --check
r clippy cargo clippy --workspace --all-targets -- -D warnings
r clippy_wasm cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings
r test cargo test --release --workspace
r todas cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones
r oraculo cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC"
for t in 1:t1_m13 2:t2_m02 3:t3_m01 4:t4_m04 5:t5_m03; do
  k=${t%%:*}; n=${t#*:}
  ORACULO_VECTORES="C:\\Proyectos\\OpenPatterson\\openpatterson_auditoria\\oraculo_moh\\vectores_t$k" r $n cargo test --release -p oraculo --test $n -- --nocapture --test-threads=1
done
ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t6' r t6_m05 cargo test --release -p oraculo --test t6_m05 -- --nocapture --test-threads=1
ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t6c' r t6_carga cargo test --release -p oraculo --test t6_carga -- --nocapture --test-threads=1
python C:/Proyectos/OpenPatterson/openpatterson_auditoria/auditoria_openpatterson/revision/herramientas/comprobar_funciones.py > $V/comprobar.log 2>&1; echo "comprobar $?" >> $V/resumen.txt
cd tools/nativo
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_nativo'
r nativo_fmt cargo fmt -- --check
r nativo_clippy cargo clippy --all-targets -- -D warnings
r nativo_test cargo test --release
cd ../..
git status --porcelain > $V/final.txt
echo FIN >> $V/resumen.txt
