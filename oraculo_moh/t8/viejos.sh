#!/bin/bash
# Los commits de la primera ronda de T8 (e363ab3..2378322), uno a uno en worktrees/t8_viejos: huella_dorada,
# grabaciones_de_regresion (disco) y t8_m07 con vectores_t8. Salida en t8/viejos.log.
R=/c/Proyectos/OpenPatterson/openpatterson_rust
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t8_viejos
L=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t8/viejos.log
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t8v'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t8'
: > $L
git -C $R worktree remove --force $W 2>/dev/null
git -C $R worktree add --detach $W 7adf8a5 -q
for c in $(git -C $R rev-list --reverse 7adf8a5..2378322); do
  git -C $W checkout -q -f --detach $c
  cd $W
  h=$(cargo test -q --release -p sim huella_dorada 2>&1 | grep -c "test result: ok. 1 passed")
  g=$(cargo test -q --release -p game --test disco grabaciones_de_regresion 2>&1 | grep -c "test result: ok. 1 passed")
  t=$(cargo test --release -p oraculo --test t8_m07 2>&1 | grep -E "^test .* FAILED" | awk '{print $2}' | tr '\n' ' ')
  echo "$(git log --oneline -1 | cut -c1-70) | huella $h | regresion $g | t8_m07 falla: ${t:-nada}" >> $L
  cd $R
done
git -C $R worktree remove --force $W; git -C $R worktree prune
echo fin >> $L
