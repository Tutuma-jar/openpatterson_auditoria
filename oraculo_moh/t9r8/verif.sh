#!/bin/bash
# verif.sh (T9R 8.ª): verificación completa en worktrees/T9R8 a 7322275, target_revision, perfil pruebas.
set -u
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T9R8
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9r8/verif
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision'
export ORACULO_RAIZ='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
export AUDITORIA='C:\Proyectos\OpenPatterson\openpatterson_auditoria\auditoria_openpatterson\revision'
mkdir -p $O
date > $O/inicio.txt
bash $W/tools/oraculo/verificar.sh "$(cygpath -w $O)"
rc=$?
cd $W
cargo test --profile pruebas -p app --lib --no-fail-fast > $O/app_lib.log 2>&1; echo "app_lib $?" >> $O/estado.txt
cd $W/tools/nativo
export OPENPATTERSON_DECOMP='C:\Proyectos\OpenPatterson\moh99_decomp'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_nativo'
cargo fmt --check > $O/nativo_fmt.log 2>&1; echo "nativo_fmt $?" >> $O/estado.txt
cargo clippy --all-targets -- -D warnings > $O/nativo_clippy.log 2>&1; echo "nativo_clippy $?" >> $O/estado.txt
cargo test --release > $O/nativo_test.log 2>&1; echo "nativo_test $?" >> $O/estado.txt
echo "fin $rc" >> $O/estado.txt
date >> $O/inicio.txt
