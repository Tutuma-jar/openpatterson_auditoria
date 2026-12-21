#!/bin/bash
# T5, 4.ª vuelta (E8), sobre 53bcc6c: atender_alerta pone también la petición; cada mutación del juego hace fallar
# enemy_alert_step.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz4
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5f
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt6_resumen.txt
cd $W
: > $R
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$1" > $L/wt6_$2.log 2>&1; echo "$2 $? $(grep -c 'llamada .*(paso' $L/wt6_$2.log)" >> $R; git diff --stat | tail -1 >> $R; git diff --name-only >> $R; git checkout -q -- .; }
cambia() { python - "$1" "$2" "$3" <<'P'
import sys
p,a,b=sys.argv[1:]
s=open(p,encoding='utf-8').read()
assert s.count(a)==1,(p,a)
open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,1))
P
}
for c in 8f7f9b3 53bcc6c; do git checkout -q --detach $c; cargo check --workspace --all-targets > $L/wt6_check_$c.log 2>&1; echo "check $c $?" >> $R; done
git checkout -q --detach 53bcc6c
cambia crates/sim/src/mundo.rs "    let b = alerta.otros.pop()?;" "    let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0))?;"
t5 enemy_alert_step e8_el_primero
cambia crates/sim/src/mundo.rs "    let b = alerta.otros.pop()?;" "    let b = *alerta.otros.last()?;"
t5 enemy_alert_step e8_sin_sacar
cambia crates/sim/src/mundo.rs "        enemigos[k].anim.peticion |= enemigo::req::ALERTADO;" "        let _ = k;"
t5 enemy_alert_step e8_sin_peticion
cambia crates/sim/src/mundo.rs "    if oye {" "    if true {"
t5 enemy_alert_step e8_siempre_alerta
cambia crates/sim/src/mundo.rs "    let oye = enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2);" "    let oye = enemigo::oye_la_voz(esc, &o.c, foto, &a.c, 0);"
t5 enemy_alert_step e8_sin_agachado
git checkout -q --detach 53bcc6c
echo FIN >> $R
