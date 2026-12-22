#!/bin/bash
# Genera los volcados de F10b: regen.sh <nativo_shell.exe> <oraculo.exe> <carpeta temporal> [nombre…]
set -e
F="$(cd "$(dirname "$0")" && pwd)"; NAT="$1"; ORA="$2"; S="$3"; shift 3
DISCO="C:/Proyectos/Open Patterson/MOH/Medal of Honor (USA).cue"
for x in "${@:-dos_partida dos_titulo dos_guerra vuelta_dos}"; do for y in $x; do
  n="shell_$y"; m="${y#dos_}"; [ "$y" = vuelta_dos ] && m=vuelta
  python "$F/gen.py" "$m" > "$F/$n.entrada"
  P=$(python -c "import sys;print(sum(int(l.split('*')[0]) for l in open(sys.argv[1],encoding='utf-8') if '*' in l))" "$F/$n.entrada")
  v=(); [ -f "$F/$n.vuelta" ] && v=(--vuelta "$F/$n.vuelta")
  "$NAT" --disco "$DISCO" --pasos "$P" --entrada "$F/$n.entrada" "${v[@]}" --volcado "$S/$n.vol" --presentacion "$S/$n.pres" > "$S/$n.log" 2>&1
  echo "$n $P: $(tail -1 "$S/$n.log" | cut -c1-120)"
  if [ -x "$ORA" ]; then
    "$ORA" filtrar-shell "$S/$n.vol" "$F/$n.nativo"
    "$ORA" filtrar-modelos "$S/$n.pres" "$F/$n.gt3"
  fi
done; done
