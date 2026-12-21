#!/bin/bash
# t9f: ventanas de vectores para las ramas del barrido que tienen datos en el nativo (en t9f/ven2, sin instalar).
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh; VT=$B/vectores_t9
cd $B/t9f
source $B/t9b/env.sh; export ORACULO_TARGET="$(cygpath -w $B/t9b/target_nativo_verif)"
corre() { # ORIGEN(carpeta o ruta opgrab) NOMBRE A-B FUNCIONES...
  o=$1; n=$2; w=$3; shift 3
  if [ -d $VT/$o ]; then g=$VT/$o/$o.opgrab; ini=$VT/$o/vectores/Player_Init.txt; else g=$B/t9e/pila/$o.opgrab; ini=$B/t9e/expira/init_$o/vectores/Player_Init.txt; fi
  mkdir -p ven2; printf "%s\n" "$@" > ven2/$n.lista; cp $g ven2/$n.opgrab
  $T9B/bin/oraculo.exe nativo "$OPENPATTERSON_DISC" "$(cygpath -w ven2/$n.opgrab)" "$(cygpath -w ven2/$n)" --vectores "$(cygpath -w ven2/$n.lista)" --vectores-max 300 --vectores-ctl 1 --vectores-mem 600 --vectores-pasos $w > ven2/$n.out 2>&1
  r=$?; cp ven2/$n.opgrab ven2/$n/; echo "${w/-/ }" > ven2/$n/ventana.txt; cp $ini ven2/$n/vectores/ 2>/dev/null
  echo "$n $r $(cd ven2/$n/vectores && grep -c '^llamada' *.txt | tr '\n' ' ')"
}
corre mata2_12_2 empuje_12_2_2913 2910-2916 SetPushDir &
corre mata2_12_2 locutor_12_2_25 18-32 SoundQueue_Update SoundQueue_Push &
corre azar_12_1 reinicio_12_1_2524 2520-2528 inl_ResetPlayer Player_Reset &
corre pila_12_2 herida_12_2_943 938-1240 Obj_Hurt &
wait
corre apuntar_level2p_12_1 mirada_12_1_210 195-245 Player_AimCamera PlayerAxisWith PlayerAxis PlayerPitch &
corre pot_12_3_303 lejos_12_3_6219 6215-6232 PlayerScaleAim &
corre centro_12_2 granada_12_2_186 180-200 Player_UseWeapon Player_ThrowGrenade &
corre azar_12_3 bazuca_12_3_1432 1428-1440 Player_Fire Player_UseWeapon Projectile_Create &
wait
