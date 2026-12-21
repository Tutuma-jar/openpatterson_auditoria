#!/bin/bash
# Pruebas de que las pruebas nuevas de la T3 rehecha fallan sin su arreglo (worktree t3_rehacer en d6ca1d5).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t3_rehacer
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3/antes2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t3_antes
export CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t3
cd $W
: > $L/resumen.txt
for v in ninguna fija mira2p stats pie; do
  git checkout -q -- crates tools
  case $v in
    fija) python - <<'PY'
p='crates/sim/src/jugador.rs'; s=open(p,encoding='utf-8').read()
a="""        self.causa = crate::arma_fija::TIPO;
        if let Some(p) = self.armas.piezas.get_mut(1) {
            p.clase = crate::rayo::PIEZA_APAGADA;
        }
"""
assert a in s; s=s.replace(a,""); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
    mira2p) git diff 9d29eda^ 9d29eda -- crates/sim crates/app | git apply -R || echo "no aplica" >> $L/resumen.txt ;;
    stats) git diff d6ca1d5^ d6ca1d5 -- crates/sim/src/mundo.rs | git apply -R || echo "no aplica" >> $L/resumen.txt ;;
    pie) sed -i 's/        self.ojo_meta = OJO;$/        self.ojo_meta = OJO_AGACHADO;/' crates/sim/src/jugador.rs; grep -c "self.ojo_meta = OJO_AGACHADO;" crates/sim/src/jugador.rs >> $L/resumen.txt ;;
  esac
  git diff --stat > $L/$v.diff.txt
  cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=4 > $L/$v.t3.log 2>&1; t=$?
  cargo run --release -q -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1; o=$?
  echo "$v t3=$t oraculo=$o $(grep -E '^test .*FAILED' $L/$v.t3.log | tr '\n' ' ') | $(tail -1 $L/$v.oraculo.log)" >> $L/resumen.txt
done
git checkout -q -- crates tools
echo FIN >> $L/resumen.txt
