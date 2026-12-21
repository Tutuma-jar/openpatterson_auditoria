#!/bin/bash
# T10R: cada commit de T10 por sí solo, en worktrees/T10R (modelo traspaso/t9r/commits.sh y t10/commits.sh).
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T10R
O=$B/t10r/commits; mkdir -p $O; : > $O/estado.txt
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_c'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
T=$B/target_revision_c
cd $W || exit 1
for c in c76b137 ee65cd5 2be7787 2fa3ea6 8036f68; do
  git checkout -f --detach $c -q
  R=$O/$c; mkdir -p $R
  cargo fmt --all -- --check > $R/fmt.log 2>&1; echo "$c fmt $?" >> $O/estado.txt
  cargo clippy --workspace --all-targets --profile pruebas -- -D warnings > $R/clippy.log 2>&1; echo "$c clippy $?" >> $O/estado.txt
  cargo test --profile pruebas -p oraculo --lib --bins --test grabaciones --no-fail-fast > $R/test_oraculo.log 2>&1; echo "$c test_oraculo $?" >> $O/estado.txt
  if [ -f tools/oraculo/tests/t10_shell.rs ]; then
    ORACULO_VECTORES="$V\\vectores_t10" cargo test --profile pruebas -p oraculo --test t10_shell --no-fail-fast -- --nocapture > $R/test_t10.log 2>&1; echo "$c test_t10 $?" >> $O/estado.txt
  fi
  cargo build --profile pruebas -p replay > $R/build.log 2>&1; echo "$c build_replay $?" >> $O/estado.txt
  $T/pruebas/replay.exe oraculo "$OPENPATTERSON_DISC" > $R/oraculo.log 2>&1; echo "$c oraculo $?" >> $O/estado.txt
  (cd tools/nativo && cargo fmt --check > $R/nat_fmt.log 2>&1; echo "$c nat_fmt $?" >> $O/estado.txt
   cargo clippy -- -D warnings > $R/nat_clippy.log 2>&1; echo "$c nat_clippy $?" >> $O/estado.txt
   cargo build --release > $R/nat_build.log 2>&1; echo "$c nat_build $?" >> $O/estado.txt)
  git status --short > $R/status.txt
done
git checkout -f --detach 8036f68 -q
echo fin >> $O/estado.txt
