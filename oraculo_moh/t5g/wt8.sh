#!/bin/bash
# T5, 5.ª vuelta: mutaciones solo de la rama del ojo dado de atender_alerta_con (la que usa la prueba en las 9), y el
# alcance de la vista en las dos ramas.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz5
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5g
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt8_resumen.txt
cd $W
: > $R
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$1" > $L/wt8_$2.log 2>&1; echo "$2 $? fallos=$(grep -o '[0-9]* llamadas distintas del nativo; la primera: [^;]*' $L/wt8_$2.log | head -1) $(grep -o 'left: [0-9]*' $L/wt8_$2.log | head -1)" >> $R; git diff --name-only >> $R; git checkout -q -- .; }
cambia() { python - "$1" "$2" "$3" <<'P'
import sys
p,a,b=sys.argv[1:]
s=open(p,encoding='utf-8').read()
assert s.count(a)==1,(p,a)
open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,1))
P
}
git checkout -q --detach 7e53ddd
M=crates/sim/src/mundo.rs; E=crates/sim/src/enemigo.rs
cambia $M "        Some(ojo) => enemigo::oye_la_voz_desde(esc, &o.c, ojo, &a.c, a.anim.flags2)," "        Some(ojo) => !enemigo::oye_la_voz_desde(esc, &o.c, ojo, &a.c, a.anim.flags2),"
t5 enemy_alert_step e9_ojo_dado_al_reves
cambia $M "        Some(ojo) => enemigo::oye_la_voz_desde(esc, &o.c, ojo, &a.c, a.anim.flags2)," "        Some(_) => enemigo::oye_la_voz(esc, &o.c, None, &a.c, a.anim.flags2),"
t5 enemy_alert_step e9_ojo_dado_ignorado
cambia $E "        a.ia.alcance_vista,
    )
}" "        a.ia.alcance_vista >> 2,
    )
}"
t5 enemy_alert_step e9_alcance_cuarto
git checkout -q --detach 7e53ddd
echo FIN >> $R
