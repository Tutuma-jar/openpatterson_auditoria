set -x
export ORACULO_TARGET='C:\Proyectos\Open Patterson\openpatterson_auditoria\oraculo_moh\f6\target_nativo'
D='C:\Proyectos\Open Patterson\MOH\Medal of Honor (USA).cue'
O='C:\Proyectos\Open Patterson\openpatterson_auditoria\oraculo_moh\f7\dig'
X='/c/Proyectos/Open Patterson/worktrees/f7_dig_target/release/oraculo.exe'
"$X" nativo "$D" "$O\dig_12_3.opgrab" "$O\n" --vectores "$O\lista.txt" --vectores-repetidas 1 --vectores-max 400 --vectores-pasos 600-640 --vectores-jugador 1 > nativo.out 2>&1; echo nativo $?
"$X" comparar "$D" "$O\dig_12_3.opgrab" "$O\n\dig_12_3.traza.txt" --llamadas "$O\n\dig_12_3.llamadas.txt" > dig_12_3.cmp 2>&1; echo comparar $?
