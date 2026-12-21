#!/bin/bash
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R3_wt
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r3/mut
M="python C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r3/mutar.py"
cd $W
export CARGO_BUILD_JOBS=2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_wt
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
E=crates/sim/src/enemigo.rs
MU=crates/sim/src/mundo.rs
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$@"; }
sim() { cargo test --release -p sim --lib -- "$@"; }
R=$L/resumen.txt; : > $R
run() { name=$1; shift; "$@" > $L/$name.log 2>&1; echo "$name $?" >> $R; git checkout -- . ; }
# 0: base, sin mutar
t5 > $L/m0_base_t5.log 2>&1; echo "m0_base_t5 $?" >> $R
# 1: E5, el frente sin cabeceo
$M $E "proyectil::direccion(o.rot_y >> 16, o.cabeceo >> 16)" "proyectil::direccion(o.rot_y >> 16, 0)" && run m1_e5_sin_cabeceo t5 attachment_launch
# 2: E6, la cola sin .rev()
$M $E "    otros
        .iter()
        .rev()
        .filter(|o| {" "    otros
        .iter()
        .filter(|o| {" && run m2_e6_sin_rev t5 enemy_alert
# 3: E6, el port atiende el primero (paso_alerta) -> ¿lo ve alguna prueba?
$M $MU "let Some(b) = self.alerta.otros.pop() else {" "let Some(b) = (!self.alerta.otros.is_empty()).then(|| self.alerta.otros.remove(0)) else {" && run m3_paso_alerta_primero_t5 t5
$M $MU "let Some(b) = self.alerta.otros.pop() else {" "let Some(b) = (!self.alerta.otros.is_empty()).then(|| self.alerta.otros.remove(0)) else {" && run m3_paso_alerta_primero_sim sim
# 4: agachado ignorado
$M $E "let agachado = a_flags2 & obj2::AGACHADO != 0;" "let agachado = a_flags2 & 0 != 0;" && run m4_sin_agachado_sim sim voz
$M $E "let agachado = a_flags2 & obj2::AGACHADO != 0;" "let agachado = a_flags2 & 0 != 0;" && run m4_sin_agachado_t5 t5 enemy_alert_step
# 5: E7, sin el +5 de más allá de 1300
$M $E "                    if d > 1300 {
                        rapidez += 5;" "                    if d > 1300000 {
                        rapidez += 5;" && run m5_e7_sin_mas5 t5 enemy_set_attachments
# 5b: E7, vel.y lejos con umbral 2500
$M $E "let y = if d > 2000 { -0x23_0000 } else { -0x1E_0000 };" "let y = if d > 2500 { -0x23_0000 } else { -0x1E_0000 };" && run m5b_e7_umbral_vel_y t5 enemy_set_attachments
# 6: 0dd1ac2, sin .rev() en el_mas_cercano
$M $E "for (i, q) in candidatos.rev() {" "for (i, q) in candidatos {" && run m6_empate_sim sim empate
# 7: E2 sigue mordiendo con los vectores nuevos: rumbo -1
$M $E "let g = ratan2(v[0], v[2]);" "let g = ratan2(v[0], v[2]) - 1;" && run m7_e2_rumbo_menos1 t5 enemy_set_attachments
git status --short >> $R
echo FIN >> $R
