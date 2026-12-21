#!/bin/bash
# Verificación completa de T8 sobre HEAD de openpatterson_rust. Salida en t8/verif/.
cd /c/Proyectos/OpenPatterson/openpatterson_rust
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t8/verif; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t8'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t7'
DISC="$OPENPATTERSON_DISC"
git rev-parse --short HEAD > $O/head.txt
cargo fmt --all -- --check > $O/fmt.log 2>&1; echo "fmt $?" > $O/estado.txt
cargo clippy --workspace --all-targets -- -D warnings > $O/clippy.log 2>&1; echo "clippy $?" >> $O/estado.txt
cargo clippy -p app --target wasm32-unknown-unknown -- -D warnings > $O/clippy_wasm.log 2>&1; echo "clippy_wasm $?" >> $O/estado.txt
cargo test --release --workspace > $O/test.log 2>&1; echo "test $?" >> $O/estado.txt
ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8' cargo test --release -p oraculo --test t8_m07 -- --nocapture > $O/test_t8.log 2>&1; echo "test_t8 $?" >> $O/estado.txt
cargo build --release -p replay > $O/build_replay.log 2>&1
/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t8/release/replay.exe todas "$DISC" grabaciones > $O/todas.log 2>&1; echo "todas $?" >> $O/estado.txt
/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t8/release/replay.exe oraculo "$DISC" > $O/oraculo.log 2>&1; echo "oraculo $?" >> $O/estado.txt
git status --short > $O/status.txt
git diff --stat 7adf8a5 HEAD -- tools/nativo > $O/nativo.txt
echo fin >> $O/estado.txt
# Cada commit de T8 compila solo (en un worktree aparte, que se quita al acabar).
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t8_check
git worktree add --detach $W HEAD -q
: > $O/commits.log
for c in $(git rev-list --reverse 7adf8a5..HEAD); do
  git -C $W checkout -q --detach $c
  (cd $W && CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t8w' cargo check --workspace --all-targets -q > /dev/null 2>&1); echo "$(git log --oneline -1 $c | cut -c1-60) $?" >> $O/commits.log
done
git worktree remove --force $W
echo fin_commits >> $O/estado.txt
