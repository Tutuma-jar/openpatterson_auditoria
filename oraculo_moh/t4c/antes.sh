#!/bin/bash
# Quita el arreglo de la tercera entrega de T4 en un worktree aparte (en HEAD) y corre las pruebas.
# e3: Ctx::objeto vuelve a pedir o.vivo.
R=C:/Proyectos/OpenPatterson/openpatterson_rust
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t4c/antes
mkdir -p $L
export CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t4c
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t4
git -C $R worktree remove --force $W/t4c_e3 2>/dev/null
git -C $R worktree add --detach $W/t4c_e3 HEAD > /dev/null 2>&1
python - "$W/t4c_e3/crates/sim/src/enemigo.rs" <<'P'
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
a="let i = self.vista.otros.iter().position(|o| o.h == h);"
assert s.count(a)==1
open(p,'w',encoding='utf-8').write(s.replace(a,"let i = self.vista.otros.iter().position(|o| o.h == h && o.vivo);"))
P
( cd $W/t4c_e3 && git diff && cargo test --release -p oraculo --test t4_m04 -- --nocapture anim_cmd_query anim_cmd_get_quadrant; cargo run --release -p replay -- todas "$OPENPATTERSON_DISC" grabaciones; cargo run --release -p replay -- oraculo "$OPENPATTERSON_DISC" ) > $L/e3.log 2>&1
echo "e3 $?"
echo HECHO
