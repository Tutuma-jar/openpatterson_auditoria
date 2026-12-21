#!/bin/bash
# verif_wt.sh COMMIT NOMBRE [nativo]: verificar.sh (y, con «nativo», las pruebas de tools/nativo) en un worktree
# --detach de COMMIT, con su propio target; los registros en t9b/verif_NOMBRE.
set -u
R="/c/Proyectos/Open Patterson/openpatterson_rust"
B9C=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9c
T9B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9b
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T9C_$2
git -C "$R" worktree remove --force $W 2>/dev/null
git -C "$R" worktree add --detach $W $1 > /dev/null 2>&1 || exit 9
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_verif'
export ORACULO_RAIZ='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
export AUDITORIA='C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
O=$B9C/verif_$2
bash $W/tools/oraculo/verificar.sh "$(cygpath -w $O)"
rc=$?
if [ "${3:-}" = nativo ]; then
  cd $W/tools/nativo
  export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
  export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t9b\target_nativo_verif'
  cargo fmt --check > $O/nativo_fmt.log 2>&1; echo "nativo_fmt $?" >> $O/estado.txt
  cargo clippy --all-targets -- -D warnings > $O/nativo_clippy.log 2>&1; echo "nativo_clippy $?" >> $O/estado.txt
  cargo test --release > $O/nativo_test.log 2>&1; echo "nativo_test $?" >> $O/estado.txt
  cd "$R"
fi
echo "fin $rc" >> $O/estado.txt
git -C "$R" worktree remove --force $W
