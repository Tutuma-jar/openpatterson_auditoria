#!/bin/bash
# Qué commit del REHAZ mueve piloto_4_1.
W=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/t5_rehaz
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t5d
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
D="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
cd $W
: > $L/biseca.txt
for c in 1889a0f 24a472f 2a48700 162b340 741aadd; do
  git checkout -q --detach $c
  cargo build --release -p replay > /dev/null 2>&1
  r=$($CARGO_TARGET_DIR/release/replay.exe "$D" grabaciones/piloto_4_1.opgrab --comparar grabaciones/piloto_4_1.traza 2>&1 | tail -3 | tr '\n' ' ')
  echo "$c: $r" >> $L/biseca.txt
done
git checkout -q --detach d84623b
echo FIN >> $L/biseca.txt
