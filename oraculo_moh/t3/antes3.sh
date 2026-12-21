#!/bin/bash
# T3 (tercera vez): cada prueba nueva de E5 y E6 falla sin su arreglo (worktree t3_e5 en 72debe7).
W=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/worktrees/t3_e5
L=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t3/antes3
mkdir -p $L
export CARGO_TARGET_DIR=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/target_t3_antes
export CARGO_BUILD_JOBS=2
export OPENPATTERSON_DISC="C:/Proyectos/OpenPatterson/MOH/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/vectores_t3
cd $W
: > $L/resumen.txt
for v in ninguna triangulo flag tope muerto; do
  git checkout -q -- crates tools
  case $v in
    # La regla de antes: el stick solo con triángulo (9d29eda).
    triangulo) python - <<'PY'
p='crates/sim/src/jugador.rs'; s=open(p,encoding='utf-8').read()
a="""            && (m < modo::APUNTAR_PRECISION || self.armas.apuntando)
            && c.andar != 0"""
b="""            && m < modo::APUNTAR_PRECISION
            && c.tiene(accion::SALTAR)
            && c.andar != 0"""
assert a in s; s=s.replace(a,b); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
    # Sin PlayerAxisWithFlag: el stick solo con la mira móvil.
    flag) python - <<'PY'
p='crates/sim/src/jugador.rs'; s=open(p,encoding='utf-8').read()
a="            && (m < modo::APUNTAR_PRECISION || self.armas.apuntando)\n"
assert a in s; s=s.replace(a,"            && m < modo::APUNTAR_PRECISION\n"); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
    # El stick lineal hasta 127, sin el tope del original.
    tope) python - <<'PY'
p='crates/sim/src/jugador.rs'; s=open(p,encoding='utf-8').read()
a="        (i64::from(e) * i64::from(self.max) * 255 / tope) as i32"
assert a in s; s=s.replace(a,"        let _ = tope;\n        (i64::from(e) * i64::from(self.max) / 127) as i32"); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
    # E6: el muerto vuelve a tocar el arma.
    muerto) python - <<'PY'
p='crates/sim/src/arma_fija.rs'; s=open(p,encoding='utf-8').read()
a="""                if j.muerte > 1 {
                    continue;
                }
"""
assert a in s; s=s.replace(a,""); open(p,'w',encoding='utf-8').write(s)
PY
    ;;
  esac
  git diff > $L/$v.diff.txt
  cargo test --release -p oraculo --test t3_m01 -- --nocapture --test-threads=4 > $L/$v.t3.log 2>&1; t=$?
  cargo test --release -p game --test disco ametralladora -- --nocapture > $L/$v.disco.log 2>&1; d=$?
  cargo run --release -q -p replay -- oraculo "$OPENPATTERSON_DISC" > $L/$v.oraculo.log 2>&1; o=$?
  echo "$v t3=$t disco=$d oraculo=$o $(grep -E '^test .*FAILED' $L/$v.t3.log $L/$v.disco.log | tr '\n' ' ') | $(tail -1 $L/$v.oraculo.log)" >> $L/resumen.txt
done
git checkout -q -- crates tools
echo FIN >> $L/resumen.txt
