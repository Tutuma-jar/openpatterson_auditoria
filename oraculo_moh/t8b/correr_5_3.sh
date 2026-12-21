# agachado_5_3 cortada en el paso 1440 (antes de su segunda muerte; la entera, en entera_5_3/): traza, vectores de
# lista_a, lista_b y lista_pose, como correr.sh y correr_pose.sh.
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=../target_t8/release/oraculo.exe
T8='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8'
B='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8b'
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t8b
g=agachado_5_3
$O nativo "$D" $g.opgrab w_$g > log_w_$g.txt 2>&1 &
$O nativo "$D" $g.opgrab va_$g --vectores "$T8\lista_a.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 --vectores-ctl 1 > log_va_$g.txt 2>&1 &
$O nativo "$D" $g.opgrab vb_$g --vectores "$T8\lista_b.txt" --vectores-max 300 --vectores-repetidas 1 --vectores-mem 3000 > log_vb_$g.txt 2>&1 &
$O nativo "$D" $g.opgrab "$B\\vp_$g" --vectores "$B\\lista_pose.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 > log_vp_$g.txt 2>&1 &
wait
echo hecho
