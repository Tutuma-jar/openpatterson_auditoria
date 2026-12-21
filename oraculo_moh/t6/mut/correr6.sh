# Corre cada mutación en el worktree y apunta si la prueba falla.
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t6_mut2
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t6/mut
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t6w2' ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t6' OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
cd $W
python $B/aplicar.py lista > $B/lista$TANDA.txt
: > $B/resultados$TANDA.txt
while read nombre que; do
  que=${que%$'\r'}
  python $B/aplicar.py poner "$nombre" || { echo "$nombre NO_APLICA" >> $B/resultados$TANDA.txt; continue; }
  if [ "$que" = replay ]; then
    cargo build --release -p replay > $B/$nombre.log 2>&1
    $CARGO_TARGET_DIR/release/replay oraculo "$OPENPATTERSON_DISC" >> $B/$nombre.log 2>&1; r=$?
  else
    t=${que#t6:}
    cargo test --release -p oraculo --test t6_m05 -- --nocapture $(echo $t | tr ',' ' ') > $B/$nombre.log 2>&1; r=$?
  fi
  if [ $r -ne 0 ]; then echo "$nombre FALLA" >> $B/resultados$TANDA.txt; else echo "$nombre PASA" >> $B/resultados$TANDA.txt; fi
  git checkout -q -- crates
done < $B/lista$TANDA.txt
echo HECHO >> $B/resultados$TANDA.txt
