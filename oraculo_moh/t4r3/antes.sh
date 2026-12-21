#!/bin/bash
# T4R3: repite que anim_cmd_query falla sin b1bc38b, y mira qué cambia 883256e. Un solo worktree, variantes en serie.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T4R3
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4r3/antes
export CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4
cd $W
E=crates/sim/src/enemigo.rs
T=tools/oraculo/tests/t4_m04.rs
quita() { python - "$E" <<'P'
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a="let i = self.vista.otros.iter().position(|o| o.h == h);"
assert s.count(a)==1
open(p,'w',encoding='utf-8').write(s.replace(a,"let i = self.vista.otros.iter().position(|o| o.h == h && o.vivo);"))
P
}
prueba() { cargo test --release -p oraculo --test t4_m04 -- --nocapture --test-threads=1 anim_cmd_query anim_cmd_get_quadrant > $L/$1.log 2>&1; echo "$1 $?" >> $L/resumen.txt; }
: > $L/resumen.txt
git checkout -q -- . ; prueba head
quita; git diff --stat >> $L/resumen.txt; prueba e3
git checkout -q 172302c -- $T; prueba e3_sin883
git checkout -q -- $E; prueba head_sin883
git checkout -q HEAD -- $T; git status --short >> $L/resumen.txt
quita
cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones > $L/e3_todas.log 2>&1; echo "e3_todas $?" >> $L/resumen.txt
cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/e3_oraculo.log 2>&1; echo "e3_oraculo $?" >> $L/resumen.txt
git checkout -q -- . ; git status --short >> $L/resumen.txt
echo FIN >> $L/resumen.txt
