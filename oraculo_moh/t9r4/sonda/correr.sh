#!/bin/bash
# correr.sh (4.ª T9R): la sonda de girando por modo en T9R4_mut, con 63ee0eb (2d14da7) y sin él (jugador.rs de 4f79cff).
set -u
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T9R4_mut; S=$B/t9r4/sonda
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_mut'
export OPENPATTERSON_DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
export ORACULO_VECTORES='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\vectores_t9'
cd $W
for v in con sin; do
  git checkout -q -- .
  [ $v = sin ] && git checkout -q 4f79cff -- crates/sim/src/jugador.rs
  python $S/parche2.py "$(cygpath -w $W)"
  cargo test --release -p oraculo --test t9_level2p partida_dos_jugadores -- --nocapture > $S/salida_$v.log 2>&1; echo "rc $?" >> $S/salida_$v.log
done
git checkout -q HEAD -- . ; git status --short > $S/status_final.txt
