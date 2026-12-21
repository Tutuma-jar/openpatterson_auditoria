#!/bin/bash
# commits.sh: cada commit del cuarto rehacer de T9 (2d14da7..db6df94), sano por sí solo, en worktrees/T9R5_c, con el
# perfil release (son anteriores a b8ee458). Fase 1 (puede correr junto a otras compilaciones): todo menos app --lib.
# Fase 2 (`commits.sh app`, sola): app --lib de cada commit.
set -u
R="/c/Proyectos/Open Patterson/openpatterson_rust"
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9R5_c
O=$B/t9r5/commits; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_c'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
[ -d $W ] || git -C "$R" worktree add --detach $W 2d14da7 > /dev/null 2>&1 || exit 9
cd $W
if [ "${1:-}" = app ]; then
  for c in $(git -C "$R" rev-list --reverse 2d14da7..db6df94); do
    git checkout -q -f --detach $c
    D=$O/$c; mkdir -p $D
    cargo test --release -p app --lib --no-fail-fast > $D/app_lib.log 2>&1; a=$?
    echo "$(git log -1 --format='%h' $c) app_lib $a $(grep -h '^test result' $D/app_lib.log | head -1)" >> $O/resumen_app.txt
  done
  echo fin >> $O/resumen_app.txt
  exit 0
fi
: > $O/resumen.txt
for c in $(git -C "$R" rev-list --reverse 2d14da7..db6df94); do
  git checkout -q -f --detach $c
  D=$O/$c; mkdir -p $D
  cargo fmt --all -- --check > $D/fmt.log 2>&1; f=$?
  cargo clippy --workspace --all-targets -- -D warnings > $D/clippy.log 2>&1; k=$?
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $D/wasm.log 2>&1; w=$?
  ORACULO_VECTORES="$V\\vectores_t7" cargo test --release --workspace --exclude app --no-fail-fast > $D/test.log 2>&1; t=$?
  cargo test --release -p app --bins --no-fail-fast > $D/app_resto.log 2>&1; ar=$?
  l="fmt $f clippy $k wasm $w test_sin_app $t app_resto $ar"
  for p in t9_level2p t9_jugador t9_recogibles t9_partida; do
    ORACULO_VECTORES="$V\\vectores_t9" cargo test --release -p oraculo --test $p --no-fail-fast -- --nocapture > $D/$p.log 2>&1; l="$l $p $?"
  done
  ORACULO_VECTORES="$V\\vectores_t6" cargo test --release -p oraculo --test t6_m05 --no-fail-fast > $D/t6_m05.log 2>&1; l="$l t6_m05 $?"
  cargo build --release -p replay > $D/build.log 2>&1
  $B/target_revision_c/release/replay.exe todas "$OPENPATTERSON_DISC" grabaciones > $D/todas.log 2>&1; l="$l todas $?"
  $B/target_revision_c/release/replay.exe oraculo "$OPENPATTERSON_DISC" > $D/oraculo.log 2>&1; l="$l oraculo $?"
  git diff --quiet $c~1 $c -- tools/nativo || l="$l TOCA_NATIVO"
  git status --short > $D/status.txt; l="$l status $(wc -l < $D/status.txt)"
  echo "$(git log -1 --format='%h %s' $c) | $l" >> $O/resumen.txt
done
echo fin >> $O/resumen.txt
