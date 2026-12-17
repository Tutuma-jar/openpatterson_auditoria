#!/bin/bash
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T2R3_extra
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
export OPENPATTERSON_DISC="C:/Users/Pablo/Documents/Proyectos/Medal of Honor (USA)/Medal of Honor (USA).cue"
export ORACULO_VECTORES=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/vectores_t2
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t2r3
T="cargo test --release -p oraculo --test t2_m02 mira_del_jugador -- --nocapture"
$T > $L/x_actual.log 2>&1; echo "actual $?" > $L/x_resumen.txt
T2R3_MIRA=914 $T > $L/x_914.log 2>&1; echo "914 $?" >> $L/x_resumen.txt
T2R3_MIRA=sin $T > $L/x_sin.log 2>&1; echo "sin $?" >> $L/x_resumen.txt
T2R3_CONTAR=1 T2R3_JUG=radio $T > $L/x_radio.log 2>&1; echo "radio $?" >> $L/x_resumen.txt
T2R3_CONTAR=1 T2R3_JUG=centro $T > $L/x_centro.log 2>&1; echo "centro $?" >> $L/x_resumen.txt
T2R3_CONTAR=1 T2R3_JUG=radio,centro $T > $L/x_ambos.log 2>&1; echo "ambos $?" >> $L/x_resumen.txt
T2R3_CONTAR=1 T2R3_MIRA=914 $T > $L/x_914c.log 2>&1; echo "914c $?" >> $L/x_resumen.txt
echo FIN >> $L/x_resumen.txt
