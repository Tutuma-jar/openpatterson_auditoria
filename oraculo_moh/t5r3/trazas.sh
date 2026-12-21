#!/bin/bash
# T5R3: las trazas de regresión cambian solo por el orden de la cola (.rev() de cola_de_alerta).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R3_wt
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r3/trazas
M="python C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r3/mutar.py"
mkdir -p $L
cd $W
git checkout -- .
export CARGO_BUILD_JOBS=2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_wt
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
R=$L/resumen.txt; : > $R
for p in piloto_1_3 piloto_4_1 piloto_7_1; do git show cc1cdd4:grabaciones/$p.traza > $L/${p}_cc1cdd4.traza; done
$M crates/sim/src/enemigo.rs "    otros
        .iter()
        .rev()
        .filter(|o| {" "    otros
        .iter()
        .filter(|o| {"
for p in piloto_1_3 piloto_4_1 piloto_7_1; do
  cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/$p.opgrab --comparar $L/${p}_cc1cdd4.traza > $L/${p}_sin_rev_vs_cc1cdd4.log 2>&1; echo "$p sin_rev_vs_cc1cdd4 $?" >> $R
done
git checkout -- .
for p in piloto_1_3 piloto_4_1 piloto_7_1; do
  cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/$p.opgrab --comparar $L/${p}_cc1cdd4.traza > $L/${p}_head_vs_cc1cdd4.log 2>&1; echo "$p head_vs_cc1cdd4 $?" >> $R
done
git status --short >> $R
echo FIN >> $R
