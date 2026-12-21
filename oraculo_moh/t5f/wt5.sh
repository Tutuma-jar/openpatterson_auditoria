#!/bin/bash
# T5, 4.ª vuelta (E8): cada prueba que ahora llama al juego falla si se cambia el juego (no la prueba), en un worktree
# aparte; y cada commit nuevo compila.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz4
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5f
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt5_resumen.txt
cd $W
: > $R
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$1" > $L/wt5_$2.log 2>&1; echo "$2 $? $(grep -c 'llamada .*(paso' $L/wt5_$2.log)" >> $R; git diff --stat | tail -1 >> $R; git diff --name-only >> $R; git checkout -q -- .; }
cambia() { python - "$1" "$2" "$3" <<'P'
import sys
p,a,b=sys.argv[1:]
s=open(p,encoding='utf-8').read()
assert s.count(a)==1,(p,a)
open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,1))
P
}
for c in 63f360a 0ecb288 1e297a6 6810a03 40de8c2; do git checkout -q --detach $c; cargo check --workspace --all-targets > $L/wt5_check_$c.log 2>&1; echo "check $c $?" >> $R; done
git checkout -q --detach 40de8c2
# E8: atender_alerta atiende el primero, o no saca a nadie.
cambia crates/sim/src/mundo.rs "    let b = alerta.otros.pop()?;" "    let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0))?;"
t5 enemy_alert_step e8_el_primero
cambia crates/sim/src/mundo.rs "    let b = alerta.otros.pop()?;" "    let b = *alerta.otros.last()?;"
t5 enemy_alert_step e8_sin_sacar
# inl_Jitter: con_temblor sin pasar la dispersión a 16 bits, y en medias unidades.
cambia crates/sim/src/enemigo.rs "    x.wrapping_add(rand.con_signo(i32::from(s as i16)) << 16)" "    x.wrapping_add(rand.con_signo(s) << 15)"
t5 inl_jitter jitter
# HealthPickup_Init: el botiquín grande como el pequeño.
cambia crates/sim/src/recogible.rs "    SALUD.get(usize::from(clase)).copied()" "    SALUD.get(usize::from(clase).min(1)).copied()"
t5 health_pickup_init salud
# Obj_DefaultOnDamage: la pieza que no golpea también hace su daño; o el daño del causante no cuenta.
cambia crates/sim/src/enemigo.rs "        Some(_) => 0," "        Some((_, d)) => d,"
t5 on_damage dano_sin_is_hit
cambia crates/sim/src/enemigo.rs "        None => dano," "        None => 0,"
t5 on_damage dano_del_causante_0
# golpe_de_pieza siempre por cuatro; tras_golpe_de_pieza con la pieza siguiente, o sin culatazo.
cambia crates/sim/src/proyectil.rs "    Some(if truco { dano.wrapping_mul(4) } else { dano })" "    Some(dano.wrapping_mul(4))"
t5 on_damage truco_siempre
cambia crates/sim/src/proyectil.rs "    en.anim.poner_var(evar::PIEZA, ib as i32);" "    en.anim.poner_var(evar::PIEZA, ib as i32 + 1);"
t5 on_damage pieza_mas_1
cambia crates/sim/src/proyectil.rs "    (clase == parte::GOLPEA && (perro || en.c.vida != antes)).then(|| {" "    (clase == parte::GOLPEA && perro).then(|| {"
t5 on_damage culatazo_solo_perro
git checkout -q --detach 40de8c2
echo FIN >> $R
