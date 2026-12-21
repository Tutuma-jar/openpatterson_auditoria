#!/bin/bash
# T5, 3.ª vuelta (segunda tanda): el desempate del más cercano y el frente sin cabeceo en las demás pruebas que lo usan.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz3
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt4_resumen.txt
cd $W
: > $R
git checkout -q --detach 0dd1ac2
cargo check --workspace --all-targets > $L/wt4_check_0dd1ac2.log 2>&1; echo "check 0dd1ac2 $?" >> $R
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a="    for (i, q) in candidatos.rev() {"
assert a in s; s=s.replace(a,"    for (i, q) in candidatos {",1)
s=s.replace("candidatos: impl DoubleEndedIterator<Item = (usize, Vec3Fx)>,","candidatos: impl Iterator<Item = (usize, Vec3Fx)>,",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
cargo test -p sim --lib enemigo::pruebas > $L/wt4_empate.log 2>&1; echo "empate $? $(grep -c FAILED $L/wt4_empate.log)" >> $R; git checkout -q -- .
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
s=s.replace("proyectil::direccion(o.rot_y >> 16, o.cabeceo >> 16)","proyectil::direccion(o.rot_y >> 16, 0)",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
for t in enemy_set_attachments enemy_on_damage; do
  cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 $t > $L/wt4_e5_$t.log 2>&1; echo "e5 $t $? $(grep -c 'llamada .*(paso' $L/wt4_e5_$t.log)" >> $R
done
git checkout -q -- .
git checkout -q --detach 64a24c6
echo FIN >> $R
