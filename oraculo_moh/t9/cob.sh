# Corridas de cobertura de LEVEL2P: los 7 mapas, comandos al azar para los dos jugadores.
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/cob
R=target/release/replay.exe; OR=target/release/oraculo.exe
for l in 1 2 3 4 5 6 7; do
  n=azar_12_$l
  $R generar $O/$n.opgrab --nivel 12_$l --pasos 3600 --semilla $((l+10)) --jugadores 2 --mando 1 --limite 0 > $O/$n.gen 2>&1
  mkdir -p $O/$n
  $OR nativo "$D" $O/$n.opgrab $O/$n > $O/$n.out 2>&1 || echo "$n falló"
  echo "$n hecho"
done
