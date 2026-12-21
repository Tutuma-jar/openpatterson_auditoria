# Los vectores de Camera_PoseModel sin límite de llamadas (en lista_b se cortan a 300) en las corridas con muerte.
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=../target_t8/release/oraculo.exe
B='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8b'
R=../../openpatterson_rust/grabaciones/oraculo
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t8b
uno() {
  f=$R/$1.opgrab; [ -f $1.opgrab ] && f=$1.opgrab
  $O nativo "$D" $f "$B\\vp_$1" --vectores "$B\\lista_pose.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 > log_vp_$1.txt 2>&1
  echo "$1 $?"
}
i=0
for g in nivel_1_3 nivel_4_1 nivel_4_3 nivel_5_1 nivel_5_3 nivel_5_4 nivel_7_1 nivel_7_2 nivel_9_2 agachado_1_3 agachado_b_1_3 agachado_5_3 agachado_9_2; do
  uno $g &
  i=$((i+1)); [ $((i % 4)) -eq 0 ] && wait
done
wait
echo HECHO
