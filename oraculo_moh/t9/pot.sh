# Corridas largas al azar con CHEAT_DROPS (trucos 1): lo que suelta el que muere es un potenciador.
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
export ORACULO_TARGET='C:\Users\Pablo\Documents\Proyectos\oraculo_moh\target'
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/pot
V=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/t9/target_ver/release/ver.exe
for ls in "$@"; do l=${ls%%:*}; s=${ls##*:}
  n=pot_12_${l}_$s
  target/release/replay.exe generar $O/${n}_0.opgrab --nivel 12_$l --pasos 7200 --semilla $s --jugadores 2 --mando 1 --limite 0 > $O/$n.gen 2>&1
  $V trucos $O/${n}_0.opgrab $O/$n.opgrab 1 && rm $O/${n}_0.opgrab
  mkdir -p $O/$n
  target/release/oraculo.exe nativo "$D" $O/$n.opgrab $O/$n > $O/$n.out 2>&1 || echo "$n falló"
  echo "$n hecho"
done
