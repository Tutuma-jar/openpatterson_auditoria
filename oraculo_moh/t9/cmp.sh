# Compara el port de ahora (target_t9) con las corridas dig_* del nativo ya hechas.
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/dig
B=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/t9/target_t9/release/oraculo.exe
for l in "$@"; do
  n=dig_12_$l
  $B comparar "$D" $O/$n.opgrab $O/$n/$n.traza.txt --llamadas $O/$n/$n.llamadas.txt > $O/$n.cmp 2>&1
done
