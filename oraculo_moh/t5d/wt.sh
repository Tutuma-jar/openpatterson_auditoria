#!/bin/bash
# REHAZ T5: cada commit compila y cada prueba nueva falla sin su arreglo (worktree aparte).
R=C:/Proyectos/OpenPatterson/openpatterson_rust
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t5_rehaz
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5d
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5 ORACULO_FALLOS=10
: > $L/wt_resumen.txt
git -C $R worktree add --detach $W HEAD > $L/wt_crear.log 2>&1
cd $W
for c in 24a472f 2a48700 09ea2af 162b340 741aadd d84623b; do
  git checkout -q --detach $c
  cargo check --workspace --all-targets > $L/wt_check_$c.log 2>&1; echo "check $c $?" >> $L/wt_resumen.txt
done
git checkout -q --detach d84623b
# E1: sin la matriz en el choque con la caja.
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='''        let m = rot_yxz(angulos(c.rot_matriz));
        girar(&m, vel)'''
assert a in s; s=s.replace(a,a.replace('rot_matriz','rot'),1)
b='''fn rumbo_junto_a(c: &Cuerpo, caja: [i16; 3], normal: [i16; 3]) -> i32 {
    let m = rot_yxz(angulos(c.rot_matriz));'''
assert b in s; s=s.replace(b,b.replace('rot_matriz','rot'),1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt_resumen.txt
cargo test --release -p sim --lib -- enemigo::pruebas > $L/wt_e1.log 2>&1; echo "e1 $?" >> $L/wt_resumen.txt
git checkout -q -- .
# E2: sin VectorNormalSS.
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='''                    let v = crate::trig::vector_normal(v).0.map(|c| i32::from(c as i16));
'''
assert a in s; s=s.replace(a,'',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt_resumen.txt
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_set_attachments > $L/wt_e2.log 2>&1; echo "e2 $?" >> $L/wt_resumen.txt
git checkout -q -- .
# Culatazo: con ST_HIT_ABOVE/BELOW según la altura.
python - <<'PY'
p='crates/sim/src/proyectil.rs'; s=open(p,encoding='utf-8').read()
a='''        // (player.c:1112-1114). Su golpe nunca los marca.
        return true;'''
assert a in s
s=s.replace(a,'''        // (player.c:1112-1114). Su golpe nunca los marca.
        let dy = (en.c.pos.y.0 - _y.0) >> 16;
        if dy > 0 {
            en.anim.estado |= st::GOLPE_ARRIBA;
        } else if dy < 0 {
            en.anim.estado |= st::GOLPE_ABAJO;
        }
        return true;''',1)
s=s.replace('''    pb: [i32; 3],
) -> bool {
    use crate::anim::st;''','''    pb: [i32; 3],
    _y: Fx,
) -> bool {
    use crate::anim::st;''',1)
s=s.replace('tocado_con_pieza(en, s.clase, ib, pa, pb)','tocado_con_pieza(en, s.clase, ib, pa, pb, pos_jugador.y)',1)
open(p,'w',encoding='utf-8',newline='').write(s)
p='tools/oraculo/tests/t5_m03.rs'; s=open(p,encoding='utf-8').read()
a='tocado_con_pieza(&mut e, clase, hit, pa, pb)'
assert a in s
s=s.replace(a,'tocado_con_pieza(&mut e, clase, hit, pa, pb, Fx(campo(l, "other.pos.y", false).unwrap_or(0) as i32))',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt_resumen.txt
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 on_damage > $L/wt_culatazo.log 2>&1; echo "culatazo $?" >> $L/wt_resumen.txt
git checkout -q -- .
# E4: el casco que salta, sin corregir la posición con la velocidad del nativo.
python - <<'PY'
p='tools/oraculo/tests/t5_m03.rs'; s=open(p,encoding='utf-8').read()
a='''                for k in 0..3 {
                    p.pos[k] = p.pos[k].wrapping_sub(p.vel[k]).wrapping_add(n.vel[k]);
                }
'''
assert a in s; s=s.replace(a,'',1)
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $L/wt_resumen.txt
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_on_damage > $L/wt_casco.log 2>&1; echo "casco $?" >> $L/wt_resumen.txt
git checkout -q -- .
echo FIN >> $L/wt_resumen.txt
