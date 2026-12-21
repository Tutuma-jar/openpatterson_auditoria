#!/bin/bash
# T5R2: experimentos de «falla sin el arreglo» en un worktree aparte (cc1cdd4).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/T5R2_wt
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t5r2
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_revision_wt CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t5 ORACULO_FALLOS=20
R=$L/wt_resumen.txt
: > $R
cd $W
git checkout -q -- . ; git status --short >> $R

# X1: 741aadd quitado. proyectil.rs de 162b340 (antes del arreglo) y la prueba pasando la altura del jugador.
git checkout -q 162b340 -- crates/sim/src/proyectil.rs
# d84623b hizo pública `velocidad`; se mantiene para que compile la prueba.
python - <<'PY'
import re
p='crates/sim/src/proyectil.rs'; s=open(p,encoding='utf-8').read()
assert s.count('pub(crate) fn velocidad(')==1
s=s.replace('pub(crate) fn velocidad(', 'pub fn velocidad(')
open(p,'w',encoding='utf-8',newline='').write(s)
p='tools/oraculo/tests/t5_m03.rs'; s=open(p,encoding='utf-8').read()
a='tocado_con_pieza(&mut e, clase, hit, pa, pb)'
assert s.count(a)==1
s=s.replace(a,'tocado_con_pieza(&mut e, clase, hit, pa, pb, Fx(campo(l, "other.pos.y", false).ok_or("-")? as i32))')
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $R
git diff 741aadd^ -- crates/sim/src/proyectil.rs | grep -c '^[-+][^-+]' >> $R
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 on_damage > $L/x1_sin_741aadd.log 2>&1; echo "x1 $?" >> $R
git checkout -q HEAD -- . ; git status --short >> $R

# X2a: sin VectorNormalSS.
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='let v = crate::trig::vector_normal(v).0.map(|c| i32::from(c as i16));'
assert s.count(a)==1; s=s.replace(a,'')
open(p,'w',encoding='utf-8',newline='').write(s)
p='tools/oraculo/tests/t5_m03.rs'; s=open(p,encoding='utf-8').read()
a='            dif(&mut d, "granadas del nativo", granadas, nat_g.len());'
assert s.count(a)==1
s=s.replace(a,a+'\n            if !nat_g.is_empty() { eprintln!("T5R2 GRANADA {corrida} llamada {} paso {} cmd {:#x} nat {:?}", l.n, l.paso, cmd, nat_g); }')
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $R
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_set_attachments > $L/x2a_sin_normal.log 2>&1; echo "x2a $?" >> $R
git checkout -q HEAD -- .

# X2b: con normalización, pero el rumbo de la granada recta -1 (otro lado que T5).
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='let g = ratan2(v[0], v[2]);'
assert s.count(a)==1; s=s.replace(a,'let g = ratan2(v[0], v[2]) - 1;')
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $R
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_set_attachments > $L/x2b_rumbo_menos1.log 2>&1; echo "x2b $?" >> $R
git checkout -q HEAD -- .

# X3: el fogonazo no sale en el último tiro de la ráfaga (otra mutación que la de T5).
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='''        self.c.fogonazo = true;
        let fu = &mut self.c.fuego;
        fu.rafaga -= 1;'''
assert s.count(a)==1
s=s.replace(a,'''        self.c.fogonazo = self.c.fuego.rafaga != 1;
        let fu = &mut self.c.fuego;
        fu.rafaga -= 1;''')
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $R
cargo test --release -p oraculo --test t5_m03 -- --nocapture --test-threads=1 enemy_fire > $L/x3_fogonazo.log 2>&1; echo "x3 $?" >> $R
git checkout -q HEAD -- .

# X4: la traza de piloto_4_1 sin la normalización frente a la de 1889a0f (antes de cc1cdd4), y con ella frente a cc1cdd4.
git show 1889a0f:grabaciones/piloto_4_1.traza > $L/piloto_4_1_1889a0f.traza
python - <<'PY'
p='crates/sim/src/enemigo.rs'; s=open(p,encoding='utf-8').read()
a='let v = crate::trig::vector_normal(v).0.map(|c| i32::from(c as i16));'
assert s.count(a)==1; s=s.replace(a,'')
open(p,'w',encoding='utf-8',newline='').write(s)
PY
git diff --stat >> $R
cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/piloto_4_1.opgrab --comparar $L/piloto_4_1_1889a0f.traza > $L/x4_sin_normal_vs_1889a0f.log 2>&1; echo "x4a $?" >> $R
cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/piloto_4_1.opgrab --comparar grabaciones/piloto_4_1.traza > $L/x4_sin_normal_vs_cc1cdd4.log 2>&1; echo "x4b $?" >> $R
git checkout -q HEAD -- .
cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/piloto_4_1.opgrab --comparar $L/piloto_4_1_1889a0f.traza > $L/x4_head_vs_1889a0f.log 2>&1; echo "x4c $?" >> $R
cargo run --release -p replay -- "$OPENPATTERSON_DISC" grabaciones/piloto_4_1.opgrab --traza $L/piloto_4_1_head.traza --comparar grabaciones/piloto_4_1.traza > $L/x4_head_vs_cc1cdd4.log 2>&1; echo "x4d $?" >> $R
git status --short >> $R
echo FIN >> $R
