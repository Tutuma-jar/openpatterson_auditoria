# Presentación del nativo para cada escenario de grabaciones/oraculo (y comprobación de que la traza no cambia).
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/pres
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
