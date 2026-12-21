#!/bin/bash
# t9e (E1 de T9R 4.ª): los vectores de Powerups_Update, Powerup_Expire y Player_Reset en los pasos de cada corrida
# de piloto en que se quita un potenciador, con --vectores-pasos (las 300 primeras llamadas se gastan en el arranque).
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh
cd $B/t9e
source $B/t9b/env.sh; export ORACULO_TARGET="$(cygpath -w $T9B/target_nativo)"
corre() { # GRAB NOMBRE A-B
  cp pila/$1.opgrab expira/$2.opgrab
  $T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w expira/$2.opgrab)" "$(cygpath -w expira/$2)" --vectores "$(cygpath -w expira/lista.txt)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 --vectores-pasos $3 > expira/$2.out 2>&1
  echo "$2 $?"
}
corre pila_12_2 expira_12_2_1292 1285-1295 &
corre pila_12_2 expira_12_2_1891 1885-1893 &
wait
corre pila_12_5 expira_12_5_2729 2723-2731 &
corre pila_12_5 expira_12_5_3167 3162-3169 &
wait
