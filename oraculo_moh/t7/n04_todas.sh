#!/bin/bash
# n04 (la r13 al revés): la flecha del indicador pasa a enteros antes de restar. t7_m06 no la ve (equivalente en los
# datos del nativo); replay todas sí, en piloto_9_1. Salida: mut/n04_todas.log.
W=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t7b
cd $W; git checkout -q -f --detach d6abaf8
python - <<'P'
p=r'C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\worktrees\t7b\crates\sim\src\proyectil.rs'
s=open(p,encoding='utf-8').read(); a='(p[k].0.wrapping_sub(q[k].0) >> 16) as i16'
assert s.count(a)==1
open(p,'w',encoding='utf-8').write(s.replace(a,'((p[k].0 >> 16) as i16).wrapping_sub((q[k].0 >> 16) as i16)'))
P
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_t7w'
cargo build --release -p replay > /dev/null 2>&1
/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t7w/release/replay.exe todas 'C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue' grabaciones > /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t7/mut/n04_todas.log 2>&1
echo "salida $?" >> /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t7/mut/n04_todas.log
git checkout -q -f --detach d6abaf8
