#!/bin/bash
# commits.sh DESDE: cada commit de DESDE..main por separado en un worktree: fmt, clippy (también wasm32), las pruebas
# del espacio (con vectores_t7, como verificar.sh), las cuatro pruebas de T9 con vectores_t9 (E6 de T9R 2.ª) y, si el
# commit toca tools/nativo, su fmt, clippy y pruebas.
R="/c/Proyectos/Open Patterson/openpatterson_rust"
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9C_commits
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_RAIZ='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
O=$B/t9c/commits; mkdir -p $O; : > $O/resumen.txt
git -C "$R" worktree remove --force $W 2>/dev/null
git -C "$R" worktree add --detach $W main > /dev/null 2>&1 || exit 9
cd $W
for c in $(git -C "$R" rev-list --reverse $1..main); do
  git checkout -q --detach $c
  cargo fmt --all -- --check > $O/$c.fmt.log 2>&1; f=$?
  cargo clippy --workspace --all-targets -- -D warnings > $O/$c.clippy.log 2>&1; k=$?
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $O/$c.wasm.log 2>&1; w=$?
  ORACULO_VECTORES="$ORACULO_RAIZ\\vectores_t7" cargo test --release --workspace --no-fail-fast > $O/$c.test.log 2>&1; t=$?
  r="fmt $f clippy $k wasm $w test $t"
  for p in t9_jugador t9_level2p t9_partida t9_recogibles; do
    ORACULO_VECTORES="$ORACULO_RAIZ\\vectores_t9" cargo test --release -p oraculo --test $p --no-fail-fast > $O/$c.$p.log 2>&1
    r="$r $p $?"
  done
  if git diff --quiet $c~1 $c -- tools/nativo; then :; else
    (cd tools/nativo && export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp' CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9c\target_commits_nativo' \
      && cargo fmt --check > $O/$c.nativo_fmt.log 2>&1; a=$?; cargo clippy --all-targets -- -D warnings > $O/$c.nativo_clippy.log 2>&1; b=$?; cargo test --release > $O/$c.nativo_test.log 2>&1; echo "nativo_fmt $a nativo_clippy $b nativo_test $?" > $O/$c.nativo.txt)
    r="$r $(cat $O/$c.nativo.txt)"
  fi
  echo "$(git log -1 --format='%h %s' $c) | $r" >> $O/resumen.txt
done
cd $B; git -C "$R" worktree remove --force $W
cat $O/resumen.txt
