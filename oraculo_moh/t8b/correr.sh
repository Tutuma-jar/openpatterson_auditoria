# Corre en el nativo las grabaciones agachado_*.opgrab de t8b: la traza (w_<g>) y los vectores de t8/lista_a y lista_b
# (va_<g>, vb_<g>), con las mismas opciones que t8/todas_a.sh y todas_b.sh.
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=../target_t8/release/oraculo.exe
T8='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\t8'
cd /c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t8b
for g in agachado_1_3 agachado_b_1_3 agachado_5_3 agachado_9_2; do
  $O nativo "$D" $g.opgrab w_$g > log_w_$g.txt 2>&1 &
  $O nativo "$D" $g.opgrab va_$g --vectores "$T8\lista_a.txt" --vectores-max 30000 --vectores-repetidas 1 --vectores-mem 3000 --vectores-ctl 1 > log_va_$g.txt 2>&1 &
  $O nativo "$D" $g.opgrab vb_$g --vectores "$T8\lista_b.txt" --vectores-max 300 --vectores-repetidas 1 --vectores-mem 3000 > log_vb_$g.txt 2>&1 &
  wait
  echo "$g hecho"
done
