W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T6R2_wt
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6r/mut
V='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh'
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_wt' OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
cd $W
python $B/aplicar.py lista "$@" | tr -d "\r" > $B/lista.txt
while read nombre que; do
  git checkout -q -- crates
  python $B/aplicar.py poner "$nombre" > $B/$nombre.log 2>&1 || { echo "$nombre NO_APLICA" >> $B/resultados_r2.txt; continue; }
  case $que in
    G) ORACULO_VECTORES="$V\\vectores_t6" cargo test --release -p oraculo --test t6_m05 -- --nocapture --test-threads=1 guiones_ >> $B/$nombre.log 2>&1; r=$?;;
    T:*) ORACULO_VECTORES="$V\\vectores_t6" cargo test --release -p oraculo --test t6_m05 -- --nocapture --test-threads=1 ${que#T:} >> $B/$nombre.log 2>&1; r=$?;;
    C:*) ORACULO_VECTORES="$V\\vectores_t6c" cargo test --release -p oraculo --test t6_carga -- --nocapture --test-threads=1 ${que#C:} >> $B/$nombre.log 2>&1; r=$?;;
    5:*) ORACULO_VECTORES="$V\\vectores_t5" cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 ${que#5:} >> $B/$nombre.log 2>&1; r=$?;;
    R) cargo build --release -p replay >> $B/$nombre.log 2>&1 && $CARGO_TARGET_DIR/release/replay oraculo "$OPENPATTERSON_DISC" >> $B/$nombre.log 2>&1; r=$?;;
    *) r=99;;
  esac
  if grep -q "error\[E\|could not compile" $B/$nombre.log; then echo "$nombre NO_COMPILA" >> $B/resultados_r2.txt
  elif [ $r -ne 0 ]; then echo "$nombre FALLA" >> $B/resultados_r2.txt; elif grep -q "test result: ok. [1-9]\|cambian respecto" $B/$nombre.log; then echo "$nombre PASA" >> $B/resultados_r2.txt; else echo "$nombre VACIA" >> $B/resultados_r2.txt; fi
done < $B/lista.txt
git checkout -q -- crates
echo "HECHO $(git status --porcelain | wc -l)" >> $B/resultados_r2.txt
