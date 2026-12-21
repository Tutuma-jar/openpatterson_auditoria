#!/bin/bash
# T10R: mutaciones de la shell del port; cada una se compila y pasa por `replay oraculo`; viva = 0 grabaciones cambian.
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
W=$B/worktrees/T10R_n
O=$B/t10r/mut; mkdir -p $O; : > $O/estado.txt
export CARGO_TARGET_DIR='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target_revision_mut'
DISC='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
S=crates/game/src/shell
cd $W || exit 1
mut() { # nombre archivo viejo nuevo
  git checkout -q -- crates
  python - "$2" "$3" "$4" <<'PY' || { echo "$1 NO_APLICA" >> $O/estado.txt; return; }
import sys
p,a,b=sys.argv[1:]
t=open(p,encoding='utf-8').read()
assert t.count(a)==1, t.count(a)
open(p,'w',encoding='utf-8',newline='').write(t.replace(a,b))
PY
  cargo build --profile pruebas -p replay > $O/$1.build 2>&1 || { echo "$1 NO_COMPILA" >> $O/estado.txt; return; }
  $B/target_revision_mut/pruebas/replay.exe oraculo "$DISC" > $O/$1.log 2>&1
  echo "$1 salida=$? $(grep -i 'cambian\|cambia' $O/$1.log | tail -1)" >> $O/estado.txt
}
mut m1_rotos $S/progreso.rs "self.rotos += e.rotos;" "self.rotos += 0 * e.rotos;"
mut m2_nota $S/progreso.rs "8_388_608.0 > 0.75" "8_388_608.0 > 0.95"
mut m3_plata $S/progreso.rs "estrellas >= 4);" "estrellas >= 5);"
mut m4_voz $S/flujo.rs "n >= 0x29" "n >= 0x28"
mut m5_fundido $S/dibujo.rs "PASOS_FUNDIDO: i32 = 6;" "PASOS_FUNDIDO: i32 = 7;"
mut m6_salud $S/progreso.rs "            n.salud = r.salud;" "            n.salud = r.salud / 2;"
mut m7_abierto $S/flujo.rs "let ab = self.progreso.abierto(mi, k - 1);" "let ab = self.progreso.abierto(mi, k - 1) || k == 4;"
git checkout -q -- crates
git status --short >> $O/estado.txt
echo fin >> $O/estado.txt
