# Regenera las trazas de grabaciones/oraculo con la traza tras la espera y el volcado ampliado (fase N3).
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/regen
mkdir -p $O
mkdir -p $O/estado_antes; cp grabaciones/oraculo/*.estado $O/estado_antes/
OR=target/release/oraculo.exe
for g in grabaciones/oraculo/*.opgrab; do
  n=$(basename $g .opgrab)
  $OR nativo "$D" $g $O > $O/$n.out 2>&1 || echo "$n: nativo falló"
  $OR filtrar $O/$n.traza.txt grabaciones/oraculo/$n.nativo > /dev/null && echo "$n: hecho"
done
echo fin
