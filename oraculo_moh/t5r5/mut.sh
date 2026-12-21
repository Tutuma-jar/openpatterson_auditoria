#!/bin/bash
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R4_wt
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r4/mut
M="python C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r4/mutar.py"
cd $W
export CARGO_BUILD_JOBS=2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_wt
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
E=crates/sim/src/enemigo.rs
MU=crates/sim/src/mundo.rs
P=crates/sim/src/proyectil.rs
RC=crates/sim/src/recogible.rs
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$@"; }
R=$L/resumen.txt; : > $R
run() { name=$1; shift; "$@" > $L/$name.log 2>&1; echo "$name $?" >> $R; git checkout -- . ; }
t5 > $L/m0_base_t5.log 2>&1; echo "m0_base_t5 $?" >> $R
# E8
$M $MU "let b = alerta.otros.pop()?;" "let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0))?;" && run a1_primero t5 enemy_alert_step
$M $MU "let oye = enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2);" "let oye = !enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2);" && run a2_oye_al_reves t5 enemy_alert_step
$M $MU "let oye = enemigo::oye_la_voz(esc, &o.c, foto, &a.c, a.anim.flags2);" "let oye = enemigo::oye_la_voz(esc, &o.c, foto.filter(|_| false), &a.c, a.anim.flags2);" && run a3_sin_foto t5 enemy_alert_step
$M $E "puede_ver(esc, b, f, a.pos, a.alto, agachado, a.ia.alcance_vista)" "puede_ver(esc, b, f, a.pos, a.alto, agachado, b.ia.alcance_vista)" && run a4_alcance_de_b t5 enemy_alert_step
$M $E "puede_ver(esc, b, f, a.pos, a.alto, agachado, a.ia.alcance_vista)" "puede_ver(esc, b, f, a.pos, a.alto, agachado, a.ia.alcance_vista / 4)" && run a5_alcance_cuarto t5 enemy_alert_step
# otras
$M $E "x.wrapping_add(rand.con_signo(i32::from(s as i16)) << 16)" "x.wrapping_add((rand.con_signo(i32::from(s as i16)) + 1) << 16)" && run j1_temblor_mas1 t5 inl_jitter
$M $E "x.wrapping_add(rand.con_signo(i32::from(s as i16)) << 16)" "x.wrapping_add((rand.con_signo(i32::from(s as i16)) + 1) << 16)" && run j1b_temblor_mas1_fire t5 enemy_fire
$M $RC "SALUD.get(usize::from(clase)).copied()" "SALUD.get(usize::from(clase).min(1)).copied()" && run h1_grande_como_botiquin t5 health_pickup_init
$M $E "        None => dano," "        None => dano + 1," && run d1_causante_mas1 t5 on_damage
$M $E "        Some(_) => 0," "        Some((_, d)) => d," && run d2_pieza_no_golpe_con_dano t5 on_damage
$M $P "(clase == parte::GOLPEA && (perro || en.c.vida != antes))" "(clase == parte::GOLPEA && en.c.vida != antes)" && run g1_perro_solo_si_herido t5 on_damage
$M $P "    en.anim.poner_var(evar::HERIDO_POR, obj_tipo::JUGADOR);
    en.anim.poner_var(evar::PIEZA, ib as i32);" "    en.anim.poner_var(evar::PIEZA, ib as i32);" && run g2_sin_herido_por t5 on_damage
$M $P "Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x2_0000).tono(0x1_0000, 0x3333)" "Sonido::new(0, snd0::CULATAZO, Some(en.entidad), en.c.pos, 0x1_0000).tono(0x1_0000, 0x3333)" && run g3_culatazo_volumen t5 on_damage
git status --short >> $R
echo FIN >> $R
