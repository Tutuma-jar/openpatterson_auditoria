#!/bin/bash
# t9g (sexto REHAZ de T9): cada commit, sano por sí solo, en worktrees/T9G_c. Uso: commits.sh COMMIT...
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T9G_c
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9g/commits; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t9g_c'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
cd $W
for c in "$@"; do
  git checkout -f --detach $c -q
  R=$O/$c; mkdir -p $R
  cargo fmt --all -- --check > $R/fmt.log 2>&1; echo "$c fmt $?" >> $O/estado.txt
  cargo clippy --workspace --all-targets -- -D warnings > $R/clippy.log 2>&1; echo "$c clippy $?" >> $O/estado.txt
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $R/clippy_wasm.log 2>&1; echo "$c clippy_wasm $?" >> $O/estado.txt
  cargo test --profile pruebas -p sim -p game -p assets --no-fail-fast > $R/test.log 2>&1; echo "$c test $?" >> $O/estado.txt
  for t in t9_level2p t9_jugador t9_recogibles t9_partida; do
    ORACULO_VECTORES="$V\\vectores_t9" cargo test --profile pruebas -p oraculo --test $t --no-fail-fast > $R/$t.log 2>&1; echo "$c $t $?" >> $O/estado.txt
  done
  git status --short > $R/status.txt
done
echo fin >> $O/estado.txt
