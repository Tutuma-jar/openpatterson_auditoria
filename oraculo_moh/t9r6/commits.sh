#!/bin/bash
# commits.sh (T9R 6.ª): cada commit de la muestra, sano por sí solo, en worktrees/T9R6_c, perfil pruebas.
# Antes de ae603ac, t9_partida corre también con la raíz sin locutor_12_2_25 (t9f/vectores_t9_sin_locutor).
set -u
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9R6_c
O=$B/t9r6/commits; mkdir -p $O
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_c'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
T=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_c/pruebas
cd $W
for c in "$@"; do
  git checkout -f --detach $c -q
  R=$O/$c; mkdir -p $R
  e() { echo "$c $1 $2" >> $O/estado.txt; }
  cargo fmt --all -- --check > $R/fmt.log 2>&1; e fmt $?
  cargo clippy --workspace --all-targets -- -D warnings > $R/clippy.log 2>&1; e clippy $?
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $R/wasm.log 2>&1; e wasm $?
  cargo test --profile pruebas --workspace --exclude oraculo --exclude app --no-fail-fast > $R/test.log 2>&1; e test_sin_app $?
  cargo test --profile pruebas -p oraculo --lib --bins --test grabaciones --no-fail-fast > $R/test_oraculo.log 2>&1; e test_oraculo $?
  ORACULO_VECTORES="$V\\vectores_t6" cargo test --profile pruebas -p oraculo --test t6_m05 --no-fail-fast > $R/t6.log 2>&1; e t6_m05 $?
  for t in t9_level2p t9_jugador t9_recogibles t9_partida; do
    ORACULO_VECTORES="$V\\vectores_t9" cargo test --profile pruebas -p oraculo --test $t --no-fail-fast -- --nocapture > $R/$t.log 2>&1; e $t $?
  done
  if ! git merge-base --is-ancestor ae603ac $c; then
    ORACULO_VECTORES="$V\\t9f\\vectores_t9_sin_locutor" cargo test --profile pruebas -p oraculo --test t9_partida --no-fail-fast -- --nocapture > $R/t9_partida_sinloc.log 2>&1; e t9_partida_sinloc $?
  fi
  cargo build --profile pruebas -p replay > $R/build.log 2>&1
  $T/replay.exe todas "$OPENPATTERSON_DISC" grabaciones > $R/todas.log 2>&1; e todas $?
  $T/replay.exe oraculo "$OPENPATTERSON_DISC" > $R/oraculo.log 2>&1; e oraculo $?
  git status --short > $R/status.txt; e status $(wc -l < $R/status.txt)
done
# app --lib aparte, al final, sola
for c in "$@"; do
  git checkout -f --detach $c -q
  cargo test --profile pruebas -p app --lib --no-fail-fast > $O/$c/app_lib.log 2>&1; echo "$c app_lib $?" >> $O/estado.txt
done
echo fin >> $O/estado.txt
