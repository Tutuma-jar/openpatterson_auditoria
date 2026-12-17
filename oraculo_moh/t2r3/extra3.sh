#!/bin/bash
cd C:/Users/Pablo/Documents/Proyectos/oraculo_moh/worktrees/T2R3_extra
export CARGO_TARGET_DIR=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/target_revision_antes
L=C:/Users/Pablo/Documents/Proyectos/oraculo_moh/t2r3
T="cargo test --release -p sim la_mira_"
$T > $L/s_actual.log 2>&1; echo "actual $?" > $L/s_resumen.txt
T2R3_V2=1 $T > $L/s_v2.log 2>&1; echo "v2 $?" >> $L/s_resumen.txt
T2R3_SINJUG=1 $T > $L/s_sinjug.log 2>&1; echo "sinjug $?" >> $L/s_resumen.txt
echo FIN >> $L/s_resumen.txt
