#!/bin/bash
# Regenera los volcados de la shell (F8: cuenta_titulo y titulo) y los triángulos de los actores (.gt3).
set -e
R="/c/Proyectos/Open Patterson/openpatterson_rust"
F="/c/Proyectos/Open Patterson/openpatterson_auditoria/oraculo_moh/f8"
NAT="$F/target_nativo/i686-pc-windows-msvc/release/nativo_shell.exe"
ORA="$R/target/release/oraculo.exe"
DISCO="C:/Proyectos/Open Patterson/MOH/Medal of Honor (USA).cue"
mkdir -p "$F/regen"
cd "$R/grabaciones/oraculo"
for e in shell_*.entrada; do
  x="${e%.entrada}"
  [ -f "$F/regen/$x.modelos" ] && continue
  if [ -f "$x.nativo" ]; then
    n=$((16#$(tail -1 "$x.nativo" | sed 's/paso=\([0-9A-F]*\).*/\1/')))
  else
    n=$(python -c "import sys;print(sum(int(l.split('*')[0]) for l in open(sys.argv[1]) if '*' in l))" "$e")
  fi
  v=""
  [ -f "$x.vuelta" ] && v="--vuelta $x.vuelta"
  echo "$x: $n pasos $v"
  "$NAT" --disco "$DISCO" --pasos $n --entrada "$e" $v --volcado "$F/regen/$x.vol" --presentacion "$F/regen/$x.pres" > "$F/regen/$x.log" 2>&1
  "$ORA" filtrar-shell "$F/regen/$x.vol" "$x.nativo"
  "$ORA" filtrar-modelos "$F/regen/$x.pres" "$F/regen/$x.gt3"
  if [ "$(wc -l < "$F/regen/$x.gt3")" -gt 1 ]; then cp "$F/regen/$x.gt3" "$x.gt3"; fi
  "$ORA" modelos "$DISCO" "$F/regen/$x.vol" "$F/regen/$x.pres" $( [ -f "$x.vuelta" ] && echo "$x.vuelta" ) > "$F/regen/$x.modelos" 2>&1 || true
  rm -f "$F/regen/$x.pres"
done
echo hecho
