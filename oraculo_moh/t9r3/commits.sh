#!/bin/bash
# commits.sh: cada commit del segundo rehacer de T9 (3800f0a..4f79cff), sano por sí solo, en worktrees/T9R3_c.
set -u
R=/c/Proyectos/OpenPatterson/openpatterson_rust
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9R3_c
O=$B/t9r3/commits; mkdir -p $O; : > $O/resumen.txt
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_c'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
git -C $R worktree add --detach $W 3800f0a > /dev/null 2>&1 || exit 9
cd $W
for c in $(git -C $R rev-list --reverse 3800f0a..4f79cff); do
  git checkout -q -f --detach $c
  D=$O/$c; mkdir -p $D
  cargo fmt --all -- --check > $D/fmt.log 2>&1; f=$?
  cargo clippy --workspace --all-targets -- -D warnings > $D/clippy.log 2>&1; k=$?
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $D/wasm.log 2>&1; w=$?
  ORACULO_VECTORES="$V\\vectores_t7" cargo test --release --workspace --no-fail-fast > $D/test.log 2>&1; t=$?
  l="fmt $f clippy $k wasm $w test $t"
  for p in t9_level2p t9_jugador t9_recogibles t9_partida; do
    if [ -f tools/oraculo/tests/$p.rs ]; then
      ORACULO_VECTORES="$V\\vectores_t9" cargo test --release -p oraculo --test $p --no-fail-fast > $D/$p.log 2>&1; l="$l $p $?"
    fi
  done
  ORACULO_VECTORES="$V\\vectores_t6" cargo test --release -p oraculo --test t6_m05 --no-fail-fast > $D/t6_m05.log 2>&1; l="$l t6_m05 $?"
  cargo build --release -p replay > $D/build.log 2>&1
  $B/target_revision_c/release/replay.exe todas "$OPENPATTERSON_DISC" grabaciones > $D/todas.log 2>&1; l="$l todas $?"
  $B/target_revision_c/release/replay.exe oraculo "$OPENPATTERSON_DISC" > $D/oraculo.log 2>&1; l="$l oraculo $?"
  if ! git diff --quiet $c~1 $c -- tools/nativo; then
    ( cd tools/nativo && export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_nativo_c' && \
      cargo fmt --check > $D/nativo_fmt.log 2>&1; nf=$?; cargo clippy --all-targets -- -D warnings > $D/nativo_clippy.log 2>&1; nk=$?; \
      cargo test --release > $D/nativo_test.log 2>&1; nt=$?; echo "nativo $nf/$nk/$nt" > $D/nativo.txt )
    l="$l $(cat $D/nativo.txt)"
  fi
  git status --short > $D/status.txt
  echo "$(git log -1 --format='%h %s' $c) | $l" >> $O/resumen.txt
done
echo fin >> $O/resumen.txt
