# Presentación del nativo para cada escenario de grabaciones/oraculo (y comprobación de que la traza no cambia).
cd /c/Proyectos/OpenPatterson/openpatterson_rust
export ORACULO_TARGET='C:\Proyectos\OpenPatterson\openpatterson_auditoria\oraculo_moh\target'
D='C:\Proyectos\OpenPatterson\MOH\Medal of Honor (USA).cue'
O=/c/Proyectos/OpenPatterson/openpatterson_auditoria/oraculo_moh/n3/pres
mkdir -p $O
OR=target/release/oraculo.exe
for g in grabaciones/oraculo/*.opgrab; do
  n=$(basename $g .opgrab)
  $OR nativo "$D" $g $O --presentacion 1 > $O/$n.out 2>&1 || echo "$n: nativo falló"
  $OR filtrar $O/$n.traza.txt $O/$n.nativo > /dev/null
  if cmp -s <(tr -d '\r' < $O/$n.nativo) <(tr -d '\r' < grabaciones/oraculo/$n.nativo); then echo "$n: traza igual"; else echo "$n: TRAZA DISTINTA"; fi
  $OR filtrar-presentacion $O/$n.presentacion.txt grabaciones/oraculo/$n.presentacion
done
echo fin
