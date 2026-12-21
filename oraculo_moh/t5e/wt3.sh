#!/bin/bash
# T5, 3.ª vuelta: que cada prueba nueva falle sin su arreglo, en un worktree aparte; y de qué commit vienen las trazas.
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz3
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5e
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5
R=$L/wt3_resumen.txt
cd $W
: > $R
t5() { cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 "$1" > $L/wt3_$2.log 2>&1; echo "$2 $? $(grep -c 'llamada .*(paso' $L/wt3_$2.log)" >> $R; git diff --stat | tail -1 >> $R; git checkout -q -- .; }
# Cada commit compila.
for c in e7ad0bd b522ade b06a854 64a24c6; do git checkout -q --detach $c; cargo check --workspace --all-targets > $L/wt3_check_$c.log 2>&1; echo "check $c $?" >> $R; done
git checkout -q --detach 64a24c6
# E5: el frente sin el cabeceo.
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
s=s.replace("proyectil::direccion(o.rot_y >> 16, o.cabeceo >> 16)","proyectil::direccion(o.rot_y >> 16, 0)",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
t5 attachment_launch e5_sin_cabeceo
# E6: la cola en el orden de la vista (sin el .rev()).
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a="""    otros
        .iter()
        .rev()
        .filter("""
assert a in s; s=s.replace(a,"""    otros
        .iter()
        .filter(""",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
t5 enemy_alert_others e6_sin_rev
# E6: Enemy_AlertStep atiende el primero en vez del último (la prueba lo mira).
python - <<'P'
p='tools/oraculo/tests/t5_m03.rs'; s=open(p,encoding='utf-8').read()
a="        let b = alerta.otros.pop();"
assert a in s; s=s.replace(a,"        let b = (!alerta.otros.is_empty()).then(|| alerta.otros.remove(0));",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
t5 enemy_alert_step e6_el_primero
# E6: el agachado no cuenta.
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a="    let agachado = a_flags2 & obj2::AGACHADO != 0;"
assert a in s; s=s.replace(a,"    let agachado = a_flags2 & obj2::AGACHADO != 0 && false;",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
cargo test -p sim --lib enemigo::pruebas > $L/wt3_e6_sin_agachado.log 2>&1; echo "e6_sin_agachado $? $(grep -c FAILED $L/wt3_e6_sin_agachado.log)" >> $R; git checkout -q -- .
# E7: la rapidez de ATTC_THROW +1, y su vel.y de lejos como la de cerca.
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a="                    let mut rapidez = ((d >> 4) + 30).min(100);"
assert a in s; s=s.replace(a,"                    let mut rapidez = ((d >> 4) + 30).min(100) + 1;",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
t5 enemy_set_attachments e7_rapidez
python - <<'P'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a="                    let y = if d > 2000 { -0x23_0000 } else { -0x1E_0000 };"
assert a in s; s=s.replace(a,"                    let y = -0x1E_0000;",1)
open(p,'w',encoding='utf-8',newline='\n').write(s)
P
t5 enemy_set_attachments e7_vel_y
# Las trazas de regresión que cambian: con cada commit del port, frente a las de cc1cdd4.
D="$OPENPATTERSON_DISC"
for c in e7ad0bd b522ade; do
  git checkout -q --detach $c
  cargo build --release -p replay > /dev/null 2>&1
  for g in piloto_1_3 piloto_4_1 piloto_7_1; do
    git show cc1cdd4:grabaciones/$g.traza > $L/esperada.traza
    r=$($CARGO_TARGET_DIR/release/replay.exe "$D" grabaciones/$g.opgrab --comparar $L/esperada.traza 2>&1 | grep -E "igual|distinta" | head -1)
    echo "traza $c $g: $r" >> $R
  done
done
git checkout -q --detach 64a24c6
echo FIN >> $R
