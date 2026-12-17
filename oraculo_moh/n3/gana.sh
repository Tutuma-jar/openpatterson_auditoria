# Piloto del port en cada nivel, buscando uno que gane (Level_SetState 3).
cd /c/Users/Pablo/Documents/Proyectos/openpatterson_rust
D='C:\Users\Pablo\Documents\Proyectos\Medal of Honor (USA)\Medal of Honor (USA).cue'
O=/c/Users/Pablo/Documents/Proyectos/oraculo_moh/n3/gana
mkdir -p $O
for n in 1_1 1_2 1_3 2_1 2_2 2_3 2_4 3_1 3_2 3_3 3_4 4_1 4_2 4_3 5_1 5_2 5_3 5_4 7_1 7_2 7_3 9_1 9_2 9_4; do
  timeout 600 target/release/replay.exe generar $O/$n.opgrab --nivel $n --pasos 18000 --municion 1 --piloto "$D" --mando 1 > $O/$n.out 2>&1
  echo "$n: $(grep -h 'ganado\|piloto:' $O/$n.out | tr '\n' ' ')"
done
echo fin
