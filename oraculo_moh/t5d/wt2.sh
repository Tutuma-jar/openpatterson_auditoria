#!/bin/bash
# REHAZ T5: que las pruebas nuevas miren lo que dicen (estropeando el port a propósito en el worktree).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5d
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5 ORACULO_FALLOS=10
cd $W
: > $L/wt2_resumen.txt
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='''                    let g = ratan2(v[0], v[2]);'''
assert a in s; s=s.replace(a,'''                    let g = ratan2(v[0], v[2]) + 1;''',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt2_resumen.txt
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_set_attachments > $L/wt2_rumbo.log 2>&1; echo "rumbo+1 $?" >> $L/wt2_resumen.txt
git checkout -q -- .
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='''        let fu = &mut self.c.fuego;
        fu.rafaga -= 1;'''
assert a in s; s=s.replace(a,a+'''
        fu.espera += 1;''',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt2_resumen.txt
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_fire > $L/wt2_rafaga.log 2>&1; echo "rafaga $?" >> $L/wt2_resumen.txt
git checkout -q -- .
echo FIN >> $L/wt2_resumen.txt
