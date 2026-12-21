# Regenera las trazas de grabaciones/oraculo con la traza tras la espera y el volcado ampliado (fase N3).
cd /c/Proyectos/OpenPatterson/openpatterson_rust
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/n3/regen
mkdir -p $O
mkdir -p $O/estado_antes; cp grabaciones/oraculo/*.estado $O/estado_antes/
OR=target/release/oraculo.exe
for g in grabaciones/oraculo/*.opgrab; do
  n=$(basename $g .opgrab)
  $OR nativo "$D" $g $O > $O/$n.out 2>&1 || echo "$n: nativo falló"
  $OR filtrar $O/$n.traza.txt grabaciones/oraculo/$n.nativo > /dev/null && echo "$n: hecho"
done
echo fin
