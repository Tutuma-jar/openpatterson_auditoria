#!/bin/bash
# commits_e8.sh DESDE: fmt y clippy (también wasm32) de cada commit de DESDE..main en un worktree, por separado.
R=/c/Proyectos/OpenPatterson/openpatterson_rust
T9B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T9B_e8
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_e8'
O=$T9B/e8; mkdir -p $O; : > $O/resumen.txt
git -C $R worktree remove --force $W 2>/dev/null
git -C $R worktree add --detach $W main > /dev/null 2>&1 || exit 9
cd $W
for c in $(git -C $R rev-list --reverse $1..main); do
  git checkout -q --detach $c
  cargo fmt --all -- --check > $O/$c.fmt.log 2>&1; f=$?
  cargo clippy --workspace --all-targets -- -D warnings > $O/$c.clippy.log 2>&1; k=$?
  cargo clippy --workspace --target wasm32-unknown-unknown -- -D warnings > $O/$c.wasm.log 2>&1; w=$?
  echo "$(git log -1 --format='%h %s' $c) | fmt $f clippy $k wasm $w" >> $O/resumen.txt
done
cd $T9B; git -C $R worktree remove --force $W
cat $O/resumen.txt
