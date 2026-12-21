#!/bin/bash
# T3R2: cada prueba nueva de la T3 rehecha falla sin su arreglo (worktree T3R2_antes en a04331d).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T3R2_antes
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3r2/antes
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_antes
export CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t3
cd $W
: > $L/resumen.txt
for v in ninguna fija montar mira2p sintri stats pie; do
  git checkout -q -- crates tools
  case $v in
    fija) python -I - <<'PY'
p='crates/sim/src/jugador.rs'; s=open(p,encoding='utf-8').read()
a="""        self.causa = crate::arma_fija::TIPO;
        if let Some(p) = self.armas.piezas.get_mut(1) {
            p.clase = crate::rayo::PIEZA_APAGADA;
        }
"""
assert a in s; s=s.replace(a,""); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
    montar) git show a7a3822:crates/sim/src/arma_fija.rs > crates/sim/src/arma_fija.rs ;;
    mira2p) git diff 9d29eda^ 9d29eda -- crates/sim crates/app | git apply -R || echo "$v no aplica" >> $L/resumen.txt ;;
    sintri) sed -i 's/p == 0 \&\& c.tiene(accion::SALTAR) \&\& c.andar != 0/p == 0 \&\& c.andar != 0/' crates/sim/src/jugador.rs ;;
    stats) git diff d6ca1d5^ d6ca1d5 -- crates/sim/src/mundo.rs | git apply -R || echo "$v no aplica" >> $L/resumen.txt ;;
    pie) sed -i 's/        self.ojo_meta = OJO;$/        self.ojo_meta = OJO_AGACHADO;/' crates/sim/src/jugador.rs ;;
  esac
  git diff > $L/$v.diff
  cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=2 > $L/$v.t3.log 2>&1; t=$?
  o=-
  case $v in ninguna|fija|montar|mira2p|stats|sintri)
    cargo run --release -q -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1; o=$? ;;
  esac
  echo "$v t3=$t oraculo=$o $(grep -E '^test .*FAILED' $L/$v.t3.log | tr '\n' ' ')" >> $L/resumen.txt
done
git checkout -q -- crates tools
echo FIN >> $L/resumen.txt
